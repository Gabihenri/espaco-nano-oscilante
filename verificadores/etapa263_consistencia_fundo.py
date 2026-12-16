#!/usr/bin/env python3
"""Etapa 263 — auditoria exata da consistência do fundo escalar em t=0."""
import sympy as sp
import unittest

t = sp.symbols("t", real=True)
th = sp.tanh(t)
s = 1 / sp.cosh(t)
H = sp.Rational(3, 10) - sp.Rational(1, 5) * th
pd = sp.sqrt(sp.Rational(2, 5)) * s
V = 3 * H**2 - s**2 / 5
Vdot = sp.diff(V, t)
Vphi_from_chain = sp.simplify(Vdot / pd)
pdot = sp.diff(pd, t)
kg_residual = sp.simplify(pdot + 3 * H * pd + Vphi_from_chain)
Vpp = sp.Rational(8, 5) * (1 - 2 * th**2) + sp.Rational(9, 10) * th
Vppp_from_chain = sp.simplify(sp.diff(Vpp, t) / pd)

class Etapa263ConsistencyTests(unittest.TestCase):
    def test_potential_derivative_matches_klein_gordon(self):
        self.assertEqual(kg_residual, 0)
    def test_reference_value_of_vphi_is_not_zero(self):
        exact = sp.simplify(Vphi_from_chain.subs(t, 0))
        self.assertEqual(exact, -sp.Rational(9, 10) * sp.sqrt(sp.Rational(2, 5)))
        self.assertNotEqual(exact, 0)
    def test_third_potential_derivative_reference_is_not_zero(self):
        exact = sp.simplify(Vppp_from_chain.subs(t, 0))
        self.assertEqual(exact, sp.Rational(9, 10) / sp.sqrt(sp.Rational(2, 5)))
        self.assertNotEqual(exact, 0)
    def test_potential_and_hubble_reference_values(self):
        self.assertEqual(H.subs(t, 0), sp.Rational(3, 10))
        self.assertEqual(pd.subs(t, 0), sp.sqrt(sp.Rational(2, 5)))
        self.assertEqual(V.subs(t, 0), sp.Rational(7, 100))
    def test_claimed_zero_derivative_breaks_scalar_equation(self):
        residual_if_zero = sp.simplify((pdot + 3 * H * pd).subs(t, 0))
        self.assertEqual(residual_if_zero, sp.Rational(9, 10) * sp.sqrt(sp.Rational(2, 5)))
        self.assertNotEqual(residual_if_zero, 0)

if __name__ == "__main__":
    print("Etapa 263 — auditoria exata da consistência do fundo escalar")
    print("V_phi(0) =", sp.simplify(Vphi_from_chain.subs(t, 0)))
    print("resíduo KG com V_phi=dV/dphi =", kg_residual)
    print("resíduo KG impondo V_phi(0)=0 =", sp.simplify((pdot + 3*H*pd).subs(t,0)))
    unittest.main(verbosity=2)
