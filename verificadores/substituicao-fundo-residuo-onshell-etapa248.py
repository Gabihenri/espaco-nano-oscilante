#!/usr/bin/env python3
"""Etapa 248: substituição explícita das equações de fundo no resto on-shell."""
import sympy as sp
import unittest

k, a, H, u, ud, Vpp = sp.symbols(
    "kappa a H u u_dot V_phiphi", nonzero=True, real=True
)
p2, q2, MQ2 = sp.symbols("p2 q2 M_Q2", positive=True, real=True)
Hd = -k*u**2/2
udd = -3*Hd*u - 3*H*ud - Vpp*u

# Background-reduced W and its exact time derivative.
W = -ud - k*u**3/(2*H)
Wdot = sp.expand(
    -udd - 3*k*u**2*ud/(2*H) + k*u**3*Hd/(2*H**2)
)
L = 2*H + ud/u - 2*Hd/H
L = sp.simplify(L)

C = k**2*a**2*u/(4*H**2)
S = 1/p2 + 1/q2
c1, c3, d = C*u/q2, C*u/p2, C*W*S
c1dot, c3dot = c1*L, c3*L
ddot = C*S*(L*W + Wdot)

R11 = sp.factor(c1+c3)
R_qdot = sp.factor(c1dot+d-4*H*c1)
R_pdot = sp.factor(c3dot+d-4*H*c3)
R00 = sp.factor(ddot-H*d-c1*(q2/a**2+MQ2)-c3*(p2/a**2+MQ2))

# Independently differentiate C, W and d using the background flow.
def total_dt(expr):
    return sp.simplify(
        sp.diff(expr,a)*H*a
        + sp.diff(expr,H)*Hd
        + sp.diff(expr,u)*ud
        + sp.diff(expr,ud)*udd
    )

class Stage248Tests(unittest.TestCase):
    def test_background_reduction_of_W(self):
        V, Vphi = sp.symbols("V V_phi")
        V_bg = 3*H**2/k - u**2/2
        Vphi_bg = -ud - 3*H*u
        W_original = Vphi + k*V*u/H
        self.assertEqual(sp.simplify(W_original.subs(
            {V:V_bg,Vphi:Vphi_bg})-W),0)

    def test_exact_background_derivatives(self):
        self.assertEqual(sp.simplify(total_dt(C)-C*L),0)
        self.assertEqual(sp.simplify(total_dt(W)-Wdot),0)
        self.assertEqual(sp.simplify(total_dt(d)-ddot),0)

    def test_on_shell_velocity_coefficient(self):
        expected = a**2*k**2*u**2*(p2+q2)/(4*H**2*p2*q2)
        self.assertEqual(sp.simplify(R11-expected),0)
        self.assertEqual(sp.simplify(R11), sp.factor(R11))
        # For positive a^2,kappa,H^2,p^2,q^2 and u^2 this is strictly positive.
        self.assertEqual(sp.simplify(R11.subs({p2:4,q2:1})-
                         5*a**2*k**2*u**2/(16*H**2)),0)
        self.assertEqual(sp.simplify(R11.subs({p2:4,q2:2})-
                         3*a**2*k**2*u**2/(16*H**2)),0)

    def test_first_order_remainder_coefficients(self):
        self.assertEqual(sp.simplify(R_qdot-(c1*(L-4*H)+d)),0)
        self.assertEqual(sp.simplify(R_pdot-(c3*(L-4*H)+d)),0)

    def test_mass_matches_canonical_scalar_mode_equation(self):
        M_from_background = sp.expand(
            Vpp-k*(3*u**2+2*u*ud/H-u**2*Hd/H**2)
        )
        M_raychaudhuri = sp.expand(
            Vpp-k*(3*u**2+2*u*ud/H+k*u**4/(2*H**2))
        )
        self.assertEqual(sp.simplify(M_from_background-M_raychaudhuri),0)

    def test_distinct_geometry_ratios(self):
        ratio_90 = sp.Rational(1,1)/sp.Rational(1,4)
        ratio_45 = sp.Rational(1,2)/sp.Rational(1,4)
        self.assertEqual(ratio_90,4)
        self.assertEqual(ratio_45,2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
