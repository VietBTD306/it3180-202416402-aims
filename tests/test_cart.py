import unittest

from aims.cart import Cart, MAX_NUMBERS_ORDERED
from aims.dvd import DigitalVideoDisc


class TestCart(unittest.TestCase):
    def test_add_up_to_limit_succeeds(self):
        cart = Cart()
        for i in range(MAX_NUMBERS_ORDERED):
            self.assertTrue(cart.add_dvd(DigitalVideoDisc(f"DVD {i + 1}", cost=10.0)))
        self.assertEqual(len(cart.items), MAX_NUMBERS_ORDERED)

    def test_reject_21st_dvd(self):
        cart = Cart()
        for i in range(MAX_NUMBERS_ORDERED):
            cart.add_dvd(DigitalVideoDisc(f"DVD {i + 1}", cost=10.0))
        result = cart.add_dvd(DigitalVideoDisc("DVD 21", cost=10.0))
        self.assertFalse(result)
        self.assertEqual(len(cart.items), MAX_NUMBERS_ORDERED)


if __name__ == "__main__":
    unittest.main()
