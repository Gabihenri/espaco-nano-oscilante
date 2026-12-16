#!/usr/bin/env python3
"""Etapa 251: auditoria retroativa do pullback hQQ e invariância do resíduo fonte."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
Qp,Qq,h=sp.Function("Qp")(t),sp.Function("Qq")(t),sp.Function("h")(t)
Dp,Dq,Dh=sp.diff(Qp,t),sp.diff(Qq,t),sp.diff(h,t)
Ap,Aq,Kp,Kq,v,Wp,Wq=sp.symbols("Ap Aq Kp Kq v Wp Wq", nonzero=True)
m1,m2,g11,g12,g21,g22,b1,b2=sp.symbols(
    "m1 m2 g11 g12 g21 g22 b1 b2", real=True)
alpha_p,alpha_q=Ap*Qp,Aq*Qq
chi_p=Kp*(v*Dp+Wp*Qp)
chi_q=Kq*(v*Dq+Wq*Qq)

Astatic=(m1*Qp*chi_q+g11*alpha_p*chi_q
         +m2*Qq*chi_p+g12*alpha_q*chi_p
         +(g21+g22)*chi_p*chi_q)
Bsum=b1*alpha_p*chi_q+b2*alpha_q*chi_p
L=h*Astatic+Bsum*Dh

def EL(expr,x):
    return sp.diff(expr,x)-sp.diff(sp.diff(expr,sp.diff(x,t)),t)

ELp,ELq,ELh=EL(L,Qp),EL(L,Qq),EL(L,h)
Ealpha_p=h*g11*chi_q+Dh*b1*chi_q
Ealpha_q=h*g12*chi_p+Dh*b2*chi_p
Echi_p=h*(m2*Qq+g12*alpha_q+(g21+g22)*chi_q)+Dh*b2*alpha_q
Echi_q=h*(m1*Qp+g11*alpha_p+(g21+g22)*chi_p)+Dh*b1*alpha_p
chain_p=(h*m1*chi_q+Ap*Ealpha_p+Kp*Wp*Echi_p-sp.diff(Kp*v*Echi_p,t))
chain_q=(h*m2*chi_p+Aq*Ealpha_q+Kq*Wq*Echi_q-sp.diff(Kq*v*Echi_q,t))

class Stage251Tests(unittest.TestCase):
    def test_correct_tensor_source_is_A_minus_dotB(self):
        self.assertEqual(sp.simplify(ELh-(Astatic-sp.diff(Bsum,t))),0)

    def test_old_etapa244_form_misses_exactly_A(self):
        old_L=Astatic+Bsum*Dh
        old_tensor=EL(old_L,h)
        self.assertEqual(sp.simplify(ELh-old_tensor-Astatic),0)

    def test_both_scalar_pullbacks_match_chain_rule(self):
        self.assertEqual(sp.simplify(ELp-chain_p),0)
        self.assertEqual(sp.simplify(ELq-chain_q),0)

    def test_two_orderings_are_not_collapsed(self):
        self.assertEqual(sp.diff(Bsum,Dp),b2*Aq*Qq*Kp*v)
        self.assertEqual(sp.diff(Bsum,Dq),b1*Ap*Qp*Kq*v)
        self.assertNotEqual(sp.simplify(Bsum-2*b1*alpha_p*chi_q),0)

    def test_joint_hessian_mixed_entries(self):
        Hvel=sp.hessian(L,[Dp,Dq,Dh])
        self.assertEqual(sp.simplify(Hvel[0,1]-h*(g21+g22)*Kp*Kq*v**2),0)
        self.assertEqual(sp.simplify(Hvel[0,2]-b2*Aq*Qq*Kp*v),0)
        self.assertEqual(sp.simplify(Hvel[1,2]-b1*Ap*Qp*Kq*v),0)

    def test_stage246_source_is_the_correct_tensor_variation(self):
        # Etapa 246 compares the ADM source against A_shift+A_grav-dot(B).
        # This is precisely the h_g Euler derivative of h_g*A+B*dot(h_g).
        source_from_action=ELh
        source_used_in_stage246=Astatic-sp.diff(Bsum,t)
        self.assertEqual(sp.simplify(source_from_action-source_used_in_stage246),0)

if __name__=="__main__":
    unittest.main(verbosity=2)
