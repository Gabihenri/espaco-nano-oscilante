#!/usr/bin/env python3
"""Etapa 249: variação do funcional candidato associado ao resíduo tensorial."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
Qp,Qq,Dp,Dq=sp.symbols("Q_p Q_q dot_Q_p dot_Q_q")
c1,c3,d,J=sp.Function("c1")(t),sp.Function("c3")(t),sp.Function("d")(t),sp.Function("J")(t)
P=c1*Qp*Dq+c3*Qq*Dp+d*Qp*Qq
L=J*P
ELp=sp.diff(L,Qp)-sp.diff(sp.diff(L,Dp),t)
ELq=sp.diff(L,Qq)-sp.diff(sp.diff(L,Dq),t)
ELp_expected=J*(c1-c3)*Dq+(J*d-sp.diff(J*c3,t))*Qq
ELq_expected=J*(c3-c1)*Dp+(J*d-sp.diff(J*c1,t))*Qp

# Source residual Delta = G(H P - Pdot), with arbitrary temporal measure mu.
mu,G,H,h=sp.symbols("mu G H h", cls=sp.Function)
mut,Gt,Ht,ht=mu(t),G(t),H(t),h(t)
Pdot=sp.diff(P,t).subs({sp.diff(Qp,t):Dp,sp.diff(Qq,t):Dq,
                       sp.diff(Dp,t):sp.symbols("DDp"),
                       sp.diff(Dq,t):sp.symbols("DDq")})
# Integrate -mu*h*G*Pdot by parts: boundary + derivative(mu*h*G)*P.
J_from_measure=sp.diff(mut*Gt*ht,t)+mut*Gt*Ht

class Stage249Tests(unittest.TestCase):
    def test_scalar_euler_lagrange_pullback(self):
        self.assertEqual(sp.simplify(ELp-ELp_expected),0)
        self.assertEqual(sp.simplify(ELq-ELq_expected),0)

    def test_cross_velocity_hessian_vanishes(self):
        self.assertEqual(sp.diff(L,Dp,Dq),0)
        self.assertEqual(sp.diff(L,Dp,Dp),0)
        self.assertEqual(sp.diff(L,Dq,Dq),0)

    def test_first_order_cross_coupling(self):
        self.assertEqual(sp.simplify(sp.diff(ELp,Dq)-J*(c1-c3)),0)
        self.assertEqual(sp.simplify(sp.diff(ELq,Dp)-J*(c3-c1)),0)

    def test_integrated_by_parts_coefficient(self):
        expected=mut*Gt*Ht+sp.diff(mut*Gt,t)*ht+mut*Gt*sp.diff(ht,t)
        self.assertEqual(sp.simplify(J_from_measure-expected),0)

    def test_boundary_is_not_measure_independent(self):
        # The bulk coefficient contains hdot and h independently for arbitrary h.
        self.assertEqual(sp.diff(J_from_measure,sp.diff(ht,t)),mut*Gt)
        self.assertEqual(sp.diff(J_from_measure,ht),sp.diff(mut*Gt,t))
        self.assertNotEqual(sp.simplify(mut*Gt),0)

if __name__=="__main__":
    unittest.main(verbosity=2)
