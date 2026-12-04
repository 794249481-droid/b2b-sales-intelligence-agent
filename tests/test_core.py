import json
import unittest
from pathlib import Path

from sales_intelligence.core import analyze_document, render_markdown


class CoreTests(unittest.TestCase):
    def test_sample_is_ranked_and_rendered(self):
        data = json.loads((Path(__file__).parents[1] / "examples/sample_chats.json").read_text())
        result = analyze_document(data)
        self.assertIn(result["customers"][0]["grade"], {"S", "A"})
        self.assertIn("B2B Sales Opportunity Report", render_markdown(result))


if __name__ == "__main__":
    unittest.main()

