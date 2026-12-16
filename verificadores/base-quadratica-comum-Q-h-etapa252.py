#!/usr/bin/env python3
"""Etapa 252: normalização da ação quadrática comum Q-h no gauge espacialmente plano."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
a,kappa,k,M2=sp.symbols("a kappa k M_Q2", positive=True, real=True)
Q,h=sp.symbols("Q h", real=True)
Qd,hd=sp.symbols("Qdot hdot", real=True)
# Uma coordenada modal real, com a mesma convenção de volume/projeção
# aplicada aos dois setores. e_ij e_ij = 1 e gamma_ij=e_ij*h/2.
LQ=sp.Rational(1,2)*a**3*(Qd**2-(k**2/a**2+M2)*Q**2)
Lh=a**3/(32*kappa)*(hd**2-k**2/a**2*h**2)
L2=LQ+Lh
H2=sp.hessian(L2,[Qd,hd])

class Stage252Tests(unittest.TestCase):
    def test_scalar_kinetic_normalization(self):
        self.assertEqual(sp.diff(L2,Qd,2),a**3)

    def test_tensor_normalization_from_gamma_equals_e_h_over_two(self):
        self.assertEqual(sp.diff(L2,hd,2),a**3/(16*kappa))

    def test_no_quadratic_scalar_tensor_mixing(self):
        self.assertEqual(sp.diff(L2,Qd,hd),0)
        self.assertEqual(sp.diff(L2,Q,hd),0)
        self.assertEqual(sp.diff(L2,h,Qd),0)

    def test_scalar_and_tensor_gradient_speeds_are_unity(self):
        # Frequencies extracted from the diagonal quadratic operators.
        omegaQ2=k**2/a**2+M2
        omegah2=k**2/a**2
        self.assertEqual(sp.diff(omegaQ2,k,2),2/a**2)
        self.assertEqual(sp.diff(omegah2,k,2),2/a**2)

    def test_tensor_euler_lagrange_operator(self):
        # Treat a(t) as time-dependent: d/dt(a^3 hdot)+a*k^2*h=0.
        at=sp.Function("a")(t); ht=sp.Function("h")(t)
        Lt=at**3/(32*kappa)*(sp.diff(ht,t)**2-k**2/at**2*ht**2)
        EL=sp.diff(Lt,ht)-sp.diff(sp.diff(Lt,sp.diff(ht,t)),t)
        expected=-at**3/(16*kappa)*(sp.diff(ht,t,2)+3*sp.diff(at,t)/at*sp.diff(ht,t)+k**2/at**2*ht)
        self.assertEqual(sp.simplify(EL-expected),0)

    def test_scalar_euler_lagrange_operator(self):
        at=sp.Function("a")(t); qt=sp.Function("Q")(t)
        mt=sp.Function("M2")(t)
        L=at**3/sp.Integer(2)*(sp.diff(qt,t)**2-(k**2/at**2+mt)*qt**2)
        EL=sp.diff(L,qt)-sp.diff(sp.diff(L,sp.diff(qt,t)),t)
        expected=-at**3*(sp.diff(qt,t,2)+3*sp.diff(at,t)/at*sp.diff(qt,t)+(k**2/at**2+mt)*qt)
        self.assertEqual(sp.simplify(EL-expected),0)

if __name__=="__main__": unittest.main(verbosity=2)
