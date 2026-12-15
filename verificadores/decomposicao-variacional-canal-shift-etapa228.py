#!/usr/bin/env python3
"""Etapa 228: decomposição variacional do canal EOM do shift."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
q=sp.Function("Q")(t)
alpha=sp.Function("alpha_r")(t)
H=sp.Function("H")(t)
Omega2=sp.Function("Omega2_s")(t)
G=sp.Function("G_rs")(t)
qd=sp.diff(q,t); qdd=sp.diff(q,t,2)
C=G*alpha
E=-qdd-3*H*qd-Omega2*q
Lraw=sp.expand(C*E)
J=-C*qd
Lbulk=sp.expand(sp.diff(C,t)*qd-3*H*C*qd-C*Omega2*q)

def EL(L,x):
    xd=sp.diff(x,t); xdd=sp.diff(x,t,2)
    return sp.diff(L,x)-sp.diff(sp.diff(L,xd),t)+sp.diff(sp.diff(L,xdd),t,2)

class Stage228Tests(unittest.TestCase):
    def test_integration_by_parts_identity(self):
        self.assertEqual(sp.simplify(Lraw-(Lbulk+sp.diff(J,t))),0)
    def test_q_euler_derivative_matches_reduced_form(self):
        self.assertEqual(sp.simplify(EL(Lraw,q)-EL(Lbulk,q)),0)
        expected=-C*Omega2-sp.diff(sp.diff(C,t)-3*H*C,t)
        self.assertEqual(sp.simplify(EL(Lraw,q)-expected),0)
    def test_lapse_slot_variation_returns_mode_eom(self):
        self.assertEqual(sp.simplify(sp.diff(Lraw,alpha)-G*E),0)
        self.assertEqual(sp.simplify(sp.diff(Lbulk,alpha)-G*E),0)
    def test_on_shell_density_does_not_imply_zero_q_variation(self):
        q_on={qdd:-3*H*qd-Omega2*q}
        self.assertNotEqual(sp.simplify(EL(Lraw,q).subs(q_on)),0)

if __name__=="__main__":
    print("E_s =",sp.sstr(E))
    print("C_rs =",sp.sstr(C))
    print("EL_Q =",sp.sstr(sp.factor(EL(Lraw,q))))
    unittest.main(verbosity=2)
