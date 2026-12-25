import unittest
from api_review import review

class ReviewTests(unittest.TestCase):
    def test_flags_missing_security_and_http(self):
        spec = {"servers":[{"url":"http://api.example.test"}],
                "paths":{"/users":{"get":{"responses":{"200":{"description":"ok"}}}}}}
        checks = {f["check"] for f in review(spec)}
        self.assertIn("insecure_server_url", checks)
        self.assertIn("no_global_security", checks)
        self.assertIn("operation_without_security", checks)

    def test_secure_global_policy_not_flagged(self):
        spec = {"servers":[{"url":"https://api.example.test"}],
                "security":[{"bearerAuth":[]}],
                "components":{"securitySchemes":{"bearerAuth":{"type":"http","scheme":"bearer"}}},
                "paths":{"/users":{"get":{"responses":{"200":{"description":"ok"}}}}}}
        self.assertEqual(review(spec), [])

if __name__ == "__main__":
    unittest.main()
