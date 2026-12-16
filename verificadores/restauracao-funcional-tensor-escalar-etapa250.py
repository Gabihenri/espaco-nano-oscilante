#!/usr/bin/env python3
"""Etapa 250: restaura h_g A + B dot(h_g) e verifica a variação conjunta."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
Qp,Qq,h=sp.Function("Qp")(t),sp.Function("Qq")(t),sp.Function("h")(t)
Dp,Dq,Dh=sp.diff(Qp,t),sp.diff(Qq,t),sp.diff(h,t)
Ap,Aq,Kp,Kq,v,Wp,Wq=sp.symbols("A_p A_q K_p K_q v W_p W_q", nonzero=True)
m1,m2,g11,g12,g21,g22,b1,b2=sp.symbols(
    "m1 m2 g11 g12 g21 g22 b1 b2", real=True)
alpha_p,alpha_q=Ap*Qp,Aq*Qq
chi_p=Kp*(v*Dp+Wp*Qp)
chi_q=Kq*(v*Dq+Wq*Qq)

Astatic=(m1*Qp*chi_q+g11*alpha_p*chi_q
         +m2*Qq*chi_p+g12*alpha_q*chi_p
         +(g21+g22)*chi_p*chi_q)
Bcoef=b1*alpha_p*chi_q+b2*alpha_q*chi_p
L_correct=h*Astatic+Bcoef*Dh
L_omitted=Astatic+Bcoef*Dh

def EL(L,x):
    return sp.diff(L,x)-sp.diff(sp.diff(L,sp.diff(x,t)),t)

ELp=sp.expand(EL(L_correct,Qp))
ELq=sp.expand(EL(L_correct,Qq))
ELh=sp.expand(EL(L_correct,h))

# Independent-variable derivatives before the restriction pullback.
Ealpha_p=h*g11*chi_q+Dh*b1*chi_q
Ealpha_q=h*g12*chi_p+Dh*b2*chi_p
Echi_p=h*(m2*Qq+g12*alpha_q+(g21+g22)*chi_q)+Dh*b2*alpha_q
Echi_q=h*(m1*Qp+g11*alpha_p+(g21+g22)*chi_p)+Dh*b1*alpha_p
ELp_chain=(h*m1*chi_q + Ap*Ealpha_p + Kp*Wp*Echi_p
           -sp.diff(Kp*v*Echi_p,t))
ELq_chain=(h*m2*chi_p + Aq*Ealpha_q + Kq*Wq*Echi_q
           -sp.diff(Kq*v*Echi_q,t))
ELh_expected=Astatic-sp.diff(Bcoef,t)

class Stage250Tests(unittest.TestCase):
    def test_tensor_euler_lagrange_includes_static_A(self):
        self.assertEqual(sp.simplify(ELh-ELh_expected),0)
        self.assertEqual(sp.simplify(ELh-EL(Astatic+Bcoef*Dh,h)),0)

    def test_omitted_h_factor_changes_tensor_equation(self):
        wrong=EL(L_omitted,h)
        self.assertEqual(sp.simplify(ELh-wrong-Astatic),0)
        self.assertNotEqual(sp.simplify(Astatic),0)

    def test_scalar_chain_rule_for_both_modes(self):
        self.assertEqual(sp.simplify(ELp-ELp_chain),0)
        self.assertEqual(sp.simplify(ELq-ELq_chain),0)

    def test_joint_velocity_hessian(self):
        variables=[Dp,Dq,Dh]
        Hess=sp.hessian(L_correct,variables)
        self.assertEqual(sp.simplify(Hess[0,1]-
                         h*(g21+g22)*Kp*Kq*v**2),0)
        self.assertEqual(sp.simplify(Hess[0,2]-
                         b2*Aq*Qq*Kp*v),0)
        self.assertEqual(sp.simplify(Hess[1,2]-
                         b1*Ap*Qp*Kq*v),0)
        self.assertEqual(sp.simplify(Hess[0,0]),0)
        self.assertEqual(sp.simplify(Hess[1,1]),0)
        self.assertEqual(sp.simplify(Hess[2,2]),0)

    def test_static_and_derivative_sectors_are_distinct(self):
        self.assertTrue(ELh.has(m1,m2,g11,g12,g21,g22))
        self.assertTrue(ELh.has(b1,b2))
        self.assertEqual(sp.simplify(ELh-(Astatic-sp.diff(Bcoef,t))),0)

if __name__=="__main__":
    unittest.main(verbosity=2)
