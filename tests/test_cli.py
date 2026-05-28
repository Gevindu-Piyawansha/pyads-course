import unittest
from unittest.mock import Mock, patch

from pyads.cli import _invoke_main, build_parser


class CliTests(unittest.TestCase):
    def test_build_parser_supports_expected_subcommands(self):
        parser = build_parser()
        choices = parser._subparsers._group_actions[0].choices  # pylint: disable=protected-access
        self.assertEqual(
            sorted(choices.keys()),
            ["cif-analyze", "cif-download", "extract", "ocr", "run"],
        )

    def test_invoke_main_temporarily_replaces_argv(self):
        callback = Mock()
        with patch("sys.argv", ["pyads", "run"]):
            _invoke_main(callback, "runner.py", ["--skip-ocr"])
        callback.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
