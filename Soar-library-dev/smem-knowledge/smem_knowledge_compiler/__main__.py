import os
import sys
import re
import string
import argparse
import pathlib

from smem_knowledge_compiler.smem_file_mapper import DirectoryInfo, map_smem_file

def main():
    """ smem_knowledge_compiler [source_file] [output_dir] [templates_dir]

        Program to compile semantic memory knowledge given by a source file
        into a given directory (output_dir).
        It will recursively copy the soar files sourced by the file,
            preserving the directory structure,
        but can insert additional knowledge by filling in templates """

    parser = argparse.ArgumentParser(description = \
            "Tool to compile innate knowledge for the Thor-Soar agent via templates")

    parser.add_argument('source_file', type=pathlib.Path,
                        help='The root smem source file to read')
    parser.add_argument('output_dir', type=pathlib.Path,
                        help='A directory to write the smem files to')
    parser.add_argument('templates_dir', type=pathlib.Path,
                        help='The directory containing templates')
    parser.add_argument('-m', '--map-ltis', action='store_true', default=False,
                        help='If true, will map LTI constants to numbers (@table -> @10001)')

    args = parser.parse_args()

    #### source_file
    source_file = args.source_file
    if not source_file.exists():
        print(f"Error: argument source_file {source_file} does not exist", file=sys.stderr)
        exit(1)

    if source_file.is_dir():
        print(f"Error: argument source_file must be a file (not a directory)", file=sys.stderr)
        exit(1)

    #### output_dir
    output_dir = args.output_dir
    if output_dir.exists() and not output_dir.is_dir():
        print(f"Error: argument output_dir is not a directory", file=sys.stderr)
        exit(1)

    # make it if it does not exist
    if not output_dir.exists():
        os.makedirs(output_dir)

    #### templates_dir
    templates_dir = args.templates_dir
    if not output_dir.exists() or not output_dir.is_dir():
        print(f"Error: argument templates_dir is not a directory", file=sys.stderr)
        exit(1)

    #print(f"Reading file {source_file}")
    #print(f"Writing files to {output_dir}")
    #print(f"Mapping LTIs: {args.map_ltis}")

    directories = DirectoryInfo(source_file.parent, output_dir, templates_dir)
    dir_stack = [ pathlib.Path() ]
    map_smem_file(source_file.name, dir_stack, directories, args.map_ltis)

if __name__ == "__main__":
    main()
