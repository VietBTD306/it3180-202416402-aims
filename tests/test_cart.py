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

    def test_total_cost_with_discount(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("DVD A", cost=100.0))
        self.assertAlmostEqual(cart.total_cost_with_discount(20), 80.0)

    def test_total_cost_with_invalid_discount_raises(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("DVD A", cost=100.0))
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(150)
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(-10)

    def test_sort_by_title(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=18.99))
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=19.95))
        cart.sort_by_title()
        self.assertEqual([d.title for d in cart.items], ["Aladdin", "Star Wars", "The Lion King"])

    def test_sort_by_cost(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=19.95))
        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=18.99))
        cart.sort_by_cost()
        self.assertEqual([d.title for d in cart.items], ["Star Wars", "The Lion King", "Aladdin"])


if __name__ == "__main__":
    unittest.main()
