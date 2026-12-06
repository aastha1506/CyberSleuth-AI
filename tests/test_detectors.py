import unittest
from modules.url_detector import analyze_url
from modules.email_detector import analyze_email
from modules.ip_analyzer import analyze_ip

class DetectorTests(unittest.TestCase):
    def test_url_returns_expected_fields(self):
        result = analyze_url("http://example.com")
        self.assertIn("risk", result)
        self.assertIn("model_prediction", result)
    def test_email_returns_expected_fields(self):
        result = analyze_email("Please verify your account immediately and click here.")
        self.assertIn("indicators", result)
    def test_invalid_ip(self):
        result = analyze_ip("not-an-ip")
        self.assertEqual(result["verdict"], "Invalid IP address")

if __name__ == "__main__":
    unittest.main()
