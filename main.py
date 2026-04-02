import sys
from json_csv_tool.cli import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting JSON-CSV-Tool...")
        sys.exit(0)
