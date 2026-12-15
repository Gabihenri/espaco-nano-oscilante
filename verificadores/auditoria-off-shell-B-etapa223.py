#!/usr/bin/env python3
"""Etapa 223: separação simbólica off-shell/on-shell da derivada temporal de B."""
import unittest
import sympy as sp

t = sp.symbols("t", real=True)
C = sp.Function("C")(t)
pd = sp.Function("phidot")(t)
W = sp.Function("W")(t)
H = sp.Function("H")(t)
omega2 = sp.Function("omega2")(t)
q1 = sp.Function("Q1")(t)
q2 = sp.Function("Q2")(t)

F2 = pd * sp.diff(q2, t) + W * q2
B = C * q1 * F2
Bdot_off = sp.diff(B, t)
E2 = sp.diff(q2, t, 2) + 3 * H * sp.diff(q2, t) + omega2 * q2
q2dd_on = -3 * H * sp.diff(q2, t) - omega2 * q2
Bdot_on = sp.simplify(Bdot_off.subs(sp.diff(q2, t, 2), q2dd_on))
difference = sp.factor(Bdot_off - Bdot_on)

class Stage223Tests(unittest.TestCase):
    def test_off_shell_minus_on_shell_is_eom_multiple(self):
        self.assertTrue(sp.simplify(difference - C*q1*pd*E2) == 0)

    def test_on_shell_reduction_annihilates_difference(self):
        reduced = sp.simplify(difference.subs(sp.diff(q2, t, 2), q2dd_on))
        self.assertEqual(reduced, 0)

    def test_time_dependent_coefficients_are_retained(self):
        self.assertTrue(sp.simplify(difference / E2 - C*q1*pd) == 0)
        self.assertTrue(any(isinstance(x, sp.Derivative) for x in Bdot_off.atoms(sp.Derivative)))

if __name__ == "__main__":
    print("B(t) =", B)
    print("E_Q2 =", E2)
    print("dB_off - dB_on =", difference)
    unittest.main(verbosity=2)
