import unittest
from prioritize import prioritize, as_bool


class PrioritizerTests(unittest.TestCase):
    def test_context_increases_priority(self):
        base = {"id": "A", "title": "test", "severity": "High",
                "internet_exposed": "false", "known_exploited": "false",
                "asset_criticality": "low"}
        risky = {**base, "internet_exposed": "true",
                 "known_exploited": "true", "asset_criticality": "critical"}
        self.assertGreater(prioritize(risky)["priority_score"],
                           prioritize(base)["priority_score"])

    def test_score_is_capped(self):
        row = {"id": "B", "title": "test", "severity": "Critical",
               "internet_exposed": "true", "known_exploited": "true",
               "asset_criticality": "critical"}
        self.assertEqual(prioritize(row)["priority_score"], 100)

    def test_invalid_boolean_rejected(self):
        with self.assertRaises(ValueError):
            as_bool("sometimes")


if __name__ == "__main__":
    unittest.main()
