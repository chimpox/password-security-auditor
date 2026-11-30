import string
import unittest

from app import SYMBOLS, analyze_password, generate_password


class TestAnalyze(unittest.TestCase):
    def test_bad_password_scores_low(self):
        self.assertLessEqual(analyze_password("password123")["score"], 1)

    def test_long_random_password_scores_high(self):
        self.assertGreaterEqual(analyze_password("CG@1JdQ#z_j-o7k*")["score"], 3)

    def test_result_has_label_and_crack_time(self):
            result = analyze_password("hunter2")
            self.assertIn(result["label"], ["Very Weak", "Weak", "Ok", "Strong", "Very Strong"])
            self.assertTrue(result["crack_time"])


class TestGenerate(unittest.TestCase):
    def test_password_length_is_correct(self):
        self.assertEqual(len(generate_password(12)), 12)

    def test_contains_every_character_type(self):
        password = generate_password(16)
        self.assertTrue(any(c in string.ascii_lowercase for c in password))
        self.assertTrue(any(c in string.ascii_uppercase for c in password))
        self.assertTrue(any(c in string.digits for c in password))
        self.assertTrue(any(c in SYMBOLS for c in password))

    def test_no_symbols_option(self):
        password = generate_password(30, use_symbols=False)
        self.assertFalse(any(c in SYMBOLS for c in password))
        
    def test_too_short_length_raises_error(self):
        with self.assertRaises(ValueError):
            generate_password(2)

    def test_two_passwords_differ(self):
        self.assertNotEqual(generate_password(16), generate_password(16))


if __name__ == "__main__":
    unittest.main()