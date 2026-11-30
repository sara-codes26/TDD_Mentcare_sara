import unittest
from email_validator import is_valid_email


class TestEmail(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(is_valid_email("sara@gmail.com"))

    def test_email_without_at(self):
        self.assertFalse(is_valid_email("sara.com"))

    def test_email_without_dot(self):
        self.assertFalse(is_valid_email("sara@gmail"))

    def test_empty_email(self):
        self.assertFalse(is_valid_email(""))

    def test_multiple_at(self):
        self.assertFalse(is_valid_email("sara@@gmail.com"))

    def test_email_with_space(self):
        self.assertFalse(is_valid_email("sara @gmail.com"))


if __name__ == "__main__":
    unittest.main()