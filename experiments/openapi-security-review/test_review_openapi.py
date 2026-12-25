import unittest
from review_openapi import review

class OpenAPIReviewTests(unittest.TestCase):
    def test_http_and_query_key(self):
        spec = {"servers":[{"url":"http://localhost"}],"components":{"securitySchemes":{"key":{"type":"apiKey","in":"query","name":"key"}}},"paths":{}}
        ids = {x["id"] for x in review(spec)}
        self.assertIn("OAS-001", ids)
        self.assertIn("OAS-002", ids)

    def test_missing_and_anonymous_security(self):
        spec = {"security":[{"bearerAuth":[]}],"paths":{"/private":{"get":{}},"/public":{"get":{"security":[]}}}}
        ids = {x["id"] for x in review(spec)}
        self.assertNotIn("OAS-003", ids)
        self.assertIn("OAS-004", ids)

    def test_clean_spec(self):
        spec = {"servers":[{"url":"https://api.example.test"}],"security":[{"bearerAuth":[]}],"paths":{"/items":{"get":{}}}}
        self.assertEqual(review(spec), [])

if __name__ == "__main__":
    unittest.main()
