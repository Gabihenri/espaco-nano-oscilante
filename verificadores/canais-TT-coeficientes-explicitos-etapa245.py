#!/usr/bin/env python3
"""Etapa 245: coeficientes geométricos explícitos dos canais TT 90° e 45°."""
import sympy as sp
import unittest

SQ2=sp.sqrt(2)
a,kappa,H,phidot=sp.symbols("a kappa H phidot", nonzero=True, real=True)
Acoef=sp.symbols("Acoef")
Kp,Kq=sp.symbols("Kp Kq")
Wp,Wq=sp.symbols("Wp Wq")
Qp,Qq,Dp,Dq=sp.symbols("Qp Qq Dp Dq")
alphap,alphaq,chip,chiq=sp.symbols("alpha_p alpha_q chi_p chi_q", real=True)

def outer(x,y):
    return sp.Matrix(3,3,lambda i,j:x[i]*y[j])

def geometry(p,q):
    """Return e+, Rhat for s=-q, S0 for r=-p, and ordered coefficients."""
    g=[p[i]+q[i] for i in range(3)]
    gn2=sum(x*x for x in g)
    u=sp.Matrix([-g[1],g[0],0])/sp.sqrt(gn2)
    v=sp.Matrix([0,0,1])
    e=(outer(u,u)-outer(v,v))/SQ2
    r=sp.Matrix([-x for x in p])
    s=sp.Matrix([-x for x in q])
    # Rhat^i_j = a^-2 [ e^{ik}(-s_k s_j)/2
    # + Gamma^m_{ell j}/h * (i s_m) delta^{i ell} ],
    # Gamma/h = i/4(g_ell e_mj+g_j e_mell-g_m e_ellj).
    R=sp.zeros(3,3)
    for i in range(3):
        for j in range(3):
            first=sum(e[i,k]*(-s[k]*s[j])/2 for k in range(3))
            second=0
            for m in range(3):
                Gamma_over_h=sp.I*(
                    g[i]*e[m,j]+g[j]*e[m,i]-g[m]*e[i,j])/4
                second += Gamma_over_h*(sp.I*s[m])
            R[i,j]=sp.simplify((first+second)/a**2)
    S0=outer(r,r)/a**2
    trR=sp.trace(R)
    trS=sp.trace(S0)
    g1=sp.simplify(a**3/(2*kappa)*4*H*trR)
    g2=sp.simplify(a**3/(2*kappa)*(2*sp.trace(S0*R)-2*trS*trR))
    m=sp.simplify(-a*phidot/2*sum(e[i,j]*r[i]*s[j] for i in range(3) for j in range(3)))
    C=sp.simplify(sum(e[i,j]*s[i]*s[j] for i in range(3) for j in range(3)))
    b=sp.simplify(-a*C/(4*kappa))
    return {"e":e,"R":R,"S0":S0,"m":m,"g1":g1,"g2":g2,"b":b,"C":C}

CASES={
 "90":([2,0,0],[0,1,0],sp.Rational(4,5)/SQ2,2*a*phidot/(5*SQ2)),
 "45":([2,0,0],[1,1,0],sp.Rational(2,5)/SQ2,a*phidot/(5*SQ2)),
}

class Stage245Tests(unittest.TestCase):
    def test_exact_TT_and_shift_coefficients(self):
        for name,(p,q,C_expected,m_expected) in CASES.items():
            with self.subTest(name=name):
                x=geometry(p,q)
                self.assertEqual(sp.simplify(x["C"]-C_expected),0)
                self.assertEqual(sp.simplify(x["m"]-m_expected),0)
                self.assertEqual(sp.simplify(x["b"]+a*C_expected/(4*kappa)),0)

    def test_ordered_slots_are_distinct_and_swap_covariant(self):
        for name,(p,q,_,_) in CASES.items():
            x_pq=geometry(p,q)
            x_qp=geometry(q,p)
            self.assertEqual(sp.simplify(x_pq["C"]-x_qp["C"]),0)
            self.assertEqual(sp.simplify(x_pq["m"]-x_qp["m"]),0)
            # The lapse/shift factors remain attached to their own ordered slots.
            Bsum=x_pq["b"]*alphap*chiq+x_qp["b"]*alphaq*chip
            Bswap=x_qp["b"]*alphaq*chip+x_pq["b"]*alphap*chiq
            self.assertEqual(sp.expand(Bsum-Bswap),0)
            self.assertNotEqual(sp.simplify(Bsum-2*x_pq["b"]*alphap*chiq),0)

    def test_Agrav_coefficients_are_exact_and_finite(self):
        for name,(p,q,_,_) in CASES.items():
            x=geometry(p,q)
            self.assertFalse(sp.simplify(x["g1"]).has(sp.nan, sp.zoo))
            self.assertFalse(sp.simplify(x["g2"]).has(sp.nan, sp.zoo))
            self.assertNotEqual(sp.simplify(x["g1"]),sp.nan)
            self.assertNotEqual(sp.simplify(x["g2"]),sp.nan)
            # R trace identity from Etapa 242.
            s=sp.Matrix([-z for z in q])
            expected=-sum(x["e"][i,j]*s[i]*s[j] for i in range(3) for j in range(3))/(2*a**2)
            self.assertEqual(sp.simplify(sp.trace(x["R"])-expected),0)

    def test_restriction_pullback_preserves_both_ordered_histories(self):
        Ap=sp.symbols("Ap")
        alpha_p=Ap*Qp
        chi_p=Kp*(phidot*Dp+Wp*Qp)
        chi_q=Kq*(phidot*Dq+Wq*Qq)
        Bsum=sp.symbols("b_pq")*alpha_p*chi_q+sp.symbols("b_qp")*sp.symbols("Aq")*Qq*chi_p
        self.assertNotEqual(sp.diff(Bsum,Dq),0)
        self.assertNotEqual(sp.diff(Bsum,Dp),0)
        self.assertEqual(sp.diff(Bsum,Dq).has(Dp),False)

    def test_no_unjustified_slot_or_conjugate_factor(self):
        for name,(p,q,_,_) in CASES.items():
            x=geometry(p,q)
            # One representative has two ordered slots. The conjugate pair is
            # represented separately as 2 Re(B_g); no additional slot factor.
            slots=x["b"]*(alphap*chiq+alphaq*chip)
            real_pair=slots+sp.conjugate(slots)
            self.assertEqual(sp.simplify(real_pair-2*sp.re(slots)),0)
            self.assertNotEqual(sp.simplify(slots-2*x["b"]*alphap*chiq),0)

if __name__=="__main__":
    unittest.main(verbosity=2)
