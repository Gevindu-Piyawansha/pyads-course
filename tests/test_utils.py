import tempfile
import unittest
from pathlib import Path

from pyads.utils import ensure_directory, usage_tokens_available


class UtilsTests(unittest.TestCase):
    def test_ensure_directory_creates_missing_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "nested" / "output"
            created = ensure_directory(target)
            self.assertTrue(created.exists())
            self.assertTrue(created.is_dir())

    def test_usage_tokens_available(self):
        self.assertTrue(usage_tokens_available({"total_tokens": 7}))
        self.assertFalse(usage_tokens_available({"total_tokens": 0}))
        self.assertFalse(usage_tokens_available({}))


if __name__ == "__main__":
    unittest.main()
