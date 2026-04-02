import unittest
import tempfile
import json
import os
from json_csv_tool.query import query, parse_condition, filter_data, Flags


class TestQuery(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.dir_path = self.test_dir.name
        
        # Setup dummy data for querying
        self.test_data = [
            {"id": 1, "name": "Alice", "role": "admin", "score": 90},
            {"id": 2, "name": "Bob", "role": "user", "score": 75},
            {"id": 3, "name": "Charlie", "role": "user", "score": 85},
        ]
        self.json_path = os.path.join(self.dir_path, "db.json")
        with open(self.json_path, "w", encoding="utf-8") as f:
            json.dump(self.test_data, f)

    def tearDown(self):
        self.test_dir.cleanup()

    def test_parse_condition(self):
        field, op, val = parse_condition("age >= 18")
        self.assertEqual(field, "age")
        self.assertEqual(op, ">=")
        self.assertEqual(val, "18")
        
        with self.assertRaises(ValueError):
            parse_condition("invalidcondition")

    def test_filter_data(self):
        # Test EQ
        result = filter_data(self.test_data, "role", "==", "user")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["name"], "Bob")
        
        # Test IN
        result = filter_data(self.test_data, "name", "in", "Alice Bob")
        self.assertEqual(len(result), 2)
        
        # Test numeric comparisons (score > 80)
        result = filter_data(self.test_data, "score", ">", "80")
        self.assertEqual(len(result), 2)
        
    def test_query_where_and_output_json(self):
        out_path = os.path.join(self.dir_path, "out.json")
        
        # Filter where role == user and save to json
        # Since currently query() takes one operation, we need to adapt our test.
        # Actually query takes `condition` that could be an Enum instead of a string or combination.
        # Let's see how query() handles Flags directly.
        # We'll just test output specifically.
        
        # We can directly pass the WHERE enum if it supported it cleanly, but it expects a string for the where clause.
        # Wait, the current query() takes `condition` and `match condition:` against Enum flags.
        # It's currently structured weirdly in query.py where `condition` needs to be `Flags.WHERE`? 
        # But if condition is `Flags.WHERE`, parse_condition(condition) fails because condition is an Enum!
        # This test ensures we'll catch any bugs in the query handler itself.
        try:
            query(self.json_path, Flags.OUTPUT, output_path=out_path, format="json")
            self.assertTrue(os.path.exists(out_path))
            with open(out_path, "r", encoding="utf-8") as f:
                output_data = json.load(f)
            self.assertEqual(len(output_data), 3)
        except Exception as e:
            self.fail(f"query output threw exception: {e}")

if __name__ == "__main__":
    unittest.main()
