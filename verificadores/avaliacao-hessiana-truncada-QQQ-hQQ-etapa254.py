#!/usr/bin/env python3
"""Etapa 254: avaliação numérica da Hessiana truncada na tríade planar 90°.

Base real ortonormal f_k=sqrt(2) cos(k.x), média espacial <f_k^2>=1.
Para uma tríade não degenerada, <f_p f_q f_r>=1/sqrt(2).
O bloco QQQ soma as seis permutações; hQQ soma os dois slots ordenados.
O resultado é diagnóstico da truncagem QQQ+hQQ, não estabilidade completa.
"""
import itertools
import unittest
import sympy as sp
import numpy as np

SQ2=sp.sqrt(2)
Cbg=sp.sqrt(sp.Rational(2,5))
BG={"a":sp.Integer(1),"H":sp.Rational(3,10),"kappa":sp.Integer(1),
    "pd":Cbg,"V":sp.Rational(7,100),"Vphi":-sp.Rational(9,25)/Cbg,
    "Vpp":sp.Rational(8,5),"Vppp":sp.Rational(9,10)/Cbg}
p,q,r=range(3)
labels=(p,q,r)
k2=[sp.Integer(4),sp.Integer(1),sp.Integer(5)]
Qp,Qq,Qr=sp.symbols("Qp Qq Qr", real=True)
vp,vq,vr=sp.symbols("vp vq vr", real=True)
Q=[Qp,Qq,Qr]
Vd=[vp,vq,vr]
a,H,kappa,pd,Vphi,V,Vpp,Vppp=sp.symbols(
    "a H kappa pd Vphi V Vpp Vppp", nonzero=True, real=True)
Acoef=sp.symbols("Ap Aq Ar", real=True)
dpq,dpr,dqr=sp.symbols("dpq dpr dqr", real=True)
dots={(p,q):dpq,(q,p):dpq,(p,r):dpr,(r,p):dpr,(q,r):dqr,(r,q):dqr}
closure={dpq:(k2[2]-k2[0]-k2[1])/2,
         dpr:(k2[1]-k2[0]-k2[2])/2,
         dqr:(k2[0]-k2[1]-k2[2])/2}
def dprod(i,j):
    return dots[(i,j)].subs(closure)
alpha=[Acoef[i]*Q[i] for i in labels]
U=-kappa*a**2*pd/(2*H)
Z=[-kappa*a**2/(2*H)*(Vphi+2*V*Acoef[i]) for i in labels]
lapchi=[U*Vd[i]+Z[i]*Q[i] for i in labels]
chi=[-lapchi[i]/k2[i] for i in labels]
def gradchi_gradQ(i,j):
    return -dprod(i,j)*chi[i]*Q[j]
def achi_pair(i,j):
    return (dprod(i,j)**2-k2[i]*k2[j])*chi[i]*chi[j]

Lscalar=0
for i,j,k in itertools.permutations(labels):
    Lscalar += (
        (6*H**2*alpha[i]*alpha[j]*alpha[k]
         +4*H/a**2*alpha[i]*alpha[j]*lapchi[k]
         -alpha[i]/a**4*achi_pair(j,k))/(2*kappa)
        -Vd[i]*gradchi_gradQ(j,k)/a**2
        -alpha[i]*Vd[j]*Vd[k]/2
        +alpha[i]*pd*gradchi_gradQ(j,k)/a**2
        +alpha[i]*alpha[j]*pd*Vd[k]
        -alpha[i]*alpha[j]*alpha[k]*pd**2/2
        +alpha[i]*dprod(j,k)*Q[j]*Q[k]/(2*a**2)
        -alpha[i]*Vpp*Q[j]*Q[k]/2
        -Vppp*Q[i]*Q[j]*Q[k]/6)
Lscalar=sp.factor(a**3*Lscalar)
Wscalar=sp.hessian(Lscalar,Vd)

def outer(x,y):
    return sp.Matrix(3,3,lambda i,j:x[i]*y[j])
def geometry(P,Qvec):
    g=[P[i]+Qvec[i] for i in range(3)]
    u=sp.Matrix([-g[1],g[0],0])/sp.sqrt(sum(z*z for z in g))
    v=sp.Matrix([0,0,1])
    e=(outer(u,u)-outer(v,v))/SQ2
    rr=sp.Matrix([-z for z in P])
    ss=sp.Matrix([-z for z in Qvec])
    R=sp.zeros(3,3)
    for i in range(3):
        for j in range(3):
            first=sum(e[i,k]*(-ss[k]*ss[j])/2 for k in range(3))
            second=0
            for m in range(3):
                Gamma=sp.I*(g[i]*e[m,j]+g[j]*e[m,i]-g[m]*e[i,j])/4
                second += Gamma*(sp.I*ss[m])
            R[i,j]=sp.simplify((first+second)/a**2)
    S0=outer(rr,rr)/a**2
    trR=sp.trace(R)
    trS=sp.trace(S0)
    g1=sp.simplify(a**3/(2*kappa)*4*H*trR)
    g2=sp.simplify(a**3/(2*kappa)*(2*sp.trace(S0*R)-2*trS*trR))
    m=sp.simplify(-a*pd/2*sum(e[i,j]*rr[i]*ss[j]
                                for i in range(3) for j in range(3)))
    C=sp.simplify(sum(e[i,j]*ss[i]*ss[j]
                      for i in range(3) for j in range(3)))
    b=sp.simplify(-a*C/(4*kappa))
    return {"m":m,"g1":g1,"g2":g2,"b":b,"C":C}

geo_pq=geometry([2,0,0],[0,1,0])
geo_qp=geometry([0,1,0],[2,0,0])
Ap,Aq,Kp,Kq,Wp,Wq=sp.symbols("Ap Aq Kp Kq Wp Wq", real=True)
m1,m2,g11,g12,g21,g22,b1,b2=sp.symbols(
    "m1 m2 g11 g12 g21 g22 b1 b2", real=True)
hr,hdot=sp.symbols("hr hrdot", real=True)
chi_p=Kp*(pd*vp+Wp*Qp)
chi_q=Kq*(pd*vq+Wq*Qq)
alpha_p=Ap*Qp
alpha_q=Aq*Qq
Astatic=(m1*Qp*chi_q+g11*alpha_p*chi_q
         +m2*Qq*chi_p+g12*alpha_q*chi_p
         +(g21+g22)*chi_p*chi_q)
Bcoef=b1*alpha_p*chi_q+b2*alpha_q*chi_p
Lhqq=hr*Astatic+Bcoef*hdot
velocities=[vp,vq,vr,hdot]
Whqq=sp.hessian(Lhqq,velocities)

TRIAD_OVERLAP=1/SQ2
Q_AMPS={Qp:sp.Rational(1,50),Qq:-sp.Rational(3,200),Qr:sp.Rational(1,100)}
H_AMP=sp.Rational(1,125)
A_bg=BG["kappa"]*BG["pd"]/(2*BG["H"])
W_bg=BG["Vphi"]+BG["kappa"]*BG["V"]*BG["pd"]/BG["H"]
K_bg=[BG["kappa"]*BG["a"]**2/(2*BG["H"]*kk) for kk in k2]

Wscalar_num=sp.Matrix(Wscalar.subs({
    a:BG["a"],H:BG["H"],kappa:BG["kappa"],pd:BG["pd"],
    Vphi:BG["Vphi"],V:BG["V"],Vpp:BG["Vpp"],Vppp:BG["Vppp"],
    Acoef[0]:A_bg,Acoef[1]:A_bg,Acoef[2]:A_bg,**Q_AMPS}))
Wscalar_num=Wscalar_num.applyfunc(sp.simplify)
hsubs={Ap:A_bg,Aq:A_bg,Kp:K_bg[0],Kq:K_bg[1],Wp:W_bg,Wq:W_bg,
       m1:geo_pq["m"].subs({a:BG["a"],pd:BG["pd"]}),
       m2:geo_qp["m"].subs({a:BG["a"],pd:BG["pd"]}),
       g11:geo_pq["g1"].subs({a:BG["a"],H:BG["H"],kappa:BG["kappa"]}),
       g12:geo_qp["g1"].subs({a:BG["a"],H:BG["H"],kappa:BG["kappa"]}),
       g21:geo_pq["g2"].subs({a:BG["a"],kappa:BG["kappa"]}),
       g22:geo_qp["g2"].subs({a:BG["a"],kappa:BG["kappa"]}),
       b1:geo_pq["b"].subs({a:BG["a"],kappa:BG["kappa"]}),
       b2:geo_qp["b"].subs({a:BG["a"],kappa:BG["kappa"]}),
       pd:BG["pd"],hr:H_AMP,Qp:Q_AMPS[Qp],Qq:Q_AMPS[Qq]}
Whqq_num=Whqq.subs(hsubs).applyfunc(sp.simplify)
Wfree=sp.diag(BG["a"]**3,BG["a"]**3,BG["a"]**3,
              BG["a"]**3/(16*BG["kappa"]))
Wscalar4=sp.zeros(4)
for i in range(3):
    for j in range(3):
        Wscalar4[i,j]=Wscalar_num[i,j]
Wtrunc=(Wfree+TRIAD_OVERLAP*(Wscalar4+Whqq_num)).applyfunc(sp.simplify)

def numeric_matrix(M):
    return np.array([[float(sp.N(M[i,j],16)) for j in range(M.cols)]
                     for i in range(M.rows)],dtype=float)
W0=numeric_matrix(Wtrunc)
eigenvalues=np.linalg.eigvalsh(W0)
determinant=float(np.linalg.det(W0))
def scaled_matrix(lam):
    return Wfree+TRIAD_OVERLAP*lam*(Wscalar4+Whqq_num)

class Etapa254Tests(unittest.TestCase):
    def test_fourier_triangle_and_overlap(self):
        self.assertEqual(dprod(p,q),sp.Integer(0))
        self.assertEqual(dprod(p,r),sp.Integer(-4))
        self.assertEqual(dprod(q,r),sp.Integer(-1))
        self.assertEqual(TRIAD_OVERLAP,1/SQ2)
    def test_known_TT_geometry_90_degrees(self):
        self.assertEqual(sp.simplify(geo_pq["C"]-4/(5*SQ2)),0)
        self.assertEqual(sp.simplify(geo_pq["m"]-2*a*pd/(5*SQ2)),0)
        self.assertEqual(sp.simplify(geo_pq["b"]+a/(5*SQ2*kappa)),0)
        self.assertEqual(sp.simplify(geo_pq["g1"]+2*SQ2*H*a/(5*kappa)),0)
    def test_hessian_symmetric(self):
        self.assertEqual(Wscalar_num-Wscalar_num.T,sp.zeros(3))
        self.assertEqual(Whqq_num-Whqq_num.T,sp.zeros(4))
        self.assertEqual(Wtrunc-Wtrunc.T,sp.zeros(4))
    def test_free_limit(self):
        self.assertEqual(Wfree,sp.diag(1,1,1,sp.Rational(1,16)))
        self.assertGreater(float(Wfree.det()),0)
    def test_selected_small_amplitude_point_positive(self):
        self.assertGreater(determinant,0)
        self.assertTrue(np.all(eigenvalues>0))
        self.assertAlmostEqual(float(np.max(np.abs(W0-W0.T))),0.0,places=13)
    def test_small_ray_sweep_remains_positive(self):
        for lam in (0,sp.Rational(1,2),1,2,5,10):
            vals=np.linalg.eigvalsh(numeric_matrix(scaled_matrix(lam)))
            self.assertTrue(np.all(vals>0),msg=f"lambda={lam}: {vals}")

if __name__=="__main__":
    print("Etapa 254 — Hessiana truncada QQQ+hQQ, tríade 90 graus")
    print("W_trunc =")
    print(np.array2string(W0,precision=10,suppress_small=True))
    print("autovalores =",np.array2string(eigenvalues,precision=10))
    print("det(W_trunc) = %.12e" % determinant)
    print("menor autovalor na varredura lambda=0,0.5,1,2,5,10:")
    for lam in (0,0.5,1,2,5,10):
        vals=np.linalg.eigvalsh(numeric_matrix(scaled_matrix(lam)))
        print("  lambda=%4.1f: %.12e" % (lam,vals[0]))
    unittest.main(verbosity=2)
