import unittest

from pyads.parser import extract_json_object, loads_first_json_object, strip_markdown_fences


class ParserTests(unittest.TestCase):
    def test_strip_markdown_fences_handles_json_block(self):
        value = "```json\n{\"a\": 1}\n```"
        self.assertEqual(strip_markdown_fences(value), "{\"a\": 1}")

    def test_extract_json_object_finds_embedded_json(self):
        raw = "model output:\n{\"doi\": \"10.1/x\"}\nthanks"
        self.assertEqual(extract_json_object(raw), "{\"doi\": \"10.1/x\"}")

    def test_loads_first_json_object_raises_without_object(self):
        with self.assertRaises(ValueError):
            loads_first_json_object("no json here")


if __name__ == "__main__":
    unittest.main()
