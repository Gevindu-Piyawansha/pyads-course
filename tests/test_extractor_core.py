import json
import unittest
from types import SimpleNamespace

from pyads.extractor import SCHEMA_VERSION, extract_data_from_text


class _FakeChatClient:
    def __init__(self, payload: dict):
        self._payload = payload
        self.chat = SimpleNamespace(complete=self._complete)

    def _complete(self, **_kwargs):
        content = json.dumps(self._payload)
        message = SimpleNamespace(content=content)
        choice = SimpleNamespace(message=message)
        usage = SimpleNamespace(
            model_dump=lambda: {
                "prompt_tokens": 120,
                "completion_tokens": 45,
                "total_tokens": 165,
            }
        )
        return SimpleNamespace(choices=[choice], usage=usage)


class ExtractorCoreTests(unittest.TestCase):
    def test_extract_data_from_text_normalizes_schema_and_units(self):
        fake_payload = {
            "doi": "10.1002/example",
            "title": "Example paper",
            "year": 2024,
            "material": "CALF-20",
            "surface_area": {"value": 555, "unit": "m2/g"},
            "pore_volume": {"value": 0.31, "unit": "cm3/g"},
            "pore_size": {"value": 1.2, "unit": "nm"},
            "gases": ["CO2", "N2"],
            "isotherm_temperatures": [{"value": 298, "unit": "K"}],
        }
        client = _FakeChatClient(fake_payload)

        record, usage = extract_data_from_text(
            text="BET surface area and adsorption measurements were reported.",
            source_file="paper.txt",
            client=client,
            model="mistral-small-latest",
        )

        self.assertEqual(record["schema_version"], SCHEMA_VERSION)
        self.assertEqual(record["source_file"], "paper.txt")
        self.assertEqual(record["surface_area"]["unit"], "m2/g")
        self.assertEqual(record["pore_volume"]["unit"], "cm3/g")
        self.assertEqual(record["isotherm_temperatures"][0]["value"], 298)
        self.assertEqual(usage["total_tokens"], 165)


if __name__ == "__main__":
    unittest.main()
