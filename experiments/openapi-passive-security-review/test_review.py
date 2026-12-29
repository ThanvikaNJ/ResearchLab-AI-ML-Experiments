import unittest
from review import review

class ReviewTests(unittest.TestCase):
    def test_flags_http_and_missing_auth(self):
        spec = {"servers": [{"url": "http://localhost"}], "paths": {
            "/demo": {"get": {"responses": {"200": {"description": "ok"}}}}}}
        codes = {item[1] for item in review(spec)}
        self.assertIn("HTTP_SERVER", codes)
        self.assertIn("UNDOCUMENTED_AUTH", codes)

    def test_global_security_is_recognised(self):
        spec = {"security": [{"ApiKey": []}], "paths": {
            "/demo": {"get": {"description": "Read demo", "responses": {"429": {"description": "limited"}}}}}}
        codes = {item[1] for item in review(spec)}
        self.assertNotIn("UNDOCUMENTED_AUTH", codes)
        self.assertNotIn("MISSING_DESCRIPTION", codes)
        self.assertNotIn("RATE_LIMIT_RESPONSE_UNDOCUMENTED", codes)

if __name__ == "__main__":
    unittest.main()
