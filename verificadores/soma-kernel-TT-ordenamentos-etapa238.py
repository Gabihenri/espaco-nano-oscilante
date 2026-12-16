#!/usr/bin/env python3
"""Etapa 238: soma dos dois ordenamentos TT-ativos e do par conjugado."""
import sympy as sp
import unittest

def tt_coefficient(p, q):
    """Rational C where C_TT = C/sqrt(2), for g=p+q."""
    gx, gy = p[0] + q[0], p[1] + q[1]
    g2 = gx*gx + gy*gy
    if g2 == 0:
        raise ValueError("zero tensor output: homogeneous sector")
    cross = p[0]*q[1] - p[1]*q[0]
    return sp.Rational(cross*cross, g2)

def ordered_pair_sum(C, alpha_p, alpha_q, chi_p, chi_q):
    """Sum B_(g,-p,-q)+B_(g,-q,-p), omitting common -a/(4kappa)."""
    return sp.expand(C * (alpha_p*chi_q + alpha_q*chi_p))

class Stage238Tests(unittest.TestCase):
    def setUp(self):
        self.C = sp.symbols("C", real=True, nonzero=True)
        self.ap, self.aq = sp.symbols("alpha_p alpha_q")
        self.cp, self.cq = sp.symbols("chi_p chi_q")

    def test_tt_coefficients_for_control_geometries(self):
        self.assertEqual(tt_coefficient((2, 0), (0, 1)), sp.Rational(4, 5))
        self.assertEqual(tt_coefficient((2, 0), (1, 1)), sp.Rational(2, 5))

    def test_both_slot_orderings_are_retained(self):
        total = ordered_pair_sum(self.C, self.ap, self.aq, self.cp, self.cq)
        expected = self.C*(self.ap*self.cq + self.aq*self.cp)
        self.assertEqual(sp.expand(total - expected), 0)
        self.assertNotEqual(sp.simplify(total - 2*self.C*self.ap*self.cq), 0)

    def test_pair_sum_invariant_under_slot_exchange(self):
        original = ordered_pair_sum(self.C, self.ap, self.aq, self.cp, self.cq)
        swapped = ordered_pair_sum(self.C, self.aq, self.ap, self.cq, self.cp)
        self.assertEqual(sp.simplify(original - swapped), 0)

    def test_conjugate_pair_is_twice_real_part_not_extra_slot_factor(self):
        x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
        # F is the sum of both orderings for one representative g.
        F = self.C*((x1+sp.I*y1)*(x2-sp.I*y2)
                    + (x2+sp.I*y2)*(x1-sp.I*y1))
        conjugate = sp.conjugate(F)
        full = sp.expand(F + conjugate)
        self.assertEqual(sp.simplify(full - 2*sp.re(F)), 0)
        self.assertEqual(sp.im(F), 0)  # this illustrative symmetric pair is real
        self.assertNotEqual(sp.simplify(full - 4*F), 0)

    def test_restriction_substitution_preserves_two_distinct_terms(self):
        Ap, Aq, Kp, Kq = sp.symbols("A_p A_q K_p K_q", real=True)
        Qp, Qq, dQp, dQq = sp.symbols("Q_p Q_q dQ_p dQ_q")
        phidot, Wp, Wq = sp.symbols("phidot W_p W_q", real=True)
        alpha_p, alpha_q = Ap*Qp, Aq*Qq
        chi_p = Kp*(phidot*dQp + Wp*Qp)
        chi_q = Kq*(phidot*dQq + Wq*Qq)
        reduced = ordered_pair_sum(self.C, alpha_p, alpha_q, chi_p, chi_q)
        expected = self.C*(
            Ap*Kq*Qp*(phidot*dQq + Wq*Qq)
            + Aq*Kp*Qq*(phidot*dQp + Wp*Qp)
        )
        self.assertEqual(sp.expand(reduced - expected), 0)
        self.assertIn(dQp, reduced.free_symbols)
        self.assertIn(dQq, reduced.free_symbols)

    def test_equal_magnitudes_do_not_authorize_dropping_an_ordering(self):
        # Even if A_p=A_q and K_p=K_q, the two terms are distinct
        # unless the independent mode histories happen to coincide.
        A, K, phidot, W = sp.symbols("A K phidot W", real=True)
        Qp, Qq, dQp, dQq = sp.symbols("Qp Qq dQp dQq")
        first = A*K*Qp*(phidot*dQq + W*Qq)
        second = A*K*Qq*(phidot*dQp + W*Qp)
        self.assertNotEqual(sp.simplify(first-second), 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
