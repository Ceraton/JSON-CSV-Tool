import unittest
import tempfile
import json
import os
from unittest.mock import patch
from json_csv_tool.editor import add, remove, update, get, list_all, clear, save


class TestEditor(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.dir_path = self.test_dir.name
        
        self.test_data = [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"}
        ]
        self.json_path = os.path.join(self.dir_path, "db.json")
        with open(self.json_path, "w", encoding="utf-8") as f:
            json.dump(self.test_data, f)

    def tearDown(self):
        self.test_dir.cleanup()

    def test_add(self):
        record_str = '{"id": 3, "name": "Charlie"}'
        data = self.test_data.copy()
        
        result = add(data, record_str, self.json_path)
        self.assertEqual(len(result), 3)
        self.assertEqual(result[-1]["name"], "Charlie")
        
        # Verify it actually saved to the mock path
        with open(self.json_path, "r", encoding="utf-8") as f:
            saved_data = json.load(f)
        self.assertEqual(len(saved_data), 3)

    def test_add_invalid_json(self):
        data = self.test_data.copy()
        with self.assertRaises(ValueError):
            add(data, '{"id": 3, name: Bob}', self.json_path) # Invalid JSON

    def test_remove_partial(self):
        data = self.test_data.copy()
        result = remove(data, "name == Alice", self.json_path)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Bob")

    @patch('builtins.input', return_value='y')
    def test_remove_all_confirmed(self, mock_input):
        data = self.test_data.copy()
        # This condition matches everything
        result = remove(data, "id > 0", self.json_path)
        self.assertEqual(len(result), 0)

    @patch('builtins.input', return_value='n')
    def test_remove_all_cancelled(self, mock_input):
        data = self.test_data.copy()
        result = remove(data, "id > 0", self.json_path)
        self.assertEqual(len(result), 2)  # Should not have wiped

    def test_update(self):
        data = self.test_data.copy()
        result = update(data, "name == Alice", {"name": "Alicia", "role": "admin"}, self.json_path)
        
        self.assertEqual(result[0]["name"], "Alicia")
        self.assertEqual(result[0]["role"], "admin")
        self.assertEqual(result[1]["name"], "Bob")  # Should be untouched

    def test_get_and_list(self):
        data = self.test_data.copy()
        item = data[1]
        
        self.assertEqual(get(data, item), item)
        self.assertEqual(list_all(data), data)

    def test_clear(self):
        data = self.test_data.copy()
        result = clear(data)
        self.assertEqual(len(result), 0)

    def test_save_json_and_csv(self):
        data = self.test_data.copy()
        json_out = os.path.join(self.dir_path, "out.json")
        csv_out = os.path.join(self.dir_path, "out.csv")
        
        save(data, json_out)
        self.assertTrue(os.path.exists(json_out))
        
        save(data, csv_out)
        self.assertTrue(os.path.exists(csv_out))

if __name__ == "__main__":
    unittest.main()
