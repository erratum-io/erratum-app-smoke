"""Baseline behavior for the synthetic basket fixture."""

import unittest

from basket import subtotal


class SubtotalTests(unittest.TestCase):
    def test_empty_basket(self):
        self.assertEqual(subtotal([]), 0)

    def test_quantities_multiply_prices(self):
        self.assertEqual(subtotal([(125, 3), (280, 2)]), 935)

    def test_zero_quantity(self):
        self.assertEqual(subtotal([(125, 0), (280, 1)]), 280)

    def test_negative_inputs_are_rejected(self):
        for line in [(-1, 1), (250, -1)]:
            with self.subTest(line=line), self.assertRaises(ValueError):
                subtotal([line])
