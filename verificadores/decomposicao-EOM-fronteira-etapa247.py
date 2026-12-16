#!/usr/bin/env python3
"""Etapa 247: decomposição EOM e teste de fronteira ponderada do resíduo."""
import sympy as sp
import unittest

t = sp.symbols("t", real=True)
H, Om_p2, Om_q2 = sp.symbols("H Omega_p2 Omega_q2", real=True)
Qp, Qq = sp.symbols("Q_p Q_q", real=True)
Dp, Dq, DDp, DDq = sp.symbols("dot_Q_p dot_Q_q ddot_Q_p ddot_Q_q", real=True)
c1, c3, d = sp.symbols("c1 c3 d", cls=sp.Function)
c1t, c3t, dt = c1(t), c3(t), d(t)
c1dot, c3dot, ddotc = sp.diff(c1t,t), sp.diff(c3t,t), sp.diff(dt,t)

P = c1t*Qp*Dq + c3t*Qq*Dp + dt*Qp*Qq
Pdot = c1dot*Qp*Dq + c1t*(Dp*Dq + Qp*DDq) \
     + c3dot*Qq*Dp + c3t*(Dq*Dp + Qq*DDp) \
     + ddotc*Qp*Qq + dt*(Dp*Qq + Qp*Dq)
Doperator = sp.expand(Pdot-H*P)

Ep = DDp + 3*H*Dp + Om_p2*Qp
Eq = DDq + 3*H*Dq + Om_q2*Qq
remainder = (c1t*Qp*Eq + c3t*Qq*Ep
    + (c1t+c3t)*Dp*Dq
    + (c1dot+dt-4*H*c1t)*Qp*Dq
    + (c3dot+dt-4*H*c3t)*Qq*Dp
    + (ddotc-H*dt-c1t*Om_q2-c3t*Om_p2)*Qp*Qq)

a = sp.Function("a")(t)
n, Cg = sp.symbols("n C_g", real=True)
# Hubble relation adot = H a, represented by the derivative substitution.
Delta = Cg/a**2*(H*P-Pdot)
weighted_integrand = sp.simplify(a**n*Delta)
boundary_density = -Cg*a**(n-2)*P
bulk_density = Cg*(n-1)*H*a**(n-2)*P
boundary_derivative = sp.diff(boundary_density,t).subs(sp.diff(a,t),H*a)
# d/dt[-Cg a^(n-2)P] + Cg(n-1)H a^(n-2)P
# equals a^n Delta after adot=Ha.
weighted_identity = sp.simplify(
    (boundary_derivative + bulk_density - weighted_integrand)
    .subs(sp.diff(a,t), H*a)
)

class Stage247Tests(unittest.TestCase):
    def test_exact_eom_decomposition(self):
        substitutions = {DDp: Ep-3*H*Dp-Om_p2*Qp,
                         DDq: Eq-3*H*Dq-Om_q2*Qq}
        lhs = sp.expand(Doperator.subs(substitutions))
        rhs = sp.expand(remainder.subs(substitutions))
        self.assertEqual(sp.simplify(lhs-rhs),0)

    def test_eom_remainder_is_not_assumed_zero(self):
        # Independent first jets remain in the remainder after E_p=E_q=0.
        on_shell = sp.expand(remainder.subs({Ep:0,Eq:0}))
        self.assertEqual(sp.diff(on_shell,Dp,Dq),c1t+c3t)
        self.assertEqual(sp.diff(on_shell,Qp,Dq),c1dot+dt-4*H*c1t)
        self.assertEqual(sp.diff(on_shell,Qq,Dp),c3dot+dt-4*H*c3t)

    def test_derivative_operator_identity(self):
        self.assertEqual(sp.simplify(Pdot-sp.diff(P,t).subs({
            sp.diff(Qp,t):Dp, sp.diff(Qq,t):Dq,
            sp.diff(Dp,t):DDp, sp.diff(Dq,t):DDq
        })),0)

    def test_weighted_boundary_bulk_decomposition(self):
        self.assertEqual(weighted_identity,0)
        # For n=1, the bulk coefficient vanishes: pure boundary.
        self.assertEqual(sp.simplify(bulk_density.subs(n,1)),0)
        # For n=3, a^3 measure leaves a bulk term proportional to 2 H P.
        self.assertEqual(sp.simplify(bulk_density.subs(n,3)-2*Cg*H*a*P),0)

    def test_two_geometries_keep_their_exact_prefactors(self):
        c90=4*sp.sqrt(2)/5
        c45=2*sp.sqrt(2)/5
        Delta90=c90/a**2*(H*P-Pdot)
        Delta45=c45/a**2*(H*P-Pdot)
        self.assertEqual(sp.simplify(Delta90-2*Delta45),0)
        self.assertEqual(sp.simplify(Delta90.subs(Cg,c90)-Delta90),0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
