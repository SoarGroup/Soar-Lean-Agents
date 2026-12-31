import re
import pathlib
from dataclasses import dataclass

from smem_knowledge_compiler.smem_template import SmemTemplate

@dataclass
class DirectoryInfo:
    """ Contains information about the various directories needed
        when compiling smem knowledge """
    input_dir: pathlib.Path
    output_dir: pathlib.Path
    templates_dir: pathlib.Path

class ParsingError(Exception):
    pass

def lines_inside_block(lines_iter: iter) -> list[str]:
    """ Reads forward until it hits a close brace
        Returns all non-empty lines in the block

        Assumes lines_iter is an iterator to a tuple (line_number, line) """

    block_lines = []
    while True:
        line_info = next(lines_iter, None)
        if line_info is None:
            raise ParsingError("insert-template reached end of file without a close brace")

        line_num, line = line_info
        line = line.strip()
        if line == '}':
            break
        if line == '':
            continue
        block_lines.append(line)

    return block_lines

def parse_push_dir_command(line: str) -> str:
    """ Parses string containing a soar pushd command:
            pushd <dir>
        and returns the directory being pushed """
    args = line.strip().split(' ')
    if len(args) == 1:
        raise ParsingError("pushd missing argument")
    return args[1]

def parse_source_command(line: str) -> str:
    """ Parses a string containing a soar source command:
            source <file>
        and returns the file being sourced """
    args = line.strip().split(' ')
    if len(args) == 1:
        raise ParsingError("source missing argument")
    return args[1]

lti_alias_map = { }
lti_regex = re.compile(r"\@[a-zA-Z][a-zA-Z0-9-_]*")

def remap_aliased_ltis(lines: list[str]):
    """ Looks for lti string constants (aliases like @red or @triangle)
            and replaces then with numbers (starting at 10000) """
    for i, line in enumerate(lines):
        if line.strip().startswith('#'):
            continue
        while re_match := lti_regex.search(line):
            alias = re_match.group()[1:]
            if alias not in lti_alias_map:
                lti_alias_map[alias] = 10000 + len(lti_alias_map)
            lti_id = lti_alias_map[alias]
            line = line[:re_match.start()] + "@" + str(lti_id) + line[re_match.end():]
        lines[i] = line


# Regex matches commands of the following form:
# insert-template name(arg1, arg2, ...) {
#
# It can handle any number of arguments and whitespace
TEMPLATE_REGEX = re.compile(r"insert-template\s+([a-zA-Z0-9-_/\\]+)\s*\(([a-zA-Z0-9-_ ,=]*)\)\s*{")

def parse_template_command(line: str, templates_dir: pathlib.Path) -> SmemTemplate:
    """ Parses a string command containing an insert-template command:
            insert-template template_name(arg1, arg2, ...) {

        Returns an SmemTemplate that can be used to instantiate
            knowledge blocks on following lines
    """

    # Use the regex pattern to match the template command
    re_match = TEMPLATE_REGEX.match(line)
    if re_match is None:
        raise ParsingError("insert-template command is malformed")

    # Extract the information from the regex match
    template_name = re_match.group(1)
    template_params = [ s.strip() for s in re_match.group(2).strip().split(',') ]

    # Try to read the template from the given directory
    with open(templates_dir / f"{template_name}.txt", 'r') as f:
        template_string = f.read()

    return SmemTemplate(template_name, template_params, template_string)

def map_smem_file(smem_file: pathlib.Path, dir_stack: list[pathlib.Path], directories: DirectoryInfo, map_ltis: bool):
    """ Reads the given soar file (smem_file) relative to directories.input_dir
            and the top subdirectory on the dir_stack
        and copies it to the corresponding place in directories.output_dir

        It will recursively do this for sourced files,
            and will instantiate templates via insert-template commands """

    current_dir = dir_stack[-1]
    input_file = directories.input_dir / current_dir / smem_file
    output_file = directories.output_dir / current_dir / smem_file
    print(f"MAP {input_file} -> {output_file}")

    # Read the file
    with open(input_file, 'r') as f:
        input_lines = f.read().splitlines()

    output_lines = []

    # Go line by line through the file
    line_iter = iter(enumerate(input_lines))
    while line_info := next(line_iter, None):
        line_num, line = line_info
        try:
            first_word = line.strip().split(' ')[0]

            # pushd <dir> - push a new directory onto the directory stack
            if first_word == 'pushd':
                new_dir = parse_push_dir_command(line)
                dir_stack.append(dir_stack[-1] / new_dir)
                output_lines.append(line)

            # popd <dir> - pops the current directory from the directory stack
            elif first_word == 'popd':
                dir_stack.pop()
                output_lines.append(line)

            # source <file> - sources the given file
            #    (it will also be copied using this tool)
            elif first_word == 'source':
                source_file = parse_source_command(line)
                map_smem_file(source_file, dir_stack, directories, map_ltis)
                output_lines.append(line)

            # template
            elif first_word == 'insert-template':
                template = parse_template_command(line, directories.templates_dir)
                for template_line in lines_inside_block(line_iter):
                    output_lines.append(template.instantiate(template_line))

            # any other line, just pass through
            else:
                output_lines.append(line)

        except ParsingError as e:
            print(f"[{smem_file}|{line_num+1}] Parsing Error: {e}")

        except FileNotFoundError as e:
            print(f"[{smem_file}|{line_num+1}] Error: {line} : File Not Found!")

    if map_ltis:
        remap_aliased_ltis(output_lines)

    # Write the modified file to the output dir (make it if necessary)
    if not output_file.parent.exists():
        os.makedirs(output_file.parent)

    with open(output_file, 'w') as f:
        f.write('\n'.join(output_lines) + '\n')


