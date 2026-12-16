#!/usr/bin/env python3
"""Etapa 244: pullback variacional do funcional hQQ reduzido."""
import sympy as sp
import unittest

t=sp.symbols("t", real=True)
def f(name):
    return sp.Function(name)(t)

class Stage244Tests(unittest.TestCase):
    def setUp(self):
        # Background and mode-dependent coefficients are arbitrary smooth functions.
        self.Ap,self.Kp,self.Kq=f("A_p"),f("K_p"),f("K_q")
        self.phi,self.Wp,self.Wq=f("phidot"),f("W_p"),f("W_q")
        self.m,self.g1,self.g2,self.b=f("m"),f("g1"),f("g2"),f("b")
        self.Qp,self.Qq,self.h=f("Q_p"),f("Q_q"),f("h")
        self.alpha=self.Ap*self.Qp
        self.chip=self.Kp*(self.phi*sp.diff(self.Qp,t)+self.Wp*self.Qp)
        self.chiq=self.Kq*(self.phi*sp.diff(self.Qq,t)+self.Wq*self.Qq)
        self.hdot=sp.diff(self.h,t)

        # Independent-variable channel functional:
        # A_shift + A_grav = m Qp chiq + g1 alpha_p chiq + g2 chi_p chi_q;
        # B = b alpha_p chi_q, entering as B hdot.
        self.L_ind=(self.m*self.Qp*self.chiq
                    +self.g1*self.alpha*self.chiq
                    +self.g2*self.chip*self.chiq
                    +self.b*self.alpha*self.chiq*self.hdot)
        self.L_red=sp.expand(self.L_ind)

    def EL(self,L,q):
        return sp.diff(L,q)-sp.diff(sp.diff(L,sp.diff(q,t)),t)

    def test_reduced_EL_matches_full_chain_rule_for_Qp(self):
        # Independent-field Euler derivatives before pullback.
        alpha=sp.symbols("alpha_p")
        chip=sp.symbols("chi_p")
        chiq=sp.symbols("chi_q")
        hdot=sp.symbols("hdot")
        L0=(self.m*self.Qp*chiq+self.g1*alpha*chiq
            +self.g2*chip*chiq+self.b*alpha*chiq*hdot)
        Ealpha=sp.diff(L0,alpha).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq,hdot:self.hdot})
        Echip=sp.diff(L0,chip).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq})
        direct=sp.diff(L0,self.Qp).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq})
        pullback=(direct+self.Ap*Ealpha
                  +self.Kp*self.Wp*Echip
                  -sp.diff(self.Kp*self.phi*Echip,t))
        reduced=self.EL(self.L_red,self.Qp)
        self.assertEqual(sp.simplify(sp.expand(reduced-pullback)),0)

    def test_reduced_EL_matches_full_chain_rule_for_Qq(self):
        alpha=sp.symbols("alpha_p")
        chip=sp.symbols("chi_p")
        chiq=sp.symbols("chi_q")
        hdot=sp.symbols("hdot")
        L0=(self.m*self.Qp*chiq+self.g1*alpha*chiq
            +self.g2*chip*chiq+self.b*alpha*chiq*hdot)
        Echiq=sp.diff(L0,chiq).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq,hdot:self.hdot})
        pullback=(self.Kq*self.Wq*Echiq
                  -sp.diff(self.Kq*self.phi*Echiq,t))
        reduced=self.EL(self.L_red,self.Qq)
        self.assertEqual(sp.simplify(sp.expand(reduced-pullback)),0)

    def test_tensor_equation_is_minus_time_derivative_of_B(self):
        B=self.b*self.alpha*self.chiq
        tensor_EL=-sp.diff(B,t)
        reduced=sp.diff(self.L_red,self.h)-sp.diff(sp.diff(self.L_red,self.hdot),t)
        self.assertEqual(sp.simplify(sp.expand(reduced-tensor_EL)),0)

    def test_adjoint_terms_are_essential(self):
        alpha=sp.symbols("alpha_p")
        chip=sp.symbols("chi_p")
        chiq=sp.symbols("chi_q")
        hdot=sp.symbols("hdot")
        L0=(self.m*self.Qp*chiq+self.g1*alpha*chiq
            +self.g2*chip*chiq+self.b*alpha*chiq*hdot)
        Echip=sp.diff(L0,chip).subs({alpha:self.alpha,chip:self.chip,chiq:self.chiq})
        complete=self.Kp*self.Wp*Echip-sp.diff(self.Kp*self.phi*Echip,t)
        incomplete=self.Kp*self.Wp*Echip
        self.assertNotEqual(sp.simplify(sp.expand(complete-incomplete)),0)

    def test_same_mode_requires_combining_slot_variations(self):
        # If p=q, the same generalized coordinate receives both slot contributions.
        # The total variation is the sum, not either slot separately.
        alpha=sp.symbols("alpha")
        chi=sp.symbols("chi")
        hdot=sp.symbols("hdot")
        Q=sp.Function("Q")(t)
        K=sp.Function("K")(t)
        A=sp.Function("A")(t)
        ph=sp.Function("ph")(t)
        W=sp.Function("W")(t)
        m,g1,g2,b=sp.symbols("m g1 g2 b")
        chi_red=K*(ph*sp.diff(Q,t)+W*Q)
        alpha_red=A*Q
        L0=m*Q*chi+g1*alpha*chi+g2*chi**2+b*alpha*chi*hdot
        Lred=L0.subs({alpha:alpha_red,chi:chi_red})
        Ealpha=sp.diff(L0,alpha).subs({alpha:alpha_red,chi:chi_red})
        Echi=sp.diff(L0,chi).subs({alpha:alpha_red,chi:chi_red})
        direct=sp.diff(L0,Q).subs({alpha:alpha_red,chi:chi_red})
        chain=direct+A*Ealpha+K*W*Echi-sp.diff(K*ph*Echi,t)
        self.assertEqual(sp.simplify(sp.expand(self.EL(Lred,Q)-chain)),0)

if __name__=="__main__":
    unittest.main(verbosity=2)
