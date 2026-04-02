import json
import csv


def csv_to_dict(csv_input: str):
    if not csv_input.endswith(".csv"):
        raise ValueError("Input file must be a CSV file")

    try:
        with open(csv_input, "r", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            data = list(reader)
            for item in data:
                for key, value in item.items():
                    item[key] = type_caster(value)
            return data
    except FileNotFoundError:
        raise FileNotFoundError("CSV file not found")
    except PermissionError:
        raise PermissionError("Permission denied")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")


def json_to_dict(json_input: str):
    if not json_input.endswith(".json"):
        raise ValueError("Input file must be a JSON file")

    try:
        with open(json_input, "r", encoding="utf-8") as json_file:
            data = json.load(json_file)
            return data
    except FileNotFoundError:
        raise FileNotFoundError("JSON file not found")
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON file")
    except PermissionError:
        raise PermissionError("Permission denied")
    except UnicodeDecodeError:
        raise ValueError("Error: The file is not properly UTF-8 encoded.")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")


def json_to_csv(json_input: str, csv_output: str):
    if not json_input.endswith(".json"):
        raise ValueError("Input file must be a JSON file")

    if not csv_output.endswith(".csv"):
        raise ValueError("Output file must be a CSV file")

    # Read JSON file - json_to_csv
    try:
        data = json_to_dict(json_input)

        if isinstance(data, list):
            data = data
        else:
            data = [data]

        # flatten nested JSON
        for item in data:
            if isinstance(item, dict):
                for key, value in list(item.items()):
                    if isinstance(value, dict):
                        for sub_key, sub_value in value.items():
                            item[f"{key}_{sub_key}"] = sub_value
                        del item[key]

        all_keys = set()
        for item in data:
            if isinstance(item, dict):
                all_keys.update(item.keys())
    # Exceptions
    except FileNotFoundError:
        raise FileNotFoundError("JSON file not found")
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON file")
    except PermissionError:
        raise PermissionError("Permission denied")
    except UnicodeDecodeError:
        raise ValueError("Error: The file is not properly UTF-8 encoded.")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")

    # Write CSV file - json_to_csv
    try:
        with open(csv_output, "w") as csv_file:
            fieldnames = list(all_keys)
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    # Exceptions
    except PermissionError:
        raise PermissionError("Permission denied")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")


def csv_to_json(csv_input: str, json_output: str):
    if not json_output.endswith(".json"):
        raise ValueError("Output file must be a JSON file")

    if not csv_input.endswith(".csv"):
        raise ValueError("Input file must be a CSV file")

    # Read CSV file - csv_to_json
    try:
        data = csv_to_dict(csv_input)
    # Exceptions
    except FileNotFoundError:
        raise FileNotFoundError("CSV file not found")
    except PermissionError:
        raise PermissionError("Permission denied")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")

    # Write JSON file - csv_to_json
    try:
        with open(json_output, "w") as json_file:
            json.dump(data, json_file, indent=4)
    # Exceptions
    except PermissionError:
        raise PermissionError("Permission denied")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")


def type_caster(val: str):
    if val.lower() == "true":
        return True
    elif val.lower() == "false":
        return False
    elif val.isdigit():
        return int(val)
    try:
        return float(val)
    except ValueError:
        return val
