#!/usr/bin/env python3
"""Etapa 260 — certificação algébrica exata no instante t=0."""
import importlib.util, math, unittest
from pathlib import Path
import sympy as sp

p=Path(__file__).with_name("avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py")
spec=importlib.util.spec_from_file_location("nano_model",p)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
x,y,z,h=sp.symbols("x y z h",real=True)
pd0=sp.sqrt(sp.Rational(2,5)); a0=sp.Integer(1)
H0=sp.Rational(3,10); k0=sp.Integer(1)
V0=sp.Rational(7,100); Vphi0=-sp.Rational(9,10)*pd0
Vpp0=sp.Rational(8,5); Vppp0=sp.Rational(9,10)/pd0
qref=sp.Rational(1,50); qrefq=-sp.Rational(3,200)
qrefr=sp.Rational(1,100); href=sp.Rational(1,125)
A0=k0*pd0/(2*H0); W0=Vphi0+k0*V0*pd0/H0
K0=[k0*a0**2/(2*H0*kk) for kk in m.k2]
ss={m.a:a0,m.H:H0,m.kappa:k0,m.pd:pd0,m.Vphi:Vphi0,
    m.V:V0,m.Vpp:Vpp0,m.Vppp:Vppp0,
    m.Acoef[0]:A0,m.Acoef[1]:A0,m.Acoef[2]:A0,
    m.Qp:qref*x,m.Qq:qrefq*y,m.Qr:qrefr*z}
Ws=sp.Matrix(m.Wscalar.subs(ss)).applyfunc(sp.factor)
gp,gq=m.geo_pq,m.geo_qp
gs={m.a:a0,m.H:H0,m.kappa:k0,m.pd:pd0}
hs={m.Ap:A0,m.Aq:A0,m.Kp:K0[0],m.Kq:K0[1],m.Wp:W0,m.Wq:W0,
    m.m1:gp["m"].subs(gs),m.m2:gq["m"].subs(gs),
    m.g11:gp["g1"].subs(gs),m.g12:gq["g1"].subs(gs),
    m.g21:gp["g2"].subs(gs),m.g22:gq["g2"].subs(gs),
    m.b1:gp["b"].subs(gs),m.b2:gq["b"].subs(gs),
    m.pd:pd0,m.hr:href*h,m.Qp:qref*x,m.Qq:qrefq*y}
Wh=sp.Matrix(m.Whqq.subs(hs)).applyfunc(sp.factor)
Wfree=sp.diag(1,1,1,sp.Rational(1,16)); Ws4=sp.zeros(4)
for i in range(3):
    for j in range(3): Ws4[i,j]=Ws[i,j]
Wraw=(Wfree+1/sp.sqrt(2)*(Ws4+Wh)).applyfunc(sp.factor)
D=sp.diag(1,1,1,4)
W=(D*Wraw*D).applyfunc(sp.factor); I=sp.eye(4)
As=tuple(W.diff(v).applyfunc(sp.factor) for v in (x,y,z,h))
res=(W-(I+x*As[0]+y*As[1]+z*As[2]+h*As[3])).applyfunc(sp.factor)
seconds=tuple(W.diff(v1).diff(v2).applyfunc(sp.factor)
              for i,v1 in enumerate((x,y,z,h))
              for v2 in (x,y,z,h)[i:])

def norm_certificate(M):
    s=sp.factor(sum(v**2 for v in M))
    approx=math.sqrt(float(sp.N(s,30)))
    U=sp.Rational(math.ceil(approx*10**6),10**6)
    delta=sp.simplify(U**2-s)
    if delta.is_nonnegative is not True:
        raise AssertionError(f"majorante racional não certificada: {U}, {s}, {delta}")
    return s,U,delta

certs=tuple(norm_certificate(A) for A in As)
C=sp.factor(sum(c[1] for c in certs))
r=sp.factor(1/(2*C)); lower=sp.factor(1-r*C)

class Etapa260Tests(unittest.TestCase):
    def test_exact_reference_background(self):
        self.assertEqual(pd0**2,sp.Rational(2,5))
        self.assertEqual(H0,sp.Rational(3,10))
        self.assertEqual(V0,sp.Rational(7,100))
        self.assertEqual(Vphi0,-sp.Rational(9,10)*pd0); self.assertEqual(Vpp0,sp.Rational(8,5))
        self.assertEqual(Vppp0,sp.Rational(9,10)/pd0)
    def test_exact_affine_structure_in_all_four_amplitudes(self):
        self.assertEqual(res,sp.zeros(4))
        for d in seconds: self.assertEqual(d,sp.zeros(4))
    def test_free_limit_identity(self):
        self.assertEqual(W.subs({x:0,y:0,z:0,h:0}),I)
    def test_rational_frobenius_majorants(self):
        for s,U,delta in certs:
            self.assertGreater(float(s),0)
            self.assertGreater(float(U),0)
            self.assertTrue(delta.is_nonnegative)
    def test_exact_cube_lower_bound(self):
        self.assertGreater(float(r),0)
        self.assertEqual(lower,sp.Rational(1,2))
    def test_interior_spectral_probes(self):
        import numpy as np
        for dx,dy,dz,dh in ((1,1,1,1),(1,-1,0,-1),(-1,1,-1,0),(0,0,0,0)):
            mat=np.array(W.subs({x:r*dx,y:r*dy,z:r*dz,h:r*dh}).evalf(30).tolist(),dtype=float)
            self.assertTrue(np.all(np.linalg.eigvalsh(mat)>0))

if __name__=="__main__":
    print("Etapa 260 — coeficientes exatos em t=0")
    for name,c in zip(("Qp","Qq","Qr","hg"),certs):
        print(name,"norma^2 =",c[0],"majorante racional =",c[1])
    print("C =",C,"raio =",r,"cota inferior =",lower)
    unittest.main(verbosity=2)
