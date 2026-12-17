import unittest
from fractions import Fraction

from recorrencia_fourier_racional_ordem4 import (
    fourier_coefficient,
    gap_branch_coefficients,
)


class ExactFourierRecurrenceTests(unittest.TestCase):
    def test_fourier_coefficient_selection_rules(self):
        self.assertEqual(fourier_coefficient(1, 2, 1), 0)
        self.assertEqual(fourier_coefficient(1, 2, 2), Fraction(1, 8))
        self.assertEqual(fourier_coefficient(3, 0, 2), Fraction(9, 4))
        self.assertEqual(fourier_coefficient(3, 1, 3), Fraction(27, 16))

    def test_k3_exact_coefficients(self):
        self.assertEqual(
            gap_branch_coefficients(3, cutoff=4, order=4),
            (Fraction(1), Fraction(0), Fraction(-41, 10),
             Fraction(0), Fraction(67711, 4000)),
        )

    def test_k4_exact_coefficients(self):
        self.assertEqual(
            gap_branch_coefficients(4, cutoff=4, order=4),
            (Fraction(1), Fraction(0), Fraction(-19, 6),
             Fraction(0), Fraction(35651, 4320)),
        )

    def test_coefficients_stable_for_cutoffs_four_five_six(self):
        for k in (3, 4):
            with self.subTest(k=k):
                values = [
                    gap_branch_coefficients(k, cutoff=cutoff, order=4)
                    for cutoff in (4, 5, 6)
                ]
                self.assertEqual(values[0], values[1])
                self.assertEqual(values[1], values[2])

    def test_degenerate_cases_are_refused(self):
        for k in (1, 2, True, 2.5):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    gap_branch_coefficients(k)

    def test_cutoff_must_reach_requested_order(self):
        with self.assertRaises(ValueError):
            gap_branch_coefficients(3, cutoff=3, order=4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
