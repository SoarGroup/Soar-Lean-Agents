from enum import Enum
import re

class parse_state(Enum):
    IDLE = 0
    IN_SMEM_ADD = 1
    IN_PROPERTY = 2
    IN_RELATIONSHIP = 3

class line_type(Enum):
    EMPTY = 0
    COMMENT = 1
    SMEM_ADD = 2
    PROPERTY = 3
    RELATIONSHIP = 4
    CLOSURE = 5
    DATA = 6

class AffordanceMatrix:
    def __init__(self, lines):
        self.lines = lines
        # self.matrix = self._create_matrix()
        self.classes = {}       # A list of affordances for each class
        self.affordances = {}   # A list of classes for each affordance
        print(f"AffordanceMatrix: {len(lines)} lines read")
        # Initialize the matrix creation process
        self.affordance_list = []
        self.class_list = []
        self.affordance_classes = {}  # Dictionary to hold affordance-class relationships
        self.class_affordances = {}  # Dictionary to hold class-affordance relationships

    def parse_file(self):
        # Parse the lines to extract class and affordance information
        self.parse_state = parse_state.IDLE
        affordance_name = None
        for line in self.lines:
            line = line.strip()
            # Parse each line to extract affordance information
            line_type = self._get_line_type(line)
            match line_type:
                case line_type.EMPTY | line_type.COMMENT:
                    continue
                case line_type.SMEM_ADD:
                    self.parse_state = parse_state.IN_SMEM_ADD
                    continue
                case line_type.PROPERTY:
                    if "instance_of=affordance" in line.strip():
                        print(f"Found affordance property: {line.strip()}")
                        self.parse_state = parse_state.IN_PROPERTY
                case line_type.RELATIONSHIP:
                    # Extract class from the relationship line
                    # insert-template affordance-relationship(class, affordance=cooks) {
                    pattern = r".+affordance=(\w+)\)"
                    match = re.search(pattern, line)
                    if match:
                        affordance_name = match.group(1)
                        self.parse_state = parse_state.IN_RELATIONSHIP
                case line_type.CLOSURE:
                    self.parse_state = parse_state.IDLE
                case line_type.DATA:
                    match self.parse_state:
                        case parse_state.IN_PROPERTY:
                            # Extract affordance name and class from the property line
                            affordance_name = line
                            if affordance_name not in self.affordance_list:
                                self.affordance_list.append(affordance_name)
                                self.affordance_classes[affordance_name] = []
                            # print(f"Added affordance: {affordance_name}")
                        case parse_state.IN_RELATIONSHIP:
                            # Extract class from the data line
                            class_name = line
                            if class_name not in self.class_list:
                                self.class_list.append(class_name)
                                self.class_affordances[class_name] = []
                                # print(f"Added class: {class_name}")
                            if affordance_name and class_name:
                                self.affordance_classes[affordance_name].append(class_name)
                                self.class_affordances[class_name].append(affordance_name)
                            # print(f"Affordance {affordance_name} has class {class_name}")
                    continue

        # Sort the lists for consistent ordering
        self.class_list.sort()
        self.affordance_list.sort()
        print(f"Affordance list: {self.affordance_list}")
        print(f"Class list: {self.class_list}")

        # Print out some summary information about the parsed data
        # print(f"Affordance-Classes: {self.affordance_classes}")
        # print(f"Class-Affordances: {self.class_affordances}")
        self.N = len(self.class_list)
        self.M = len(self.affordance_list)
        self.Size = self.N * self.M
        print(f"There are {self.N} classes and {self.M} affordances, for a total of {self.Size} entries.")

    def create_matrix(self):
        """
        Creates a matrix representation of the classes and their relationships to affordances.
        The matrix will be a long list of size N*M, where N is the number of classes and M is the number of affordances.
        Each entry in the matrix will be a triple (class, affordance, value),
        where value is 'true', 'false', or 'unknown'.
        Initially there will be no 'unknown' entries, but some may be changed to this later.
        """
        self.matrix = []
        for class_name in self.class_list:
            for affordance_name in self.affordance_list:
                if affordance_name in self.class_affordances[class_name]:
                    value = 'true'
                else:
                    value = 'false'
                # Store the triple (class, affordance, value) in the matrix
                # print(f"Matrix entry: ({class_name}, {affordance_name}, {value})")
                self.matrix.append((class_name, affordance_name, value))
        print(f"Matrix created with {len(self.matrix)} entries.")
        return self.matrix

    def _get_line_type(self, line):
        # Determine the type of line (e.g., empty, comment, smem add, property, relationship, closure, data)
        stripped_line = line.strip()
        if not stripped_line:
            return line_type.EMPTY
        elif stripped_line.startswith("#"):
            return line_type.COMMENT
        elif stripped_line.startswith("smem --add"):
            return line_type.SMEM_ADD
        elif stripped_line.startswith("insert-template property"):
            return line_type.PROPERTY
        elif stripped_line.startswith("insert-template affordance-relationship"):
            return line_type.RELATIONSHIP
        elif stripped_line.startswith("}"):
            return line_type.CLOSURE
        else:
            return line_type.DATA

    def make_matrix1(self, output_file):
        """
        Creates a matrix representation of the classes and their relationships to affordances.
        This will be written out to the specified output file as set of smem --add commands.
        The matrix will be a long list of size N*M, where N is the number of classes and M is the number of affordances.
        Each entry in the matrix will be a triple (class, affordance, value),
        where value is 'true', 'false', or 'unknown'.
        Initially there will be no 'unknown' entries, but some may be changed to this later.
        """
        """ Pick a subset of classes and affordances to create a smaller matrix for testing purposes. """
        # test_classes = self.class_list[:3]  # Pick the first 3 classes
        test_classes = ["apple", "microwave", "drawer"]  # Pick a specific set of classes
        # test_affordances = self.affordance_list[:3]  # Pick the first 3 affordances
        # test_affordances = ["cooks", "graspable", "breakable"]  # Pick a specific set of affordances
        test_affordances = self.affordance_list
        test_entries = [(c, a, v) for (c, a, v) in self.matrix if c in test_classes and a in test_affordances]
        self.matrix1 = test_entries
        print(f"Creating matrix1 with {len(test_entries)} entries for testing purposes.")
        with open(output_file, "w") as f:
            # Write the header lines
            f.write("# Matrix entries for testing purposes\n")
            f.write("smem --add {\n")
            f.write("    (@affordance-matrix1 ^instance-of affordance-matrix1\n")
            # Write the class and affordance list
            for entry in test_entries:
                f.write(f"        ^class-affordance @{entry[0]}-{entry[1]}\n")
            f.write("    )\n")
            # Write the matrix entries
            for entry in test_entries:
                f.write(f"    (@{entry[0]}-{entry[1]} ^class {entry[0]} ^affordance {entry[1]} ^value {entry[2]})\n")
            # Write the trailer line
            f.write("}\n")
        print(f"Matrix1 created with {len(self.matrix1)} entries.")
        return self.matrix1

    def make_matrix2(self, output_file):
        """
        Creates a matrix representation of the classes and their relationships to affordances.
        This will be written out to the specified output file as set of smem --add commands.
        The matrix will be a long list of size N*M, where N is the number of classes and M is the number of affordances.
        Each entry in the matrix will be a triple (class, affordance, value),
        where value is 'true', 'false', or 'unknown'.
        Initially there will be no 'unknown' entries, but some may be changed to this later.
        """
        """ Pick a different subset of classes and affordances to create a smaller matrix for testing purposes. """
        # test_classes = ["apple", "microwave", "drawer"]  # Pick a specific set of classes
        test_classes = self.class_list  # Use all classes
        # test_affordances = ["cooks", "graspable", "breakable"]  # Pick a specific set of affordances
        test_affordances = self.affordance_list
        test_entries = [(c, a, v) for (c, a, v) in self.matrix if c in test_classes and a in test_affordances]
        self.matrix2 = test_entries
        # Change names and comments to call matrix2 simply "matrix", since this is the one we will actually use in the end.
        print(f"Creating matrix with {len(test_entries)} entries for testing purposes.")
        with open(output_file, "w") as f:
            # Write the header lines
            f.write("# Matrix entries for testing purposes\n")
            f.write("smem --add {\n")
            f.write("    (@affordance-matrix ^instance-of affordance-matrix\n")
            f.write("        ^class-affordances @class-affordances\n")
            f.write("        ^affordance-classes @affordance-classes\n")
            f.write("    )\n")
            # Write the class-affordances entries
            f.write("    (@class-affordances\n")
            for class_name in test_classes:
                f.write(f"        ^{class_name} @{class_name}-affordances\n")
            f.write("    )\n")
            for class_name in test_classes:
                f.write(f"    (@{class_name}-affordances\n")
                class_affordances = self.class_affordances[class_name]
                for affordance_name in test_affordances:
                    value = 'true' if affordance_name in class_affordances else 'false'
                    f.write(f"        ^{affordance_name} {value}\n")
                f.write("    )\n")
            # Write the affordance-classes entries
            f.write("    (@affordance-classes\n")
            for affordance_name in test_affordances:
                f.write(f"        ^{affordance_name} @{affordance_name}-classes\n")
            f.write("    )\n")
            for affordance_name in test_affordances:
                f.write(f"    (@{affordance_name}-classes\n")
                affordance_classes = self.affordance_classes[affordance_name]
                for class_name in test_classes:
                    value = 'true' if class_name in affordance_classes else 'false'
                    f.write(f"        ^{class_name} {value}\n")
                f.write("    )\n")
            # Write the trailer line
            f.write("}\n")
        print(f"Matrix created with {len(self.matrix2)} entries.")
        return self.matrix2

def main():
    input_file = "src/affordances.soar"
    with open(input_file, "r") as f:
        lines = f.readlines()
    worker = AffordanceMatrix(lines)
    worker.parse_file()
    matrix = worker.create_matrix()
    # Do something with the created matrix, e.g., print it or save it to a file
    # For now assume we only want the matrix2 form
    # matrix1_file = "smem-knowledge/affordances-matrix1.soar"
    # matrix1 = worker.make_matrix1(matrix1_file)
    matrix2_file = "smem-knowledge/affordances-matrix.soar"
    matrix2 = worker.make_matrix2(matrix2_file)

if __name__ == "__main__":
    main()
