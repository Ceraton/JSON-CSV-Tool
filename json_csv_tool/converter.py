# Objective:
# Read and Write JSON<->CSV
# Handle Edge Cases
# Preserve data types

# Checklist:
# Can convert a JSON to CSV
# Can convert a CSV to JSON
# Handles nested JSON gracefully
# Doesn't crash on missing fields or empty files

import json
import csv


def json_to_csv(json_input: str, csv_output: str):
    if not json_input.endswith(".json"):
        raise ValueError("Input file must be a JSON file")

    if not csv_output.endswith(".csv"):
        raise ValueError("Output file must be a CSV file")

    with open(json_input, "r") as json_file:
        data = json.load(json_file)
        if not data:
            raise ValueError("JSON file is empty")

    with open(csv_output, "w") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


def csv_to_json(csv_input: str, json_output: str):
    if not json_output.endswith(".json"):
        raise ValueError("Output file must be a JSON file")

    if not csv_input.endswith(".csv"):
        raise ValueError("Input file must be a CSV file")

    with open(csv_input, "r") as csv_file:
        reader = csv.DictReader(csv_file)
        data = list(reader)
        if not data:
            raise ValueError("CSV file is empty")

    with open(json_output, "w") as json_file:
        json.dump(data, json_file, indent=4)
