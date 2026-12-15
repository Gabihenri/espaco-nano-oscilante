#!/usr/bin/env python3
"""Etapa 226: redução do resíduo estático pelas equações de fundo."""
import sympy as sp
import unittest

a,k,H,pd,pdd = sp.symbols('a kappa H phidot phiddot', nonzero=True)
Qp,Qq,Qpd,Qqd = sp.symbols('Q_p Q_q Qdot_p Qdot_q')
V,Vp = sp.symbols('V V_phi')
SQ2=sp.sqrt(2)

def residual(angle):
    ap=k*pd*Qp/(2*H)
    aq=k*pd*Qq/(2*H)
    chi_p=k*a**2/(2*H*4)*(pd*Qpd+Vp*Qp+2*V*ap)
    q2=1 if angle=='90deg' else 2
    chi_q=k*a**2/(2*H*q2)*(pd*Qqd+Vp*Qq+2*V*aq)
    if angle=='90deg':
        delta=2*SQ2/(5*a**4)*(8*H*a**2*(ap*chi_q+aq*chi_p)
            +2*a**2*k*Qp*Qq-2*a**2*k*pd*(Qp*chi_q+Qq*chi_p)-5*chi_p*chi_q)
    else:
        delta=2*SQ2/(5*a**4)*(4*H*a**2*(ap*chi_q+aq*chi_p)
            +a**2*k*Qp*Qq-a**2*k*pd*(Qp*chi_q+Qq*chi_p)-5*chi_p*chi_q)
    # Background Friedmann and Klein-Gordon identities:
    # 3 H^2 = k (pd^2/2 + V), V_phi = -phiddot - 3 H phidot.
    bg={V:3*H**2/k-pd**2/2, Vp:-pdd-3*H*pd}
    return sp.factor(delta.subs(bg)), sp.factor(delta), bg

REDUCED={name:residual(name)[0] for name in ('90deg','45deg')}

def background_profile_identities():
    t,hc,h0,T,kap=sp.symbols('t Hc H0 T kappa', positive=True)
    z=t/T
    th=sp.tanh(z); sech=1/sp.cosh(z)
    C=sp.sqrt(2*h0*T/kap)
    Ht=hc-h0*th
    Hdot=-h0/T*sech**2
    pd_t=C/T*sech
    pdd_t=-pd_t*th/T
    Vt=(3*Ht**2-h0/T*sech**2)/kap
    Vpt=(-6*h0*Ht*sech+2*h0/T*th*sech)/(kap*C)
    fried=sp.factor(3*Ht**2-kap*(pd_t**2/2+Vt))
    ray=sp.factor(Hdot+kap*pd_t**2/2)
    kg=sp.factor(pdd_t+3*Ht*pd_t+Vpt)
    return fried,ray,kg

class Stage226Tests(unittest.TestCase):
    def test_explicit_background_solves_three_background_equations(self):
        self.assertEqual(background_profile_identities(),(0,0,0))

    def test_friedmann_reduction_eliminates_V(self):
        for name in REDUCED:
            self.assertFalse(REDUCED[name].has(V,Vp))

    def test_residual_remains_nonzero_after_background_reduction(self):
        for expr in REDUCED.values():
            self.assertNotEqual(sp.factor(expr),0)

    def test_reduced_residual_has_independent_mode_velocity_terms(self):
        for expr in REDUCED.values():
            self.assertNotEqual(sp.factor(sp.Poly(sp.expand(expr),Qp,Qpd,Qq,Qqd).coeff_monomial(Qpd*Qq)),0)
            self.assertNotEqual(sp.factor(sp.Poly(sp.expand(expr),Qp,Qpd,Qq,Qqd).coeff_monomial(Qp*Qqd)),0)
            self.assertNotEqual(sp.factor(sp.Poly(sp.expand(expr),Qp,Qpd,Qq,Qqd).coeff_monomial(Qpd*Qqd)),0)

    def test_reduction_is_exact_substitution(self):
        for name in ('90deg','45deg'):
            reduced, original, bg=residual(name)
            self.assertTrue(sp.simplify(original.subs(bg)-reduced) == 0)

if __name__=='__main__':
    print('Background identities (Friedmann, Raychaudhuri, Klein-Gordon):',
          background_profile_identities())
    for name,expr in REDUCED.items():
        print(f'\n[{name}] reduced residual = {sp.sstr(expr)}')
        poly=sp.Poly(sp.expand(expr),Qp,Qpd,Qq,Qqd)
        for monom,coef in poly.terms():
            print(f'  {monom}: {sp.factor(coef)}')
    unittest.main(verbosity=2)
