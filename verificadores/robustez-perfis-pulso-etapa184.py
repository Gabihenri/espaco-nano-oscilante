#!/usr/bin/env python3
"""Etapa 184: robustez de Bogoliubov sob deformações do pulso temporal."""
import math, unittest
import numpy as np
from scipy.integrate import quad, solve_ivp
S=1/math.sqrt(2)
PROFILES=("gaussian","sech","lorentz")
EXTENTS={"gaussian":8.0,"sech":15.0,"lorentz":100.0}
NORMS={"gaussian":math.sqrt(2*math.pi)*S**3,"sech":math.pi**3*S**3/4,"lorentz":math.pi*S**3/8}
def shape(x,p):
    if p=="gaussian": return x*math.exp(-x*x/(2*S*S))
    if p=="sech":
        e=math.exp(-abs(x/S)); return x*2*e/(1+e*e)
    if p=="lorentz": return x/(1+(x/S)**2)**3
    raise ValueError("perfil desconhecido")
def potential(x,b,p):
    if p not in PROFILES or b<0: raise ValueError("parâmetros inválidos")
    return b*shape(x,p)/NORMS[p]
def beta_born(q,b,p):
    if q<0 or b<0 or p not in PROFILES: raise ValueError("parâmetros inválidos")
    if q==0: return complex(b)
    val,_=quad(lambda x:potential(x,b,p)*math.sin(2*q*x),0,math.inf,epsabs=2e-12,epsrel=2e-10,limit=500)
    return complex(val/q)
def solve(q,b,p,extent=None):
    if q<=0 or b<0 or p not in PROFILES: raise ValueError("parâmetros inválidos")
    extent=EXTENTS[p] if extent is None else extent
    def rhs(x,y):
        v,vp=y; return [vp,-(q*q+potential(x,b,p))*v]
    xi,xf=-extent,extent
    v0=np.exp(-1j*q*xi)/math.sqrt(2*q)
    sol=solve_ivp(rhs,(xi,xf),[v0,-1j*q*v0],method="DOP853",rtol=2e-11,atol=2e-13)
    if not sol.success: raise RuntimeError(sol.message)
    v,vp=sol.y[:,-1]
    a=math.sqrt(2*q)/2*(v+1j*vp/q)*np.exp(1j*q*xf)
    be=math.sqrt(2*q)/2*(v-1j*vp/q)*np.exp(-1j*q*xf)
    return a,be
def metrics(q,b,p):
    a,be=solve(q,b,p); born=beta_born(q,b,p)
    return (abs(be-born)/max(abs(be),1e-300),
            abs(abs(be)-abs(born))/max(abs(be),1e-300),
            abs(np.angle(be/born)),abs(abs(a)**2-abs(be)**2-1))
class Tests(unittest.TestCase):
    def test_ir_normalization(self):
        for p in PROFILES: self.assertAlmostEqual(beta_born(0,.037,p).real,.037,places=10)
    def test_wronskian(self):
        for p in PROFILES:
            for q in (.25,.5,1,2): self.assertLess(metrics(q,.05,p)[3],3e-8)
    def test_weak_coupling(self):
        for p in PROFILES:
            ratio=metrics(1,.01,p)[0]/metrics(1,.005,p)[0]
            self.assertGreater(ratio,1.7); self.assertLess(ratio,2.3)
    def test_lorentz_tail(self):
        _,b80=solve(.25,.05,"lorentz",80)
        _,b120=solve(.25,.05,"lorentz",120)
        self.assertLess(abs(b80-b120),2e-6)
    def test_bad_inputs(self):
        with self.assertRaises(ValueError): beta_born(-.1,.05,"sech")
        with self.assertRaises(ValueError): solve(1,.05,"unknown")
if __name__=="__main__":
    print("perfil b erro_complexo_pct erro_modulo_pct fase_rad wronskiano")
    for p in PROFILES:
        for b in (.01,.05,.10):
            vals=[metrics(q,b,p) for q in (.25,.5,1,1.5,2)]
            print(p,b,*(f"{100*max(v[i] for v in vals):.6f}" for i in (0,1)),
                  f"{max(v[2] for v in vals):.8f}",f"{max(v[3] for v in vals):.3e}")
    unittest.main(argv=["etapa184"],verbosity=2)
