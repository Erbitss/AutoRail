import unittest

from autorail import PurchaseRequest, Quote, Status


class PurchaseWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.request = PurchaseRequest("Boxes", 10, 10000, "CZK", 5)

    def test_selects_lowest_eligible_price(self):
        self.request.add_quote(Quote("A", 8000, "CZK", 4))
        self.request.add_quote(Quote("B", 7000, "CZK", 5))
        self.request.add_quote(Quote("Late", 6000, "CZK", 6))
        self.request.add_quote(Quote("Expensive", 11000, "CZK", 2))
        self.assertEqual(self.request.recommend().supplier, "B")

    def test_order_requires_approval(self):
        self.request.add_quote(Quote("A", 8000, "CZK", 4))
        with self.assertRaises(ValueError):
            self.request.place_order()
        self.request.approve()
        self.assertEqual(self.request.place_order()["status"], "ordered")
        self.assertEqual(self.request.status, Status.ORDERED)
        with self.assertRaises(ValueError):
            self.request.place_order()

    def test_no_eligible_quote(self):
        self.request.add_quote(Quote("A", 12000, "CZK", 2))
        with self.assertRaises(ValueError):
            self.request.approve()

    def test_currency_mismatch(self):
        with self.assertRaises(ValueError):
            self.request.add_quote(Quote("A", 8000, "EUR", 2))

    def test_quotes_locked_after_approval(self):
        self.request.add_quote(Quote("A", 8000, "CZK", 2))
        self.request.approve()
        with self.assertRaises(ValueError):
            self.request.add_quote(Quote("B", 7000, "CZK", 2))

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            PurchaseRequest("Boxes", 0, 10000, "CZK", 5)


if __name__ == "__main__":
    unittest.main()
