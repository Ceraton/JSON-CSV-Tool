import unittest
import tempfile
import json
import csv
import os
from json_csv_tool.converter import (
    type_caster,
    csv_to_dict,
    json_to_dict,
    csv_to_json,
    json_to_csv,
)


class TestConverter(unittest.TestCase):
    def setUp(self):
        """Create a temporary directory for generating test files without cluttering the project."""
        self.test_dir = tempfile.TemporaryDirectory()
        self.dir_path = self.test_dir.name

    def tearDown(self):
        """Clean up the directory after tests."""
        self.test_dir.cleanup()

    def test_type_caster(self):
        # Test booleans
        self.assertEqual(type_caster("true"), True)
        self.assertEqual(type_caster("True"), True)
        self.assertEqual(type_caster("false"), False)

        # Test numbers
        self.assertEqual(type_caster("123"), 123)
        self.assertEqual(type_caster("123.45"), 123.45)
        self.assertEqual(type_caster("-50"), -50)

        # Test strings
        self.assertEqual(type_caster("hello"), "hello")
        self.assertEqual(type_caster("123a"), "123a")

    def test_csv_to_dict_valid(self):
        csv_path = os.path.join(self.dir_path, "test.csv")
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            f.write("name,age,active\nAlice,30,true\nBob,25.5,false")

        data = csv_to_dict(csv_path)

        self.assertEqual(len(data), 2)
        # Type casting should have converted age to int/float and active to bool
        self.assertEqual(data[0], {"name": "Alice", "age": 30, "active": True})
        self.assertEqual(data[1], {"name": "Bob", "age": 25.5, "active": False})

    def test_json_to_dict_valid(self):
        json_path = os.path.join(self.dir_path, "test.json")
        test_data = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        data = json_to_dict(json_path)
        self.assertEqual(data, test_data)

    def test_json_to_csv_flattening(self):
        # Test valid conversion and nested dict flattening
        json_path = os.path.join(self.dir_path, "input.json")
        csv_path = os.path.join(self.dir_path, "output.csv")

        test_data = [
            {"id": 1, "user": {"name": "Alice", "email": "alice@test.com"}},
            {"id": 2, "user": {"name": "Bob", "email": "bob@test.com"}},
        ]
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        json_to_csv(json_path, csv_path)
        self.assertTrue(os.path.exists(csv_path))

        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        self.assertEqual(len(rows), 2)
        self.assertIn("id", rows[0])
        self.assertIn("user_name", rows[0])
        self.assertIn("user_email", rows[0])
        self.assertEqual(rows[0]["user_name"], "Alice")

    def test_csv_to_json(self):
        csv_path = os.path.join(self.dir_path, "input.csv")
        json_path = os.path.join(self.dir_path, "output.json")

        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            f.write("id,name\n1,Alice\n2,Bob")

        csv_to_json(csv_path, json_path)
        self.assertTrue(os.path.exists(json_path))

        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertEqual(len(data), 2)
        # Typecasting should cast "1" from string to int
        self.assertEqual(data[0]["id"], 1)
        self.assertEqual(data[1]["name"], "Bob")

    def test_invalid_file_extensions(self):
        with self.assertRaises(ValueError):
            csv_to_dict("test.txt")

        with self.assertRaises(ValueError):
            json_to_dict("test.txt")

        with self.assertRaises(ValueError):
            json_to_csv("test.json", "output.txt")

        with self.assertRaises(ValueError):
            csv_to_json("test.csv", "output.txt")

    def test_missing_files(self):
        invalid_json = os.path.join(self.dir_path, "missing.json")
        invalid_csv = os.path.join(self.dir_path, "missing.csv")

        with self.assertRaises(FileNotFoundError):
            json_to_dict(invalid_json)

        with self.assertRaises(FileNotFoundError):
            csv_to_dict(invalid_csv)


if __name__ == "__main__":
    unittest.main()
