from converter import json_to_csv, csv_to_json, json_to_dict, csv_to_dict
import json
import csv
from enum import Enum


class Operators(Enum):
    EQ = "=="
    NE = "!="
    GT = ">"
    LT = "<"
    GTE = ">="
    LTE = "<="
    IN = "in"
    NIN = "not in"


class Flags(Enum):
    EXIT = "exit"
    HELP = "help"
    WHERE = "where"
    OUTPUT = "output"
    FORMAT = "format"
    LIMIT = "limit"
    COUNT = "count"
    SORT = "sort"


def query(
    file_path: str,
    condition,
    output_path: str = None,
    format: str = None,
    limit: int = None,
    count_only: bool = False,
):
    try:
        if file_path.endswith(".json"):
            data = json_to_dict(file_path)
        elif file_path.endswith(".csv"):
            data = csv_to_dict(file_path)
        else:
            raise ValueError("Invalid file format or unsupported file type")

        match condition:
            case Flags.EXIT:
                return
            case Flags.HELP:
                print("Commands: exit, help, where, output, format, limit, count, sort")
            case Flags.WHERE:
                field, operator, value = parse_condition(condition)
                data = filter_data(data, field, operator, value)
            case Flags.OUTPUT:
                if not output_path:
                    raise ValueError("An output_path is required.")

                # Determine format from path if not provided
                out_format = format
                if not out_format:
                    if output_path.endswith(".csv"):
                        out_format = "csv"
                    elif output_path.endswith(".json"):
                        out_format = "json"
                    else:
                        raise ValueError("Format must be 'json' or 'csv'.")

                if out_format == "json":
                    with open(output_path, "w", encoding="utf-8") as f:
                        json.dump(data, f, indent=4)
                elif out_format == "csv":
                    if data:
                        # Flatten nesting if needed (simplified)
                        all_keys = set()
                        for item in data:
                            all_keys.update(item.keys())
                        with open(output_path, "w", newline="", encoding="utf-8") as f:
                            writer = csv.DictWriter(f, fieldnames=list(all_keys))
                            writer.writeheader()
                            writer.writerows(data)
            case Flags.FORMAT:
                if format == "json":
                    csv_to_json(file_path, output_path)
                elif format == "csv":
                    json_to_csv(file_path, output_path)
                else:
                    raise ValueError("Invalid format")
            case Flags.LIMIT:
                pass
            case Flags.COUNT:
                pass
            case Flags.SORT:
                pass
    except FileNotFoundError:
        raise FileNotFoundError("File not found")
    except PermissionError:
        raise PermissionError("Permission denied")
    except Exception as e:
        raise Exception(f"An error occurred: {e}")


def parse_condition(condition: str):
    try:
        field, operator, value = condition.split(" ", 2)
    except ValueError:
        raise ValueError("Invalid condition format")

    field = field.strip()
    operator = operator.strip()
    value = value.strip()

    return field, operator, value


def filter_data(data: list[dict], field, operator: Operators, value):
    filtered_data = []
    for item in data:
        if item.get(field) != value:
            continue
        filtered_data.append(item)

        value = convert_to_number(value)

        match operator:
            case Operators.EQ:
                if item.get(field) == value:
                    filtered_data.append(item)
            case Operators.NE:
                if item.get(field) != value:
                    filtered_data.append(item)
            case Operators.GT:
                if item.get(field) > value:
                    filtered_data.append(item)
            case Operators.LT:
                if item.get(field) < value:
                    filtered_data.append(item)
            case Operators.GTE:
                if item.get(field) >= value:
                    filtered_data.append(item)
            case Operators.LTE:
                if item.get(field) <= value:
                    filtered_data.append(item)
            case Operators.IN:
                if value in item.get(field):
                    filtered_data.append(item)
            case Operators.NIN:
                if value not in item.get(field):
                    filtered_data.append(item)
    return filtered_data


def convert_to_number(value: str):
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value
