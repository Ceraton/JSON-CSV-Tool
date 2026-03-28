import json
from .converter import json_to_csv, csv_to_json
from .query import parse_condition, filter_data


# Add new data to existing dataset
def add(data: list[dict], record: str, file_path: str):
    try:
        item = json.loads(record)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON record: {e}")

    if not isinstance(item, dict):
        raise ValueError("The record must be a JSON object.")

    if data:
        existing_keys = set(data[0].keys())
        new_keys = set(item.keys())
        if not existing_keys.intersection(new_keys):
            print(
                "Warning: The new record does not share any fields with existing records."
            )

    data.append(item)
    save(data, file_path)
    return data


# Remove data from existing dataset
def remove(data: list[dict], condition: str, file_path: str):
    if not data:
        print("The dataset is empty. Nothing to remove.")
        return data

    field, operator, value = parse_condition(condition)
    matched_records = filter_data(data, field, operator, value)

    if not matched_records:
        print("No records matched the condition. Nothing was removed.")
        return data

    if len(matched_records) == len(data):
        confirm = input(
            "Warning: This condition matches all records and will wipe the file. Are you sure? (y/n): "
        )
        if confirm.lower() != "y":
            print("Operation cancelled.")
            return data

    new_data = [item for item in data if item not in matched_records]
    data.clear()
    data.extend(new_data)

    save(data, file_path)
    return data


# Update existing data in dataset
def update(data: list[dict], condition: str, updates: dict, file_path: str):
    field, operator, value = parse_condition(condition)
    matched_records = filter_data(data, field, operator, value)

    for record in matched_records:
        record.update(updates)

    save(data, file_path)
    return data


def get(data: list[dict], item: dict):
    return data[data.index(item)]


def list(data: list[dict]):
    return data


def clear(data: list[dict]):
    data.clear()
    return data


def save(data: list[dict], file_path: str):
    if file_path.endswith(".json"):
        json_to_csv(data, file_path)
    elif file_path.endswith(".csv"):
        csv_to_json(data, file_path)
    else:
        raise ValueError("Invalid file format")


def exit():
    return
