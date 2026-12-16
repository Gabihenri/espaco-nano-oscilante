#!/usr/bin/env python3
"""Etapa 230: reconstrução variacional do funcional temporal B dot h."""
import sympy as sp
import unittest

t = sp.symbols("t", real=True)
h = sp.Function("h")(t)
B = sp.Function("B")(t)
f = sp.Function("f")(t)
H = sp.Function("H")(t)
hd = sp.diff(h, t)
Bd = sp.diff(B, t)
fd = sp.diff(f, t)

# Cubic action coefficient: L_B = B(t) hdot(t).
L_B = B * hd
EL_h = sp.diff(L_B, h) - sp.diff(sp.diff(L_B, hd), t)

# First variation, keeping endpoint term explicit.
delta_h = sp.Function("delta_h")(t)
delta_L = B * sp.diff(delta_h, t)
boundary_density = sp.diff(B * delta_h, t)
bulk_density = -Bd * delta_h

# Source normalization used in the ADM/action comparison.
# f=8*kappa/a^3 implies fdot=-3 H f.
source_term = f * Bd
source_boundary = f * B
source_bulk = -sp.diff(f, t) * B

class Stage230Tests(unittest.TestCase):
    def test_euler_lagrange_is_minus_Bdot(self):
        self.assertEqual(sp.simplify(EL_h + Bd), 0)

    def test_first_variation_splits_into_boundary_and_bulk(self):
        self.assertEqual(sp.simplify(delta_L - boundary_density - bulk_density), 0)

    def test_source_integration_by_parts_identity_general_f(self):
        # f Bdot = d(fB)/dt - fdot B
        self.assertEqual(
            sp.simplify(source_term - (sp.diff(source_boundary, t) + source_bulk)),
            0,
        )

    def test_cosmological_weight_produces_plus_three_H_f_B(self):
        relation = sp.diff(f, t) + 3 * H * f
        weighted_bulk = 3 * H * f * B
        self.assertEqual(sp.simplify(source_bulk - weighted_bulk + relation * B), 0)

    def test_action_and_source_boundary_terms_are_not_conflated(self):
        # Action variation has [B delta h]; source diagnostic has [f B].
        self.assertNotEqual(sp.simplify(B * delta_h - f * B), 0)

if __name__ == "__main__":
    print("L_B =", sp.sstr(L_B))
    print("EL_h =", sp.sstr(EL_h))
    print("delta L_B = d(B delta h)/dt - Bdot delta h")
    print("f Bdot = d(f B)/dt + 3 H f B when fdot=-3 H f")
    unittest.main(verbosity=2)
