from converter import json_to_csv, csv_to_json, json_to_dict, csv_to_dict
import json
import csv
import re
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
    SAVE = "save"
    EXIT = "exit"
    HELP = "help"
    WHERE = "where"
    OUTPUT = "output"
    FORMAT = "format"
    LIMIT = "limit"
    COUNT = "count"
    SORT = "sort"


# Checklist:
# Accept query from user
# Support useful operators
# Loop through the records
# Handle type mismatches
# Return and optionally save results
# Handle edge cases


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
            case Flags.SAVE | Flags.OUTPUT:
                for item in data:
                    if item.endswith(".json"):
                        json_to_csv(item, output_path)
                    elif item.endswith(".csv"):
                        csv_to_json(item, output_path)
                    else:
                        raise ValueError("Invalid file format")
            case Flags.EXIT:
                return
            case Flags.HELP:
                print(
                    "Commands: save, exit, help, where, output, format, limit, count, sort"
                )
            case Flags.WHERE:
                pass
            case Flags.FORMAT:
                pass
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


def filter_data(data: list[dict], field, operator, value):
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
