import sqlite3
import unittest

from secure_search import create_database, search_products


class SecureSearchTests(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        create_database(self.connection)

    def tearDown(self):
        self.connection.close()

    def test_normal_search_returns_match(self):
        self.assertEqual(search_products(self.connection, "Laptop"), ["Laptop"])

    def test_unmatched_search_returns_empty(self):
        self.assertEqual(search_products(self.connection, "missing-item"), [])

    def test_injection_like_input_is_treated_as_data(self):
        payload = "' OR 1=1 --"
        self.assertEqual(search_products(self.connection, payload), [])

    def test_wildcard_input_does_not_escape_parameter_binding(self):
        # LIKE wildcards remain search syntax, but cannot alter SQL structure.
        self.assertEqual(search_products(self.connection, "%' OR 1=1 --"), [])


if __name__ == "__main__":
    unittest.main()
