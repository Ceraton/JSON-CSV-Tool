import unittest
from unittest.mock import patch, call
import sys
from json_csv_tool.cli import interactive_mode, main


class TestCLI(unittest.TestCase):
    @patch("json_csv_tool.cli.query", return_value=[])
    @patch("builtins.print")
    @patch("builtins.input", side_effect=["test.json", "exit"])
    def test_interactive_mode_exit(self, mock_input, mock_print, mock_query):
        interactive_mode()
        self.assertEqual(mock_input.call_count, 2)

    @patch("json_csv_tool.cli.query", return_value=[])
    @patch("builtins.print")
    @patch("builtins.input", side_effect=["test.json", "help", "exit"])
    def test_interactive_mode_help(self, mock_input, mock_print, mock_query):
        interactive_mode()
        mock_print.assert_any_call(
            "Commands: where <condition>, output <path>, format <json/csv>, limit <number>, count, sort <field>, help, exit"
        )

    @patch("json_csv_tool.cli.query", return_value=[])
    @patch("builtins.print")
    @patch("builtins.input", side_effect=["test.json", "format json", "exit"])
    def test_interactive_mode_query_call(self, mock_input, mock_print, mock_query):
        interactive_mode()
        mock_query.assert_any_call(condition="format json", data=[])

    @patch("json_csv_tool.cli.query", return_value=[])
    @patch("builtins.input", side_effect=["1", "test.json", "exit"])
    @patch("builtins.print")
    def test_main_interactive(self, mock_print, mock_input, mock_query):
        main()
        self.assertEqual(mock_input.call_count, 3)

    @patch("json_csv_tool.cli.query", return_value=[])
    @patch("builtins.input", return_value="2")
    @patch("builtins.print")
    def test_main_command_line(self, mock_print, mock_input, mock_query):
        test_args = ["cli.py", "db.json", "where id == 1", "out.csv", "csv"]
        with patch.object(sys, "argv", test_args):
            main()
            mock_query.assert_has_calls(
                [
                    call(file_path="db.json", condition="where id == 1"),
                    call(data=[], condition="output out.csv", format="csv"),
                ]
            )

    @patch("builtins.input", return_value="3")
    @patch("builtins.print")
    def test_main_invalid_mode(self, mock_print, mock_input):
        main()
        mock_print.assert_any_call("Invalid mode")


if __name__ == "__main__":
    unittest.main()
