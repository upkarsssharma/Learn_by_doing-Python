import unittest

def is_even(n: int) -> bool:
    return n % 2 == 0

class TestEven(unittest.TestCase):
    def test_even_odd(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(7))

if __name__ == "__main__":
    unittest.main()
