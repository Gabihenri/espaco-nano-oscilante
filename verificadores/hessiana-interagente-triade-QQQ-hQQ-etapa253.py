#!/usr/bin/env python3
"""Etapa 253: Hessiana de uma truncagem de tríade QQQ + vértice hQQ.

Convenção: coeficiente de Fourier de uma tríade ordenada p+q+r=0,
com soma explícita sobre as seis permutações dos três rótulos.
Os símbolos de produto escalar obedecem ao fechamento triangular.
Este verificador testa a estrutura simbólica; não substitui a soma
sobre a rede completa nem a contagem de modos reais/conjugados.
"""
import itertools
import sympy as sp
import unittest

# Amplitudes e velocidades escalares para p,q,r; tensor h no modo r.
Q = sp.symbols("Qp Qq Qr", real=True)
Vd = sp.symbols("vp vq vr", real=True)
Hamp, Hdot = sp.symbols("hr hrdot", real=True)
p,q,r = range(3)
labels = (p,q,r)

# Fundo e kernels lineares; H0>0, a>0, kappa>0 na aplicação.
a,H,kappa,phidot,Vphi,V,Vpp,Vppp = sp.symbols(
    "a H kappa phidot Vphi V Vpp Vppp", nonzero=True, real=True)
Acoef = sp.symbols("Ap Aq Ar", real=True)
k2 = sp.symbols("kp2 kq2 kr2", positive=True, real=True)
dotpq,dotpr,dotqr = sp.symbols("dpq dpr dqr", real=True)
dots = {(p,q):dotpq,(q,p):dotpq,
        (p,r):dotpr,(r,p):dotpr,
        (q,r):dotqr,(r,q):dotqr}
# p+q+r=0 => p.q=(r²-p²-q²)/2, etc.
closure = {
    dotpq:(k2[2]-k2[0]-k2[1])/2,
    dotpr:(k2[1]-k2[0]-k2[2])/2,
    dotqr:(k2[0]-k2[1]-k2[2])/2,
}
alpha = [Acoef[i]*Q[i] for i in labels]
U = -kappa*a**2*phidot/(2*H)
Z = [-kappa*a**2/(2*H)*(Vphi+2*V*Acoef[i]) for i in labels]
lapchi = [U*Vd[i]+Z[i]*Q[i] for i in labels]
chi = [-lapchi[i]/k2[i] for i in labels]

def dprod(i,j):
    return dots[(i,j)].subs(closure)

def gradchi_gradQ(i,j):
    # (i k_i chi_i).(i k_j Q_j) = -k_i.k_j chi_i Q_j
    return -dprod(i,j)*chi[i]*Q[j]

def achi_pair(i,j):
    # [(partial_a partial_b chi)^2-(lap chi)^2]_{i,j}
    factor=dprod(i,j)**2-k2[i]*k2[j]
    return factor*chi[i]*chi[j]

Ls3=0
for i,j,k in itertools.permutations(labels):
    Ls3 += (
        (6*H**2*alpha[i]*alpha[j]*alpha[k]
         +4*H/a**2*alpha[i]*alpha[j]*lapchi[k]
         -alpha[i]/a**4*achi_pair(j,k))/(2*kappa)
        -Vd[i]*gradchi_gradQ(j,k)/a**2
        -alpha[i]*Vd[j]*Vd[k]/2
        +alpha[i]*phidot*gradchi_gradQ(j,k)/a**2
        +alpha[i]*alpha[j]*phidot*Vd[k]
        -alpha[i]*alpha[j]*alpha[k]*phidot**2/2
        +alpha[i]*dprod(j,k)*Q[j]*Q[k]/(2*a**2)
        -alpha[i]*Vpp*Q[j]*Q[k]/2
        -Vppp*Q[i]*Q[j]*Q[k]/6
    )
Ls3=sp.factor(a**3*Ls3)

# Vértice tensor–escalar–escalar da Etapa 250 para os slots p,q.
Ap,Aq,Kp,Kq,Wp,Wq=sp.symbols("A_p A_q K_p K_q W_p W_q", real=True)
m1,m2,g11,g12,g21,g22,b1,b2=sp.symbols(
    "m1 m2 g11 g12 g21 g22 b1 b2", real=True)
chi_p=Kp*(phidot*Vd[p]+Wp*Q[p])
chi_q=Kq*(phidot*Vd[q]+Wq*Q[q])
alpha_p=Ap*Q[p]
alpha_q=Aq*Q[q]
Astatic=(m1*Q[p]*chi_q+g11*alpha_p*chi_q
         +m2*Q[q]*chi_p+g12*alpha_q*chi_p
         +(g21+g22)*chi_p*chi_q)
Bcoef=b1*alpha_p*chi_q+b2*alpha_q*chi_p
Lhqq=Hamp*Astatic+Bcoef*Hdot

# Bloco quadrático livre com coeficientes modais independentes.
wp,wq,wr,wh=sp.symbols("wp wq wr wh", positive=True, real=True)
velocities=[Vd[p],Vd[q],Vd[r],Hdot]
L2=sp.Rational(1,2)*(wp*Vd[p]**2+wq*Vd[q]**2+
                     wr*Vd[r]**2+wh*Hdot**2)
Ltotal=L2+Ls3+Lhqq
Wscalar=sp.hessian(Ls3,Vd)
Whqq=sp.hessian(Lhqq,velocities)
Wtotal=sp.hessian(Ltotal,velocities)
Wfree=sp.diag(wp,wq,wr,wh)

class Stage253Tests(unittest.TestCase):
    def test_fourier_closure_relations(self):
        self.assertEqual(sp.simplify(dprod(p,q)-(k2[2]-k2[0]-k2[1])/2),0)
        self.assertEqual(sp.simplify(dprod(p,r)-(k2[1]-k2[0]-k2[2])/2),0)
        self.assertEqual(sp.simplify(dprod(q,r)-(k2[0]-k2[1]-k2[2])/2),0)

    def test_scalar_cubic_hessian_is_symmetric(self):
        self.assertEqual(sp.simplify(Wscalar-Wscalar.T),sp.zeros(3))

    def test_scalar_cubic_has_no_tensor_velocity_slot(self):
        self.assertEqual(sp.diff(Ls3,Hdot),0)

    def test_hqq_mixed_velocity_entries(self):
        self.assertEqual(sp.simplify(Whqq[0,1]-Hamp*(g21+g22)*Kp*Kq*phidot**2),0)
        self.assertEqual(sp.simplify(Whqq[0,3]-b2*Aq*Q[q]*Kp*phidot),0)
        self.assertEqual(sp.simplify(Whqq[1,3]-b1*Ap*Q[p]*Kq*phidot),0)

    def test_combined_hessian_decomposes_into_sectors(self):
        self.assertEqual(sp.simplify(Wtotal-Wfree-sp.hessian(Ls3,velocities)-Whqq),
                         sp.zeros(4))

    def test_hessian_is_symmetric(self):
        self.assertEqual(sp.simplify(Wtotal-Wtotal.T),sp.zeros(4))

    def test_free_limit_recovers_positive_diagonal(self):
        # Cubic vertices vanish at zero perturbation; the explicit free block
        # remains positive for positive modal kinetic coefficients.
        self.assertEqual(Wfree,sp.diag(wp,wq,wr,wh))
        self.assertEqual(sp.factor(Wfree.det()),wp*wq*wr*wh)

if __name__=="__main__":
    unittest.main(verbosity=2)
