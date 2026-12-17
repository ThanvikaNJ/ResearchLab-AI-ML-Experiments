import unittest

from score_sessions import score_session


def row(**overrides):
    values = {
        "failed_attempts_10m": "0",
        "distinct_accounts": "1",
        "success_after_failures": "false",
        "new_country": "false",
    }
    values.update(overrides)
    return values


class ScoreSessionTests(unittest.TestCase):
    def test_quiet_session_has_zero_score(self):
        self.assertEqual(score_session(row()), (0, []))

    def test_multiple_signals_increase_score(self):
        score, reasons = score_session(row(
            failed_attempts_10m="12",
            distinct_accounts="4",
            success_after_failures="true",
            new_country="true",
        ))
        self.assertEqual(score, 100)
        self.assertEqual(len(reasons), 4)

    def test_score_is_capped_at_100(self):
        score, _ = score_session(row(
            failed_attempts_10m="99",
            distinct_accounts="99",
            success_after_failures="true",
            new_country="true",
        ))
        self.assertEqual(score, 100)

    def test_malformed_integer_is_rejected(self):
        with self.assertRaises(ValueError):
            score_session(row(failed_attempts_10m="many"))


if __name__ == "__main__":
    unittest.main()
