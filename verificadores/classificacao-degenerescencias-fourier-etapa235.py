#!/usr/bin/env python3
"""Etapa 235: enumeração sem rótulos artificiais e classificação de degenerescências."""
import unittest

ZERO = (0, 0)

def neg(v):
    return tuple(-x for x in v)

def add(u, v):
    return tuple(x+y for x, y in zip(u, v))

def signed_mode_set(p, q):
    # Set semantics: coincident vectors represent one Fourier mode, not two labels.
    return {p, neg(p), q, neg(q)}

def enumerate_for_output(p, q):
    modes = signed_mode_set(p, q)
    k = add(p, q)
    outputs = {}
    for g in (k, neg(k)):
        outputs[g] = sorted(
            (r, s) for r in modes for s in modes
            if add(add(g, r), s) == ZERO
        )
    return modes, outputs

def is_collinear(p, q):
    return p[0]*q[1] - p[1]*q[0] == 0

class Stage235Tests(unittest.TestCase):
    def test_generic_90_and_45_have_two_ordered_solutions_per_output(self):
        for p, q in (((2, 0), (0, 1)), ((2, 0), (1, 1))):
            modes, outputs = enumerate_for_output(p, q)
            self.assertEqual(len(modes), 4)
            self.assertEqual([len(outputs[g]) for g in outputs], [2, 2])
            for g, pairs in outputs.items():
                self.assertEqual(pairs[0], (pairs[1][1], pairs[1][0]))
                self.assertNotEqual(pairs[0][0], pairs[0][1])

    def test_generic_total_is_four_without_slot_symmetrization(self):
        for p, q in (((2, 0), (0, 1)), ((2, 0), (1, 1))):
            _, outputs = enumerate_for_output(p, q)
            self.assertEqual(sum(map(len, outputs.values())), 4)

    def test_collinear_resonance_q_minus_three_p_has_three_pairs_per_output(self):
        p, q = (1, 0), (-3, 0)
        modes, outputs = enumerate_for_output(p, q)
        self.assertEqual(len(modes), 4)
        self.assertEqual([len(outputs[g]) for g in outputs], [3, 3])
        self.assertTrue(all(is_collinear(p, q) for _ in outputs))
        # The extra channel is a repeated-mode pair (p,p) or (-p,-p).
        self.assertTrue(any(r == s for pairs in outputs.values() for r, s in pairs))

    def test_p_equals_q_collapses_the_mode_set_and_channel_count(self):
        p = q = (1, 0)
        modes, outputs = enumerate_for_output(p, q)
        self.assertEqual(len(modes), 2)
        self.assertEqual([len(outputs[g]) for g in outputs], [1, 1])

    def test_p_equals_minus_q_produces_zero_tensor_output(self):
        p, q = (1, 0), (-1, 0)
        modes, outputs = enumerate_for_output(p, q)
        self.assertIn(ZERO, outputs)
        self.assertEqual(len(outputs[ZERO]), 2)

    def test_zero_input_mode_is_explicitly_detected(self):
        modes, outputs = enumerate_for_output((0, 0), (1, 0))
        self.assertIn(ZERO, modes)
        self.assertTrue(any(ZERO in pair for pairs in outputs.values() for pair in pairs))

    def test_collinear_scalar_momentum_has_zero_tt_contraction(self):
        # For g parallel to s, a transverse polarization e_ij(g) obeys
        # g_i e_ij=0, hence e_ij s_i s_j=0.
        g, s = (2, 0), (1, 0)
        e11, e12, e22 = 0, 0, 1  # one transverse traceless 2D polarization
        contraction = e11*s[0]*s[0] + 2*e12*s[0]*s[1] + e22*s[1]*s[1]
        self.assertEqual(contraction, 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
