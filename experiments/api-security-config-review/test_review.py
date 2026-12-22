import unittest
from review import review

class ReviewTests(unittest.TestCase):
    def test_flags_unsafe_snapshot(self):
        findings=review({
            "authentication_required":False,
            "cors":{"allow_origin":"*","allow_credentials":True},
            "debug_mode":True,
            "session_cookie":{"secure":False,"httponly":False,"samesite":"None"},
            "rate_limit_configured":False
        })
        self.assertEqual(sum(f["severity"]=="High" for f in findings),3)
        self.assertIn("RATE-01",{f["check"] for f in findings})

    def test_baseline_is_not_claimed_secure(self):
        findings=review({})
        self.assertEqual(findings[0]["check"],"BASELINE-01")
        self.assertEqual(findings[0]["severity"],"Info")

if __name__=="__main__": unittest.main()
