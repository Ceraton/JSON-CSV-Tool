import argparse
from .query import query


def interactive_mode():
    print("Welcome to JSON-CSV-Tool")
    print("Type 'help' for commands")
    while True:
        file_path = input("Enter the file path: ")
        condition = input("Enter the command (use 'help' for a list of commands): ")
        if condition == "exit":
            break
        elif condition == "help":
            print("Commands: exit, help, where, output, format, limit, count, sort")
        else:
            query(file_path, condition)


def main():
    print("Welcome to JSON-CSV-Tool")
    print("Press 1 for interactive mode")
    print("Press 2 for command-line mode")
    mode = input("Enter the mode: ")
    if mode == "1":
        interactive_mode()
    elif mode == "2":
        parser = argparse.ArgumentParser(description="JSON-CSV-Tool")
        parser.add_argument("file_path", help="Path to the file")
        parser.add_argument("condition", help="Condition to filter data")
        parser.add_argument("output_path", help="Path to the output file")
        parser.add_argument("format", help="Format of the output file")
        parser.add_argument("--limit", type=int, help="Limit the number of results")
        parser.add_argument("--count_only", type=bool, help="Count only the results")
        parser.add_argument("--sort", type=str, help="Sort the results")
        args = parser.parse_args()
        query(
            args.file_path,
            args.condition,
            args.output_path,
            args.format,
            args.limit,
            args.count_only,
            args.sort,
        )
    else:
        print("Invalid mode")
