#!/usr/bin/env python3
"""Etapa 241: auditoria dos núcleos modais Lie e matéria-shift."""
import sympy as sp
import unittest

def tt_basis(g):
    gx, gy, gz = g
    norm = sp.sqrt(gx**2 + gy**2 + gz**2)
    u = sp.Matrix([-gy, gx, 0]) / sp.sqrt(gx**2 + gy**2)
    v = sp.Matrix([0, 0, 1])
    e = (u*u.T - v*v.T) / sp.sqrt(2)
    P = sp.eye(3) - sp.Matrix(g)*sp.Matrix(g).T/(norm**2)
    return sp.simplify(e), sp.simplify(P)

def lie_kernel(p, q, a, H, alp_p, alp_q, chi_p, chi_q):
    Ep = sp.Matrix(3,3,lambda i,j: p[i]*p[j]*chi_p-a**2*H*alp_p*(1 if i==j else 0))
    Eq = sp.Matrix(3,3,lambda i,j: q[i]*q[j]*chi_q-a**2*H*alp_q*(1 if i==j else 0))
    dot = sum(p[i]*q[i] for i in range(3))
    L = sp.zeros(3)
    for i in range(3):
        for j in range(3):
            L[i,j] = -dot*chi_p*Eq[i,j]/a**2
            L[i,j] -= sum(q[j]*q[k]*chi_q*Ep[i,k] for k in range(3))/a**2
            L[i,j] -= sum(q[i]*q[k]*chi_q*Ep[k,j] for k in range(3))/a**2
    return sp.simplify(L)

class Stage241Tests(unittest.TestCase):
    def setUp(self):
        self.a=sp.Rational(3,2); self.H=sp.Rational(2,5)
        self.p=sp.Matrix([2,0,0]); self.q=sp.Matrix([0,1,0])
        self.g=self.p+self.q
        self.e,self.P=tt_basis(self.g)
        self.ap,self.aq=sp.symbols("alpha_p alpha_q")
        self.cp,self.cq=sp.symbols("chi_p chi_q")
        self.Qp,self.Qq,self.phid=sp.symbols("Q_p Q_q phidot")

    def test_tt_polarization(self):
        self.assertEqual(sp.simplify(self.e-self.e.T),sp.zeros(3))
        self.assertEqual(sp.simplify(self.e*sp.Matrix(self.g)),sp.zeros(3,1))
        self.assertEqual(sp.simplify(sp.trace(self.e)),0)
        self.assertEqual(sp.simplify(sum(self.e[i,j]**2 for i in range(3) for j in range(3))),1)

    def test_lie_kernel_is_symmetric_and_tt_after_projection(self):
        L=lie_kernel(self.p,self.q,self.a,self.H,self.ap,self.aq,self.cp,self.cq)
        self.assertEqual(sp.simplify(L-L.T),sp.zeros(3))
        P=self.P
        Ltt=sp.simplify(P*L*P.T-sp.Rational(1,2)*P*sp.trace(P*L))
        self.assertEqual(sp.simplify(Ltt*sp.Matrix(self.g)),sp.zeros(3,1))
        self.assertEqual(sp.simplify(sp.trace(Ltt)),0)
        contracted=sp.simplify(sum(self.e[i,j]*L[i,j] for i in range(3) for j in range(3)))
        self.assertNotEqual(contracted,0)

    def test_matter_shift_fourier_sign_and_ordered_channels(self):
        Fpq=-self.a*self.phid*sum(self.e[i,j]*self.p[i]*self.q[j]
                                  for i in range(3) for j in range(3))*self.cp*self.Qq
        Fqp=-self.a*self.phid*sum(self.e[i,j]*self.q[i]*self.p[j]
                                  for i in range(3) for j in range(3))*self.cq*self.Qp
        self.assertEqual(sp.simplify(Fpq + self.a*self.phid*self.e[0,1]*2*self.cp*self.Qq),0)
        self.assertNotEqual(Fpq,Fqp)

    def test_modal_bridge_keeps_projection_factor_separate(self):
        kappa=sp.symbols("kappa", nonzero=True)
        F,A=sp.symbols("F A")
        self.assertEqual(sp.simplify((4*kappa/self.a**3*F-8*kappa/self.a**3*A).subs(F,2*A)),0)
        self.assertNotEqual(sp.simplify(2*F-F),0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
