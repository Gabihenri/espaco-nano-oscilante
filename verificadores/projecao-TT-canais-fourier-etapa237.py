#!/usr/bin/env python3
"""Etapa 237: projeção TT exata dos canais de Fourier planares."""
import unittest
from fractions import Fraction

ZERO = (0, 0)

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def neg(a):
    return (-a[0], -a[1])

def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]

def modes(p, q):
    return {p, neg(p), q, neg(q)}

def channels(p, q, g):
    S = modes(p, q)
    return sorted((r, s) for r in S for s in S if add(add(g, r), s) == ZERO)

def tt_plus_contraction(k, s):
    """e+_ij(k) s_i s_j for k,s in xy and e+=(u_i u_j-v_i v_j)/sqrt(2).
    Returns the exact rational coefficient multiplying 1/sqrt(2).
    """
    k2 = k[0]*k[0] + k[1]*k[1]
    if k2 == 0:
        raise ValueError("TT polarization undefined for zero output momentum")
    return Fraction(cross(k, s)**2, k2)

def tt_cross_contraction(k, s):
    """The cross polarization has one z index; s_z=0, hence zero."""
    if k == ZERO:
        raise ValueError("TT polarization undefined for zero output momentum")
    return Fraction(0, 1)

def channel_report(p, q):
    g = add(p, q)
    if g == ZERO:
        return {"zero_output": True, "channels": channels(p, q, g), "values": None}
    cs = channels(p, q, g)
    return {
        "zero_output": False,
        "channels": cs,
        "values": [(r, s, tt_plus_contraction(g, s),
                    tt_cross_contraction(g, s)) for r, s in cs],
    }

class Stage237Tests(unittest.TestCase):
    def test_generic_90_degree_both_orderings_are_tt_active(self):
        p, q = (2, 0), (0, 1)
        report = channel_report(p, q)
        self.assertEqual(len(report["channels"]), 2)
        self.assertTrue(all(v[2] > 0 for v in report["values"]))
        self.assertEqual([v[2] for v in report["values"]], [Fraction(4, 5), Fraction(4, 5)])

    def test_generic_45_degree_both_orderings_are_tt_active(self):
        p, q = (2, 0), (1, 1)
        report = channel_report(p, q)
        self.assertEqual(len(report["channels"]), 2)
        self.assertTrue(all(v[2] > 0 for v in report["values"]))
        self.assertEqual([v[2] for v in report["values"]], [Fraction(2, 5), Fraction(2, 5)])

    def test_cross_polarization_vanishes_for_planar_scalar_modes(self):
        for p, q in (((2, 0), (0, 1)), ((2, 0), (1, 1))):
            g = add(p, q)
            for _, s in channels(p, q, g):
                self.assertEqual(tt_cross_contraction(g, s), 0)

    def test_resonance_q_minus_three_p_channels_are_tt_null(self):
        p, q = (1, 0), (-3, 0)
        g = add(p, q)
        cs = channels(p, q, g)
        self.assertEqual(len(cs), 3)
        self.assertTrue(all(tt_plus_contraction(g, s) == 0 for _, s in cs))

    def test_symmetric_resonance_p_minus_three_q_is_tt_null(self):
        p, q = (3, 0), (-1, 0)
        g = add(p, q)
        cs = channels(p, q, g)
        self.assertEqual(len(cs), 3)
        self.assertTrue(all(tt_plus_contraction(g, s) == 0 for _, s in cs))

    def test_coincident_inputs_have_zero_tt_contraction(self):
        p = q = (1, 0)
        g = add(p, q)
        cs = channels(p, q, g)
        self.assertEqual(len(cs), 1)
        self.assertEqual(tt_plus_contraction(g, cs[0][1]), 0)

    def test_zero_input_mode_gives_only_tt_null_channels(self):
        p, q = ZERO, (1, 0)
        g = add(p, q)
        cs = channels(p, q, g)
        self.assertEqual(len(cs), 2)
        self.assertTrue(all(tt_plus_contraction(g, s) == 0 for _, s in cs))

    def test_zero_output_is_rejected_as_separate_homogeneous_sector(self):
        p, q = (1, 0), (-1, 0)
        self.assertEqual(add(p, q), ZERO)
        with self.assertRaises(ValueError):
            tt_plus_contraction(ZERO, p)

    def test_nonzero_tt_contraction_requires_noncollinear_input_and_slot(self):
        p, q = (2, 0), (1, 1)
        g = add(p, q)
        self.assertNotEqual(cross(g, q), 0)
        self.assertGreater(tt_plus_contraction(g, q), 0)
        self.assertEqual(tt_plus_contraction(g, p), tt_plus_contraction(g, q))

if __name__ == "__main__":
    unittest.main(verbosity=2)
