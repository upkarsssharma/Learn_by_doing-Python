import unittest
from bill_helpers import calc_discount, is_valid_pin

class TestBillHelpers(unittest.TestCase):
    def test_discount_normal(self):
        self.assertEqual(calc_discount(1000, 10), 900.0)

    def test_discount_negative_raises(self):
        with self.assertRaises(ValueError):
            calc_discount(-50, 10)

    def test_valid_pin(self):
        self.assertTrue(is_valid_pin("474001"))
        self.assertFalse(is_valid_pin("012345"))

if __name__ == "__main__":
    unittest.main()
