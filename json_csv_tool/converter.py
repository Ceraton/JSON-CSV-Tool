# Objective:
# Read and Write JSON<->CSV
# Handle Edge Cases
# Preserve data types

# Checklist:
# Can convert a flat JSON to CSV
# Can convert a CSV to JSON
# Handles nested JSON gracefully
# Doesn't crash on missing fields or empty files

import json, csv

def json_to_csv(json_input: str, csv_output: str):
    with open(json_input, 'r') as json_file:
        data = json.load(json_file)
    
    


def csv_to_json(csv_input: str, json_output: str):
    pass