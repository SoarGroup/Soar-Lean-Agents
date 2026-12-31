import sys
import string

class SmemTemplate:
    """ A template of semantic memory knowledge that can be
        instantiated with a list of arguments from a insert-template block """

    def __init__(self, name: str, parameters: list[str], template_string: str):
        self.name = name
        self.parameters = parameters
        self.num_params = len(self.parameters)
        self.default_values = [ None ] * self.num_params

        self.template = string.Template(template_string)

        for i, param in enumerate(self.parameters):
            # Look for default values for parameters (of the form "param=value")
            if '=' in param:
                param, default = param.split('=')
                self.parameters[i] = param.strip()
                self.default_values[i] = default.strip()
                self.num_params -= 1

    def instantiate(self, line: str) -> str:
        """ Takes a line in the insert-template block
                containing a comma separated list of values
            and instantiates the template string with those values

            It assumes the number of values = number of parameters """
        arguments = [ s.strip() for s in line.strip().split(',') ]
        if len(arguments) != self.num_params:
            print(f"Template Error ({self.name}): wrong number of arguments in \"{line}\"" + \
                    "   Expected {self.num_params}) values.", file=sys.stderr)
            return ""

        # Place arguments into values list, 
        #   skipping default values specified in template block
        values = list(self.default_values)
        args_i = 0
        for i, value in enumerate(values):
            if value is not None:
                continue
            values[i] = arguments[args_i]
            args_i += 1

        values = dict(zip(self.parameters, values))
        try:
            text = self.template.substitute(values)
            text = "    " + text.replace("\n", "\n    ").strip() # Add 4 spaces before each line
        except ValueError as e:
            print(f"Template Error({self.name}): Error filling template with \"{line}\"", file=sys.stderr)
            print(f"   {e}", file=sys.stderr)
            return ""

        return "smem --add {\n" + text + "\n}\n"

