#!/usr/bin/env python3
"""Etapa 232: comparar variacao independente e variacao apos reduzir as restricoes."""
import sympy as sp
import unittest

t = sp.symbols("t", real=True)
kappa, C, s2 = sp.symbols("kappa C s2", nonzero=True, real=True)
a = sp.Function("a")(t)
H = sp.Function("H")(t)
phidot = sp.Function("phidot")(t)
Vphi = sp.Function("Vphi")(t)
V = sp.Function("V")(t)
Ar = sp.Function("A_r")(t)       # alpha_r = A_r Q_r
As = sp.Function("A_s")(t)       # alpha_s = A_s Q_s
Ks = sp.Function("K_s")(t)       # kappa a^2/(2 H s^2)
Qr = sp.Function("Q_r")(t)
Qs = sp.Function("Q_s")(t)
h = sp.Function("h")(t)

# Scalar constraints, with background functions held fixed under perturbation.
alpha_r = Ar * Qr
alpha_s = As * Qs
W = Vphi + 2 * V * As
chi_s = Ks * (phidot * sp.diff(Qs, t) + W * Qs)

# B = -a C alpha_r chi_s/(4 kappa); L = B hdot.
B_ind = -a * C * sp.Symbol("alpha_r") * sp.Symbol("chi_s") / (4 * kappa)
alpha_sym, chi_sym = sp.symbols("alpha_r chi_s")
B_generic = -a * C * alpha_sym * chi_sym / (4 * kappa)
L_generic = B_generic * sp.diff(h, t)
EL_alpha = sp.diff(L_generic, alpha_sym)
EL_chi = sp.diff(L_generic, chi_sym)

B_red = sp.simplify(B_generic.subs({alpha_sym: alpha_r, chi_sym: chi_s}))
L_red = B_red * sp.diff(h, t)
EL_Qr_direct = sp.diff(L_red, Qr) - sp.diff(sp.diff(L_red, sp.diff(Qr, t)), t)
EL_Qs_direct = sp.diff(L_red, Qs) - sp.diff(sp.diff(L_red, sp.diff(Qs, t)), t)

# Pullback / chain-rule expressions from independent lapse and shift variations.
EL_Qr_pullback = (Ar * EL_alpha.subs({alpha_sym: alpha_r, chi_sym: chi_s}))
EL_chi_reduced = EL_chi.subs({alpha_sym: alpha_r, chi_sym: chi_s})
EL_Qs_pullback = (
    Ks * W * EL_chi_reduced
    - sp.diff(Ks * phidot * EL_chi_reduced, t)
)

class Stage232Tests(unittest.TestCase):
    def test_constraint_substitution_for_lapse(self):
        self.assertEqual(sp.simplify(alpha_r - Ar * Qr), 0)

    def test_constraint_substitution_for_shift(self):
        self.assertEqual(sp.simplify(chi_s - Ks * (phidot * sp.diff(Qs,t) + W*Qs)), 0)

    def test_reduced_coefficient(self):
        expected = -a*C*Ar*Qr*Ks*(phidot*sp.diff(Qs,t)+W*Qs)/(4*kappa)
        self.assertEqual(sp.simplify(B_red-expected), 0)

    def test_qr_chain_rule(self):
        self.assertEqual(sp.simplify(EL_Qr_direct-EL_Qr_pullback), 0)

    def test_qs_chain_rule_with_derivative_term(self):
        self.assertEqual(sp.simplify(EL_Qs_direct-EL_Qs_pullback), 0)

    def test_qs_pullback_contains_adjoint_derivative(self):
        # The derivative term is essential whenever chi depends on Qdot.
        omitted = Ks * W * EL_chi_reduced
        self.assertNotEqual(sp.simplify(EL_Qs_direct-omitted), 0)

    def test_independent_lapse_shift_equations(self):
        self.assertEqual(sp.simplify(EL_alpha + a*C*chi_sym*sp.diff(h,t)/(4*kappa)), 0)
        self.assertEqual(sp.simplify(EL_chi + a*C*alpha_sym*sp.diff(h,t)/(4*kappa)), 0)

if __name__ == "__main__":
    print("B_reduced =", sp.sstr(B_red))
    print("EL_Qr direct =", sp.sstr(EL_Qr_direct))
    print("EL_Qr pullback =", sp.sstr(EL_Qr_pullback))
    print("EL_Qs direct =", sp.sstr(EL_Qs_direct))
    print("EL_Qs pullback =", sp.sstr(EL_Qs_pullback))
    unittest.main(verbosity=2)
