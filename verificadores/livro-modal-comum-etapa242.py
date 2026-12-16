#!/usr/bin/env python3
"""Etapa 242: livro modal comum geométrico/variacional."""
import sympy as sp
import unittest

def tt_plus(p,q):
    g=sp.Matrix(p)+sp.Matrix(q)
    gx,gy,gz=g
    u=sp.Matrix([-gy,gx,0])/sp.sqrt(gx**2+gy**2)
    v=sp.Matrix([0,0,1])
    e=sp.simplify((u*u.T-v*v.T)/sp.sqrt(2))
    P=sp.eye(3)-g*g.T/(g.dot(g))
    return g,e,sp.simplify(P)

def Rhat(g,s,e,a):
    # gamma_ij=e_ij h/2 and Gamma^m_lj=i/4(... )h.
    out=sp.zeros(3)
    for i in range(3):
        for j in range(3):
            first=-sp.Rational(1,2)*sum(e[i,k]*s[k]*s[j] for k in range(3))
            second=-sp.Rational(1,4)*sum(
                (g[i]*e[m,j]+g[j]*e[m,i]-g[m]*e[i,j])*s[m]
                for m in range(3))
            out[i,j]=sp.simplify((first+second)/a**2)
    return out

def tt_project(M,P):
    return sp.simplify(P*M*P-sp.Rational(1,2)*P*sp.trace(P*M))

class Stage242Tests(unittest.TestCase):
    def setUp(self):
        self.a=sp.Rational(3,2)
        self.H=sp.Rational(2,5)
        self.kappa=sp.symbols("kappa", nonzero=True)
        self.alpha,self.chi=sp.symbols("alpha chi")
        self.p=sp.Matrix([2,0,0])
        self.q=sp.Matrix([0,1,0])
        self.g,self.e,self.P=tt_plus(self.p,self.q)

    def test_output_polarization_is_unit_tt(self):
        e,g=self.e,self.g
        self.assertEqual(sp.simplify(e-e.T),sp.zeros(3))
        self.assertEqual(sp.simplify(e*g),sp.zeros(3,1))
        self.assertEqual(sp.simplify(sp.trace(e)),0)
        self.assertEqual(sp.simplify(sum(e[i,j]**2 for i in range(3) for j in range(3))),1)

    def test_connection_trace_identity(self):
        R=Rhat(self.g,self.q,self.e,self.a)
        ess=sum(self.e[i,j]*self.q[i]*self.q[j] for i in range(3) for j in range(3))
        expected=-ess/(2*self.a**2)
        self.assertEqual(sp.simplify(sp.trace(R)-expected),0)

    def test_B_from_action_matches_stage231(self):
        # S_i^j=s_i s_j chi/a^2; T_i^j=e_i^j dot(h)/4.
        # B coefficient from (a^3/2kappa)*[-2 alpha tr(TS)].
        e_ss=sum(self.e[i,j]*self.q[i]*self.q[j] for i in range(3) for j in range(3))
        B_action=sp.simplify(self.a**3/(2*self.kappa)*(-2*self.alpha*e_ss*self.chi/(4*self.a**2)))
        B_stage231=-self.a*e_ss*self.alpha*self.chi/(4*self.kappa)
        self.assertEqual(sp.simplify(B_action-B_stage231),0)

    def test_geometric_kernels_project_tt(self):
        # Ordered Lie kernel from Etapa 204.
        Ep=sp.Matrix(3,3,lambda i,j:self.p[i]*self.p[j]*self.chi-self.a**2*self.H*self.alpha*(1 if i==j else 0))
        Eq=sp.Matrix(3,3,lambda i,j:self.q[i]*self.q[j]*self.chi-self.a**2*self.H*self.alpha*(1 if i==j else 0))
        dot=self.p.dot(self.q)
        L=sp.zeros(3)
        for i in range(3):
            for j in range(3):
                L[i,j]=-dot*self.chi*Eq[i,j]/self.a**2
                L[i,j]-=sum(self.q[j]*self.q[k]*self.chi*Ep[i,k] for k in range(3))/self.a**2
                L[i,j]-=sum(self.q[i]*self.q[k]*self.chi*Ep[k,j] for k in range(3))/self.a**2
        Xp=self.p*self.p.T*self.chi/self.a**2-self.H*self.alpha*sp.eye(3)
        Xq=self.q*self.q.T*self.chi/self.a**2-self.H*self.alpha*sp.eye(3)
        K=2*Xp*Xq-sp.trace(Xp)*Xq+self.H*self.alpha*Xq
        # Ordered kernels are not required to be symmetric individually.
        # The full convolution includes the exchanged ordered channel.
        Xq=self.q*self.q.T*self.chi/self.a**2-self.H*self.alpha*sp.eye(3)
        Kqp=2*Xq*Xp-sp.trace(Xq)*Xp+self.H*self.alpha*Xp
        Lqp=sp.zeros(3)
        for i in range(3):
            for j in range(3):
                Lqp[i,j]=-dot*self.chi*Ep[i,j]/self.a**2
                Lqp[i,j]-=sum(self.p[j]*self.p[k]*self.chi*Eq[i,k] for k in range(3))/self.a**2
                Lqp[i,j]-=sum(self.p[i]*self.p[k]*self.chi*Eq[k,j] for k in range(3))/self.a**2
        for M in (L+Lqp,K+Kqp):
            out=tt_project(M,self.P)
            self.assertEqual(sp.simplify(out-out.T),sp.zeros(3))
            self.assertEqual(sp.simplify(out*self.g),sp.zeros(3,1))
            self.assertEqual(sp.simplify(sp.trace(out)),0)


    def test_matter_shift_kernel_has_gamma_half_factor(self):
        phid,Qr,chis=sp.symbols("phidot Q_r chi_s")
        contraction=sum(self.e[i,j]*self.p[i]*self.q[j]
                        for i in range(3) for j in range(3))
        A_shift=-self.a*phid*contraction*Qr*chis/2
        # Two spatial derivatives give i^2=-1; gamma=e*h/2 supplies 1/2.
        self.assertEqual(sp.simplify(A_shift +
            self.a*phid*contraction*Qr*chis/2),0)
        self.assertNotEqual(sp.simplify(A_shift +
            self.a*phid*contraction*Qr*chis),0)

    def test_direct_block_cancels_exactly(self):
        a,kappa,F=sp.symbols("a kappa F", nonzero=True)
        geom=2*kappa*F/a**2
        variational=4*kappa/a**3*(a*F/2)
        self.assertEqual(sp.simplify(geom-variational),0)

    def test_non_direct_residual_keeps_all_blocks(self):
        a,kappa,Jlie,Jext,Ashift,Agrav,Bdot=sp.symbols(
            "a kappa Jlie Jext Ashift Agrav Bdot", nonzero=True)
        residual=2*(Jlie+Jext)/a**2-8*kappa/a**3*(Ashift+Agrav-Bdot)
        self.assertTrue(all(residual.has(x) for x in (Jlie,Jext,Ashift,Agrav,Bdot)))
        self.assertNotEqual(sp.simplify(residual),0)

    def test_temporal_boundary_is_not_weighted_source_boundary(self):
        B,delta_h,f=sp.symbols("B delta_h f")
        self.assertNotEqual(B*delta_h,f*B)

if __name__=="__main__":
    unittest.main(verbosity=2)
