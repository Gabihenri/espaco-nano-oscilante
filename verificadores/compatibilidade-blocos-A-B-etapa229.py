#!/usr/bin/env python3
"""Etapa 229: auditoria de compatibilidade entre os blocos A e B.

Este teste é uma auditoria de escopo/regressão das identidades das Etapas
224–228. Não reconstrói a ação residual completa nem identifica Bdot com
uma densidade lagrangiana sem a integração temporal correspondente.
"""
import sympy as sp
import unittest

a, kappa, H, phidot = sp.symbols("a kappa H phidot", nonzero=True)
Ep, Eq = sp.symbols("E_p E_q")
Qp, Qq = sp.symbols("Q_p Q_q")
Qpd, Qqd = sp.symbols("Qdot_p Qdot_q")
sqrt2 = sp.sqrt(2)

# Reduced off-shell/on-shell differences of the derivative B block,
# reported by the closed signed-triad calculation in Etapa 224.
pref = -a**3 * kappa * phidot**2 / (8 * H**2)
B90 = sp.expand(pref * (Ep * Qq - Eq * Qp))
B45 = sp.expand(pref * Ep * Qq)

# Coefficient of Qdot_p Qdot_q in the static A residual after the
# linear lapse/shift constraints and background equations (Etapa 226).
A90_c11 = -sqrt2 * kappa**2 * phidot**2 / (8 * H**2)
A45_c11 = -sqrt2 * kappa**2 * phidot**2 / (16 * H**2)

class Stage229Tests(unittest.TestCase):
    def test_B_channels_are_linear_in_mode_EOM(self):
        for expr in (B90, B45):
            poly = sp.Poly(expr, Ep, Eq)
            self.assertEqual(poly.total_degree(), 1)
            self.assertEqual(sp.expand(expr.subs({Ep: 0, Eq: 0})), 0)

    def test_90_degree_keeps_two_shift_slots(self):
        self.assertEqual(sp.diff(B90, Ep), pref * Qq)
        self.assertEqual(sp.diff(B90, Eq), -pref * Qp)

    def test_45_degree_TT_projection_removes_q_EOM_slot(self):
        self.assertEqual(sp.diff(B45, Ep), pref * Qq)
        self.assertEqual(sp.diff(B45, Eq), 0)

    def test_static_A_velocity_coefficients_remain_nonzero(self):
        self.assertNotEqual(sp.simplify(A90_c11), 0)
        self.assertNotEqual(sp.simplify(A45_c11), 0)
        self.assertEqual(sp.simplify(A45_c11 / A90_c11), sp.Rational(1, 2))

    def test_blocks_have_distinct_audited_roles(self):
        # B is a difference in a time derivative/source block; A is a
        # static residual. Their formal variables and roles remain separate.
        self.assertTrue(B90.has(Ep, Eq))
        self.assertFalse(B90.has(Qpd, Qqd))
        self.assertTrue((A90_c11 * Qpd * Qqd).has(Qpd, Qqd))
        self.assertFalse((A90_c11 * Qpd * Qqd).has(Ep, Eq))

if __name__ == "__main__":
    print("B_90 =", sp.sstr(B90))
    print("B_45 =", sp.sstr(B45))
    print("A_C11_90 =", sp.sstr(A90_c11))
    print("A_C11_45 =", sp.sstr(A45_c11))
    print("Etapa 229: compatibility ledger only; no full-action equivalence claim.")
    unittest.main(verbosity=2)
