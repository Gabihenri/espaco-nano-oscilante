#!/usr/bin/env python3
"""Etapa 231: variação independente do canal B em lapse, shift e amplitude tensorial."""
import sympy as sp
import unittest

t = sp.symbols("t", real=True)
a, kappa, C = sp.symbols("a kappa C", nonzero=True, real=True)
alpha = sp.Function("alpha")(t)
chi = sp.Function("chi")(t)
h = sp.Function("h")(t)
dalpha = sp.Symbol("delta_alpha")
dchi = sp.Symbol("delta_chi")
dh = sp.Function("delta_h")(t)

# From T=e/4 and S=(s tensor s/a**2) chi:
# tr(T S) = C chi/(4 a**2), C := e_ij s_i s_j.
B = -a**3 * alpha * (C * chi / (4 * a**2)) / kappa
B = sp.simplify(B)
L = B * sp.diff(h, t)

B_alpha = sp.diff(B, alpha)
B_chi = sp.diff(B, chi)
B_alphachi = sp.diff(B_alpha, chi)
Hessian = sp.hessian(B, (alpha, chi))

# Independent variations before imposing lapse/shift constraints.
delta_B = B_alpha * dalpha + B_chi * dchi
delta_L = sp.diff(h, t) * delta_B + B * sp.diff(dh, t)
boundary_density = sp.diff(B * dh, t)
bulk_h_density = -sp.diff(B, t) * dh
EL_alpha = sp.diff(L, alpha)
EL_chi = sp.diff(L, chi)
EL_h = -sp.diff(sp.diff(L, sp.diff(h, t)), t)

class Stage231Tests(unittest.TestCase):
    def test_reduced_fourier_coefficient(self):
        self.assertEqual(sp.simplify(B + a * C * alpha * chi / (4 * kappa)), 0)

    def test_first_partial_derivatives(self):
        self.assertEqual(sp.simplify(B_alpha + a * C * chi / (4 * kappa)), 0)
        self.assertEqual(sp.simplify(B_chi + a * C * alpha / (4 * kappa)), 0)

    def test_mixed_and_pure_second_derivatives(self):
        self.assertEqual(sp.simplify(B_alphachi + a * C / (4 * kappa)), 0)
        self.assertEqual(sp.diff(B, alpha, 2), 0)
        self.assertEqual(sp.diff(B, chi, 2), 0)

    def test_hessian_structure(self):
        expected = sp.Matrix([[0, -a * C / (4 * kappa)],
                              [-a * C / (4 * kappa), 0]])
        self.assertEqual(Hessian.applyfunc(sp.simplify), expected)

    def test_independent_first_variation_of_B(self):
        expected = -a * C / (4 * kappa) * (chi * dalpha + alpha * dchi)
        self.assertEqual(sp.simplify(delta_B - expected), 0)

    def test_first_variation_of_action_splits(self):
        self.assertEqual(sp.simplify(delta_L - boundary_density - bulk_h_density
                                     - sp.diff(h, t) * delta_B), 0)

    def test_euler_lagrange_channels(self):
        self.assertEqual(sp.simplify(EL_alpha - B_alpha * sp.diff(h, t)), 0)
        self.assertEqual(sp.simplify(EL_chi - B_chi * sp.diff(h, t)), 0)
        self.assertEqual(sp.simplify(EL_h + sp.diff(B, t)), 0)

    def test_time_derivative_keeps_alpha_and_chi_rates(self):
        expected = -C / (4 * kappa) * (
            sp.diff(a, t) * alpha * chi
            + a * sp.diff(alpha, t) * chi
            + a * alpha * sp.diff(chi, t)
        )
        # a is a fixed background symbol in the independent-field variation;
        # this identity is a general product-rule check with a(t).
        at = sp.Function("a")(t)
        Bt = -at * C * alpha * chi / (4 * kappa)
        expected_t = -C / (4 * kappa) * (
            sp.diff(at, t) * alpha * chi
            + at * sp.diff(alpha, t) * chi
            + at * alpha * sp.diff(chi, t)
        )
        self.assertEqual(sp.simplify(sp.diff(Bt, t) - expected_t), 0)

if __name__ == "__main__":
    print("B(alpha, chi) =", sp.sstr(B))
    print("dB/dalpha =", sp.sstr(B_alpha))
    print("dB/dchi =", sp.sstr(B_chi))
    print("mixed derivative =", sp.sstr(B_alphachi))
    print("Hessian =", sp.sstr(Hessian))
    print("EL_alpha =", sp.sstr(EL_alpha))
    print("EL_chi =", sp.sstr(EL_chi))
    print("EL_h =", sp.sstr(EL_h))
    unittest.main(verbosity=2)
