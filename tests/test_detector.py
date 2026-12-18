
import unittest

from detector import analyze_url


class TestPhishGuard(unittest.TestCase):

    # Test 1: Normal HTTPS URL
    def test_normal_https_url(self):

        result = analyze_url("https://example.com")

        self.assertEqual(result["risk_score"], 0)
        self.assertEqual(result["risk_level"], "Low")


    # Test 2: HTTP URL
    def test_http_url(self):

        result = analyze_url("http://example.com")

        self.assertEqual(result["risk_score"], 15)
        self.assertEqual(result["risk_level"], "Low")


    # Test 3: IP address
    def test_ip_address(self):

        result = analyze_url("https://192.0.2.10")

        self.assertEqual(result["risk_score"], 30)
        self.assertEqual(result["risk_level"], "Medium")


    # Test 4: Suspicious hostname word
    def test_suspicious_word(self):

        result = analyze_url("https://login.example.com")

        self.assertEqual(result["risk_score"], 10)


    # Test 5: URL shortener
    def test_url_shortener(self):

        result = analyze_url("https://bit.ly/example")

        self.assertEqual(result["risk_score"], 10)


    # Test 6: Username and password
    def test_user_information(self):

        result = analyze_url(
            "https://user:pass@example.com"
        )

        self.assertEqual(result["risk_score"], 25)
        self.assertEqual(result["risk_level"], "Medium")


    # Test 7: Invalid URL
    def test_invalid_url(self):

        with self.assertRaises(ValueError):

            analyze_url("hello123")


    # Test 8: Empty URL
    def test_empty_url(self):

        with self.assertRaises(ValueError):

            analyze_url("")


    # Test 9: Unsupported protocol
    def test_unsupported_protocol(self):

        with self.assertRaises(ValueError):

            analyze_url("ftp://example.com")


    # Test 10: Multiple subdomains
    def test_many_subdomains(self):

        result = analyze_url(
            "https://a.b.c.d.example.com"
        )

        self.assertEqual(result["risk_score"], 10)


    # Test 11: Whitespace inside URL
    def test_whitespace_url(self):

        with self.assertRaises(ValueError):

            analyze_url("https://example .com")


    # Test 12: Invalid domain label
    def test_invalid_domain_label(self):

        with self.assertRaises(ValueError):

            analyze_url("https://-bad.example.com")


    # Test 13: Non-standard port
    def test_non_standard_port(self):

        result = analyze_url(
            "https://example.com:8443"
        )

        self.assertEqual(result["risk_score"], 10)


    # Test 14: Punycode domain
    def test_punycode_domain(self):

        result = analyze_url(
            "https://xn--e1afmkfd.xn--p1ai"
        )

        self.assertEqual(result["risk_score"], 15)


    # Test 15: Excessive URL length
    def test_excessive_length(self):

        long_url = "https://example.com/" + ("a" * 2050)

        with self.assertRaises(ValueError):

            analyze_url(long_url)


if __name__ == "__main__":

    unittest.main()
