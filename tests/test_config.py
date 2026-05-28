import tempfile
import unittest
from pathlib import Path

from pyads import config


class ConfigTests(unittest.TestCase):
    def test_normalize_api_key_rejects_placeholders(self):
        self.assertIsNone(config._normalize_api_key("your_mistral_api_key_here"))  # pylint: disable=protected-access
        self.assertEqual(config._normalize_api_key(" real_key "), "real_key")  # pylint: disable=protected-access

    def test_has_dotenv_assignments(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            dotenv_path = Path(temp_dir) / ".env"
            dotenv_path.write_text("MISTRAL_API_KEY=abc123\n", encoding="utf-8")
            self.assertTrue(config._has_dotenv_assignments(dotenv_path))  # pylint: disable=protected-access

    def test_read_legacy_api_key(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            env_py = Path(temp_dir) / ".env"
            env_py.write_text('api_key = "legacy_value"\n', encoding="utf-8")
            value = config._read_legacy_api_key(env_py)  # pylint: disable=protected-access
            self.assertEqual(value, "legacy_value")


if __name__ == "__main__":
    unittest.main()
