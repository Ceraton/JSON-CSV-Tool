from .converter import json_to_csv, csv_to_json, json_to_dict, csv_to_dict
import json
import csv
from enum import Enum
import os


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
    file_path: str = None,
    condition: str = None,
    output_path: str = None,
    format: str = None,
    limit: int = None,
    count_only: bool = False,
    data: list[dict] = None,
):
    try:
        if data is None:
            if not file_path:
                raise ValueError("Either file_path or data must be provided")
            if file_path.endswith(".json"):
                data = json_to_dict(file_path)
            elif file_path.endswith(".csv"):
                data = csv_to_dict(file_path)
            else:
                raise ValueError("Invalid file format or unsupported file type")

        if not condition:
            return data

        # Parse condition string
        if isinstance(condition, Flags):
            action = condition
            args = ""
        else:
            parts = condition.strip().split(" ", 1)
            action_str = parts[0].lower()
            args = parts[1] if len(parts) > 1 else ""
            try:
                action = Flags(action_str)
            except ValueError:
                raise ValueError(f"Unknown command: {action_str}")

        match action:
            case Flags.EXIT:
                return data
            case Flags.HELP:
                print("Commands: help, where, output, format, limit, count, sort, exit")
                return data
            case Flags.WHERE:
                if not args:
                    raise ValueError("Syntax: where [field] [operator] [value]")
                field, operator, value = parse_condition(args)
                data = filter_data(data, field, operator, value)
                return data
            case Flags.OUTPUT:
                out_path = output_path or args
                if not out_path:
                    out_path = "output.json"
                
                if not os.path.dirname(out_path):
                    os.makedirs("data", exist_ok=True)
                    out_path = os.path.join("data", out_path)

                out_format = format
                if not out_format:
                    if out_path.endswith(".csv"):
                        out_format = "csv"
                    elif out_path.endswith(".json"):
                        out_format = "json"
                    else:
                        raise ValueError("Format must be 'json' or 'csv'.")

                if out_format == "json":
                    with open(out_path, "w", encoding="utf-8") as f:
                        json.dump(data, f, indent=4)
                    print(f"Data saved to {out_path}")
                elif out_format == "csv":
                    if data:
                        all_keys = set()
                        for item in data:
                            all_keys.update(item.keys())
                        with open(out_path, "w", newline="", encoding="utf-8") as f:
                            writer = csv.DictWriter(f, fieldnames=list(all_keys))
                            writer.writeheader()
                            writer.writerows(data)
                        print(f"Data saved to {out_path}")
                return data
            case Flags.FORMAT:
                out_format = format or args
                if not file_path or not output_path:
                    raise ValueError(
                        "FORMAT requires file_path and output_path in batch mode."
                    )
                if out_format == "json":
                    csv_to_json(file_path, output_path)
                elif out_format == "csv":
                    json_to_csv(file_path, output_path)
                else:
                    raise ValueError("Invalid format")
                return data
            case Flags.LIMIT:
                limit_val = limit or args
                if not limit_val:
                    raise ValueError("A limit is required (e.g. 'limit 10').")
                return data[: int(limit_val)]
            case Flags.COUNT:
                print(f"Total Count: {len(data)}")
                return data
            case Flags.SORT:
                sort_field = args
                if not sort_field:
                    raise ValueError("A sort_field is required (e.g. 'sort field').")
                
                try:
                    return sorted(data, key=lambda x: (x.get(sort_field) is None, x.get(sort_field)))
                except TypeError:
                    return sorted(data, key=lambda x: str(x.get(sort_field, "")))
            case _:
                return data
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


def filter_data(data: list[dict], field, operator_str, value):
    filtered_data = []

    try:
        op = Operators(operator_str)
    except ValueError:
        raise ValueError(f"Unsupported operator: {operator_str}")

    comp_val = convert_to_number(value)

    for item in data:
        if field not in item:
            continue

        raw_val = item.get(field)

        if isinstance(comp_val, (int, float)):
            item_val = convert_to_number(str(raw_val))
        else:
            item_val = raw_val

        match op:
            case Operators.EQ:
                if str(item_val) == str(comp_val):
                    filtered_data.append(item)
            case Operators.NE:
                if str(item_val) != str(comp_val):
                    filtered_data.append(item)
            case Operators.GT:
                if isinstance(item_val, (int, float)) and item_val > comp_val:
                    filtered_data.append(item)
            case Operators.LT:
                if isinstance(item_val, (int, float)) and item_val < comp_val:
                    filtered_data.append(item)
            case Operators.GTE:
                if isinstance(item_val, (int, float)) and item_val >= comp_val:
                    filtered_data.append(item)
            case Operators.LTE:
                if isinstance(item_val, (int, float)) and item_val <= comp_val:
                    filtered_data.append(item)
            case Operators.IN:
                if str(item_val) in str(comp_val):
                    filtered_data.append(item)
            case Operators.NIN:
                if str(item_val) not in str(comp_val):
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
