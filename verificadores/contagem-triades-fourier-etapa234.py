#!/usr/bin/env python3
"""Etapa 234: contagem de tríades ordenadas, conjugação e troca de slots."""
import unittest
from collections import Counter

def neg(v):
    return tuple(-x for x in v)

def add(u, v):
    return tuple(x+y for x, y in zip(u, v))

def enumerate_channels(p, q):
    """Modos assinados rotulados p±/q±; válida para p,q não coincidentes."""
    modes = [p, neg(p), q, neg(q)]
    K = add(p, q)
    tensors = [K, neg(K)]
    channels = []
    for g in tensors:
        for r in modes:
            for s in modes:
                if add(add(g, r), s) == (0,)*len(g):
                    channels.append((g, r, s))
    return channels

def conjugate(channel):
    g, r, s = channel
    return (neg(g), neg(r), neg(s))

def swap_slots(channel):
    g, r, s = channel
    return (g, s, r)

def orbit_partition(channels, transform):
    remaining = set(channels)
    orbits = []
    while remaining:
        seed = min(remaining)
        orbit = {seed, transform(seed)}
        orbits.append(orbit)
        remaining -= orbit
    return orbits

class Stage234Tests(unittest.TestCase):
    def setUp(self):
        self.configurations = {
            "90deg": ((2,0,0),(0,1,0)),
            "45deg": ((2,0,0),(1,1,0)),
        }

    def test_generic_ordered_channel_count(self):
        for p, q in self.configurations.values():
            channels = enumerate_channels(p, q)
            self.assertEqual(len(channels), 4)
            self.assertEqual(len(set(channels)), 4)

    def test_each_channel_has_unique_conjugate_partner(self):
        for p, q in self.configurations.values():
            channels = set(enumerate_channels(p, q))
            for channel in channels:
                self.assertIn(conjugate(channel), channels)
                self.assertNotEqual(channel, conjugate(channel))

    def test_conjugation_forms_two_pairs(self):
        for p, q in self.configurations.values():
            channels = set(enumerate_channels(p, q))
            pairs = orbit_partition(channels, conjugate)
            self.assertEqual(len(pairs), 2)
            self.assertTrue(all(len(pair) == 2 for pair in pairs))

    def test_slot_swap_is_distinct_for_noncoincident_modes(self):
        for p, q in self.configurations.values():
            channels = set(enumerate_channels(p, q))
            for channel in channels:
                self.assertIn(swap_slots(channel), channels)
                self.assertNotEqual(channel, swap_slots(channel))

    def test_swap_and_conjugation_generate_one_four_channel_orbit(self):
        for p, q in self.configurations.values():
            channels = set(enumerate_channels(p, q))
            seed = next(iter(channels))
            orbit = {seed, swap_slots(seed), conjugate(seed),
                     conjugate(swap_slots(seed))}
            self.assertEqual(orbit, channels)

    def test_conjugate_pair_sum_not_extra_half(self):
        # Symbolic slot amplitudes u_rs need not equal u_sr.
        # The full ordered sum is u_rs+u_sr+conj(u_rs)+conj(u_sr).
        # It equals 2 Re(u_rs+u_sr), not Re(u_rs+u_sr).
        import sympy as sp
        ur, ui, vr, vi = sp.symbols("u_r u_i v_r v_i", real=True)
        u, v = ur + sp.I*ui, vr + sp.I*vi
        expr = u + v + sp.conjugate(u) + sp.conjugate(v)
        self.assertEqual(sp.simplify(expr-2*sp.re(u+v)), 0)
        self.assertNotEqual(sp.simplify(expr-sp.re(u+v)), 0)

    def test_swap_is_not_a_symmetry_of_ordered_B_kernel(self):
        import sympy as sp
        alpha_r, alpha_s, chi_r, chi_s, c_rs, c_sr = sp.symbols(
            "alpha_r alpha_s chi_r chi_s c_rs c_sr")
        B_rs = c_rs*alpha_r*chi_s
        B_sr = c_sr*alpha_s*chi_r
        self.assertNotEqual(sp.simplify(B_rs-B_sr), 0)

    def test_degenerate_momentum_is_excluded_from_generic_count(self):
        # If p=q, the signed-mode set is a set with fewer distinct vectors.
        p = (2,0,0)
        self.assertEqual(len(set([p,neg(p),p,neg(p)])), 2)
        # The generic four-channel count must not be extrapolated to this case.

if __name__ == "__main__":
    unittest.main(verbosity=2)
