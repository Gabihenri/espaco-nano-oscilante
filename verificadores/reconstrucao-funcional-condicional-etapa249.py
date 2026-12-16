#!/usr/bin/env python3
"""Etapa 249: variação do funcional candidato associado ao resíduo tensorial."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
Qpf,Qqf=sp.Function("Q_p")(t),sp.Function("Q_q")(t)
Dp,Dq=sp.diff(Qpf,t),sp.diff(Qqf,t)
c1,c3,d,J=sp.Function("c1")(t),sp.Function("c3")(t),sp.Function("d")(t),sp.Function("J")(t)
P=c1*Qpf*Dq+c3*Qqf*Dp+d*Qpf*Qqf
L=J*P
ELp=sp.diff(L,Qpf)-sp.diff(sp.diff(L,Dp),t)
ELq=sp.diff(L,Qqf)-sp.diff(sp.diff(L,Dq),t)
ELp_expected=J*(c1-c3)*Dq+(J*d-sp.diff(J*c3,t))*Qqf
ELq_expected=J*(c3-c1)*Dp+(J*d-sp.diff(J*c1,t))*Qpf

mu,G,H,h=sp.symbols("mu G H h", cls=sp.Function)
mut,Gt,Ht,ht=mu(t),G(t),H(t),h(t)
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
        self.assertEqual(sp.diff(J_from_measure,sp.diff(ht,t)),mut*Gt)
        self.assertEqual(sp.diff(J_from_measure,ht),sp.diff(mut*Gt,t))
        self.assertNotEqual(sp.simplify(mut*Gt),0)

if __name__=="__main__":
    unittest.main(verbosity=2)
