#!/usr/bin/env python3
"""Etapa 227: identidade funcional de Euler–Lagrange para resíduos EOM."""
import sympy as sp
import unittest

t, w = sp.symbols("t omega", real=True)
q1, q2 = sp.Function("q1")(t), sp.Function("q2")(t)
qd1, qd2 = sp.diff(q1,t), sp.diff(q2,t)
qdd1, qdd2 = sp.diff(q1,t,2), sp.diff(q2,t,2)
qs=[q1,q2]; qds=[qd1,qd2]; qdds=[qdd1,qdd2]
L0 = sp.Rational(1,2)*(qd1**2+qd2**2-w**2*(q1**2+q2**2))
E=[sp.diff(L0,qs[i])-sp.diff(sp.diff(L0,qds[i]),t) for i in range(2)]
F=[q1*qds[1]+t*q2, qds[0]*q2+t*q1]
J=q1*qds[1]+q2*qd1
DeltaL=sp.expand(sum(F[i]*E[i] for i in range(2))+sp.diff(J,t))

def euler_lagrange(L,q,qd,qdd):
    return sp.diff(L,q)-sp.diff(sp.diff(L,qd),t)+sp.diff(sp.diff(L,qdd),t,2)

def frechet_adjoint_F(i,j):
    return sp.diff(F[i],qs[j])*E[i]-sp.diff(sp.diff(F[i],qds[j])*E[i],t)

def hessian_adjoint_term(i,j):
    if i != j:
        return sp.Integer(0)
    return -sp.diff(F[i],t,2)-w**2*F[i]

class Stage227Tests(unittest.TestCase):
    def test_base_eom(self):
        self.assertEqual(sp.simplify(E[0]+qdd1+w**2*q1),0)
        self.assertEqual(sp.simplify(E[1]+qdd2+w**2*q2),0)

    def test_euler_lagrange_product_identity(self):
        for j in range(2):
            lhs=euler_lagrange(DeltaL,qs[j],qds[j],qdds[j])
            rhs=sp.expand(sum(frechet_adjoint_F(i,j)+hessian_adjoint_term(i,j) for i in range(2)))
            self.assertEqual(sp.simplify(lhs-rhs),0)

    def test_total_derivative_has_zero_euler_derivative(self):
        for j in range(2):
            lhs=euler_lagrange(sp.diff(J,t),qs[j],qds[j],qdds[j])
            self.assertEqual(sp.simplify(lhs),0)

    def test_eom_factor_is_not_itself_zero_on_shell_mapping(self):
        for j in range(2):
            rhs=sp.expand(sum(frechet_adjoint_F(i,j)+hessian_adjoint_term(i,j) for i in range(2)))
            on_shell=rhs.subs({qdd1:-w**2*q1,qdd2:-w**2*q2})
            self.assertNotEqual(sp.simplify(on_shell),0)

if __name__ == "__main__":
    print("Base EOM:", [sp.sstr(x) for x in E])
    print("Delta L = F_i E_i + dJ/dt; F =", [sp.sstr(x) for x in F])
    unittest.main(verbosity=2)
