import sys

def main(args: list[str])-> None:
    if args[0] == 'add':
        result = int(args[1]) + int(args[2])
        print(result)
    if args[0] == 'sub':
        result = int(args[1]) - int(args[2])
        print(result)
    if args[0] == 'mul':
        result = int(args[1]) * int(args[2])
        print(result)
    if args[0] == 'div':
        result = int(args[1]) // int(args[2])
        print(result)

def print_usage():
    print("""
Usage:
  calc.py <domain> <group> <operation> [arguments]

Description:
  Modular and extensible command-line calculator for arithmetic,
Structure:
  <domain>     High-level category (math, finance, stats, etc.)
  <group>      Sub-category inside the domain
  <operation>  Command under the group
  arguments    Values or parameters for the operation
Examples:
  Basic Arithmetic:
    calc.py math arithmetic add 2 3
""")

if __name__ == "__main__":
    args = sys.argv[1::]
    #print(args)
    if len(args) != 3:
        print("invalid arguments passed")
        print_usage()
        exit(1)
    main(args)
    exit(0)
