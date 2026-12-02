"""New AI-assisted offline synthetic regression example; not recovered research evidence."""
import unittest


def review_headers(headers):
    # Synthetic saved metadata; no network connections.
    normalized = {k.lower():v.strip().lower() for k,v in headers.items()}
    missing = []
    if normalized.get("x-content-type-options") != "nosniff":
        missing.append("x-content-type-options")
    if not normalized.get("content-security-policy"):
        missing.append("content-security-policy")
    return missing

class Tests(unittest.TestCase):
    def test_case_insensitive(self):
        self.assertEqual(review_headers({"X-Content-Type-Options":"nosniff","Content-Security-Policy":"default-src 'none'"}),[])
    def test_missing(self):
        self.assertEqual(review_headers({}),["x-content-type-options","content-security-policy"])
    def test_wrong_value(self):
        self.assertIn("x-content-type-options",review_headers({"X-Content-Type-Options":"invalid"}))

if __name__ == "__main__":
    unittest.main()
