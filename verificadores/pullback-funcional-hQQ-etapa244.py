#!/usr/bin/env python3
"""Etapa 244 corrigida na Etapa 251: L = h*A + B*dot(h)."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
def f(name): return sp.Function(name)(t)

class Stage244CorrectedTests(unittest.TestCase):
    def setUp(self):
        self.Ap,self.Kp,self.Kq=f("A_p"),f("K_p"),f("K_q")
        self.phi,self.Wp,self.Wq=f("phidot"),f("W_p"),f("W_q")
        self.m,self.g1,self.g2,self.b=f("m"),f("g1"),f("g2"),f("b")
        self.Qp,self.Qq,self.h=f("Q_p"),f("Q_q"),f("h")
        self.alpha=self.Ap*self.Qp
        self.chip=self.Kp*(self.phi*sp.diff(self.Qp,t)+self.Wp*self.Qp)
        self.chiq=self.Kq*(self.phi*sp.diff(self.Qq,t)+self.Wq*self.Qq)
        self.hdot=sp.diff(self.h,t)
        self.A=self.m*self.Qp*self.chiq+self.g1*self.alpha*self.chiq+self.g2*self.chip*self.chiq
        self.B=self.b*self.alpha*self.chiq
        self.L=self.h*self.A+self.B*self.hdot

    def EL(self,L,q):
        return sp.diff(L,q)-sp.diff(sp.diff(L,sp.diff(q,t)),t)

    def test_Qp_full_chain_rule(self):
        alpha,chip,chiq,hdot=sp.symbols("alpha chip chiq hdot")
        L0=self.h*(self.m*self.Qp*chiq+self.g1*alpha*chiq+self.g2*chip*chiq)+self.b*alpha*chiq*hdot
        Ealpha=sp.diff(L0,alpha).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq,hdot:self.hdot})
        Echip=sp.diff(L0,chip).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq})
        direct=sp.diff(L0,self.Qp).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq,hdot:self.hdot})
        pullback=direct+self.Ap*Ealpha+self.Kp*self.Wp*Echip-sp.diff(self.Kp*self.phi*Echip,t)
        self.assertEqual(sp.simplify(self.EL(self.L,self.Qp)-pullback),0)

    def test_Qq_full_chain_rule(self):
        alpha,chip,chiq,hdot=sp.symbols("alpha chip chiq hdot")
        L0=self.h*(self.m*self.Qp*chiq+self.g1*alpha*chiq+self.g2*chip*chiq)+self.b*alpha*chiq*hdot
        Echiq=sp.diff(L0,chiq).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq,hdot:self.hdot})
        pullback=self.Kq*self.Wq*Echiq-sp.diff(self.Kq*self.phi*Echiq,t)
        self.assertEqual(sp.simplify(self.EL(self.L,self.Qq)-pullback),0)

    def test_tensor_equation_contains_static_A(self):
        self.assertEqual(sp.simplify(self.EL(self.L,self.h)-(self.A-sp.diff(self.B,t))),0)

    def test_omitting_h_changes_tensor_equation_by_A(self):
        wrong=self.A+self.B*self.hdot
        wrong_EL=self.EL(wrong,self.h)
        self.assertEqual(sp.simplify(self.EL(self.L,self.h)-wrong_EL-self.A),0)

    def test_adjoint_terms_are_essential(self):
        alpha,chip,chiq,hdot=sp.symbols("alpha chip chiq hdot")
        L0=self.h*(self.m*self.Qp*chiq+self.g1*alpha*chiq+self.g2*chip*chiq)+self.b*alpha*chiq*hdot
        Echip=sp.diff(L0,chip).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq})
        complete=self.Kp*self.Wp*Echip-sp.diff(self.Kp*self.phi*Echip,t)
        incomplete=self.Kp*self.Wp*Echip
        self.assertNotEqual(sp.simplify(complete-incomplete),0)

if __name__=="__main__": unittest.main(verbosity=2)
