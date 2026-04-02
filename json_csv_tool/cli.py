import argparse
from .query import query


def interactive_mode():
    print("Welcome to JSON-CSV-Tool")
    print("Type 'help' for commands")

    file_path = input("Enter the file path: ")
    try:
        data = query(file_path=file_path)
    except Exception as e:
        print(f"Error loading file: {e}")
        return

    while True:
        condition = input(f"[{len(data)} records loaded]> ").strip()
        if not condition:
            continue

        if condition == "exit":
            break
        elif condition == "help":
            print(
                "Commands: where <condition>, output <path>, format <json/csv>, limit <number>, count, sort <field>, help, exit"
            )
        else:
            try:
                data = query(condition=condition, data=data)
            except Exception as e:
                print(f"Error: {e}")


def main():
    print("Welcome to JSON-CSV-Tool")
    print("Press 1 for interactive mode")
    print("Press 2 for command-line mode")
    mode = input("Enter the mode: ")
    if mode == "1":
        interactive_mode()
    elif mode == "2":
        parser = argparse.ArgumentParser(description="JSON-CSV-Tool")
        parser.add_argument("file_path", help="Path to the root file")
        parser.add_argument(
            "condition", help="Filtering condition (e.g. 'where id == 1')"
        )
        parser.add_argument("output_path", help="Path to the output file")
        parser.add_argument("format", help="Format of the output file (json, csv)")
        parser.add_argument("--limit", type=int, help="Limit the number of results")
        parser.add_argument("--count_only", type=bool, help="Count only the results")
        parser.add_argument("--sort", type=str, help="Sort the results")
        args = parser.parse_args()

        try:
            filtered_data = query(file_path=args.file_path, condition=args.condition)
            query(
                data=filtered_data,
                condition=f"output {args.output_path}",
                format=args.format,
            )
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("Invalid mode")
