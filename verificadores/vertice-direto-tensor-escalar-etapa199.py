#!/usr/bin/env python3
"""Etapa 199: resposta tensorial pelo vértice direto hQQ (contribuição isolada)."""
import math
import unittest
import numpy as np

HC,H0,T,KAPPA,A0=.3,.2,1.,1.,1.
AMP=1e-3

def bg(t):
    z=math.tanh(t); s=1/math.cosh(t)
    H=HC-H0*z
    a=A0*math.exp(HC*t-H0*math.log(math.cosh(t)))
    C=math.sqrt(2*H0*T/KAPPA)
    Vpp=((3*H0*T+1)*(1-2*z*z)+3*HC*T*z)/T**2
    return H,a,Vpp

def rhs_scalar(t,y,k):
    H,a,m2=bg(t)
    return np.array([y[1],-3*H*y[1]-(k*k/a**2+m2)*y[0]])

def integrate_scalar(k,dt):
    ts=np.arange(-3,3+dt/2,dt)
    ys=np.zeros((len(ts),2)); ys[0]=[AMP,0.]
    for n,t in enumerate(ts[:-1]):
        y=ys[n]; h=dt
        f1=rhs_scalar(t,y,k); f2=rhs_scalar(t+h/2,y+h*f1/2,k)
        f3=rhs_scalar(t+h/2,y+h*f2/2,k); f4=rhs_scalar(t+h,y+h*f3,k)
        ys[n+1]=y+h*(f1+2*f2+2*f3+f4)/6
    return ts,ys

def geometry(p,q):
    p=np.array([p[0],p[1],0.],float)
    q=np.array([q[0],q[1],0.],float)
    kout=p+q; khat=kout/np.linalg.norm(kout)
    z=np.array([0.,0.,1.])
    e1=np.cross(z,khat); e1=e1/np.linalg.norm(e1)
    e2=np.cross(khat,e1)
    ep=(np.outer(e1,e1)-np.outer(e2,e2))/math.sqrt(2)
    ex=(np.outer(e1,e2)+np.outer(e2,e1))/math.sqrt(2)
    return p,q,kout,ep,ex,float(p@ep@q),float(p@ex@q)

def run_case(p,q,dt=.02):
    p,q,kout,ep,ex,cp,cx=geometry(p,q)
    ts,m1=integrate_scalar(np.linalg.norm(p),dt)
    _,m2=integrate_scalar(np.linalg.norm(q),dt)
    k=np.linalg.norm(kout)
    source=-2*KAPPA*cp*m1[:,0]*m2[:,0]
    source_cross=-2*KAPPA*cx*m1[:,0]*m2[:,0]
    source=source/np.array([bg(t)[1]**2 for t in ts])
    source_cross=source_cross/np.array([bg(t)[1]**2 for t in ts])
    def integrate(src):
        out=np.zeros((len(ts),2))
        def f(t,y,s):
            H,a,_=bg(t)
            return np.array([y[1],-3*H*y[1]-k*k/a**2*y[0]+s])
        for n,t in enumerate(ts[:-1]):
            h=ts[n+1]-t; s0,s1=src[n],src[n+1]; sm=(s0+s1)/2
            y=out[n]; f1=f(t,y,s0); f2=f(t+h/2,y+h*f1/2,sm)
            f3=f(t+h/2,y+h*f2/2,sm); f4=f(t+h,y+h*f3,s1)
            out[n+1]=y+h*(f1+2*f2+2*f3+f4)/6
        return out
    plus=integrate(source); cross=integrate(source_cross)
    angle=math.degrees(math.acos(float(p@q)/(np.linalg.norm(p)*np.linalg.norm(q))))
    return {"angle":angle,"kout":kout,"polarization_plus":cp,"polarization_cross":cx,
      "peak_source":float(np.max(np.abs(source))),
      "max_h_plus":float(np.max(np.abs(plus[:,0]))),
      "max_h_cross":float(np.max(np.abs(cross[:,0]))),
      "final_h_plus":float(plus[-1,0]),"source":source,"plus":plus}

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r90=run_case((2,0),(0,1),.02)
        cls.r45=run_case((2,0),(1,1),.02)
    def test_polarization_basis_is_tt_and_orthonormal(self):
        p,q,k,ep,ex,cp,cx=geometry((2,0),(0,1))
        kh=k/np.linalg.norm(k)
        for e in (ep,ex):
            self.assertLess(np.max(np.abs(e-e.T)),1e-14)
            self.assertLess(abs(np.trace(e)),1e-14)
            self.assertLess(np.max(np.abs(e@kh)),1e-14)
            self.assertAlmostEqual(float(np.sum(e*e)),1.,places=13)
        self.assertAlmostEqual(float(np.sum(ep*ex)),0.,places=13)
    def test_planar_cross_polarization_vanishes(self):
        self.assertAlmostEqual(self.r90["polarization_cross"],0.,places=14)
        self.assertAlmostEqual(self.r45["polarization_cross"],0.,places=14)
    def test_plus_polarization_is_nonzero(self):
        self.assertNotEqual(self.r90["polarization_plus"],0.)
        self.assertNotEqual(self.r45["polarization_plus"],0.)
    def test_angle_changes_tensor_source_and_response(self):
        self.assertNotAlmostEqual(self.r90["peak_source"],self.r45["peak_source"],places=12)
        self.assertNotAlmostEqual(self.r90["max_h_plus"],self.r45["max_h_plus"],places=12)
    def test_response_is_finite_and_small(self):
        for r in (self.r90,self.r45):
            self.assertTrue(np.isfinite(r["max_h_plus"]))
            self.assertGreater(r["max_h_plus"],0.)
            self.assertLess(r["max_h_plus"],1e-5)
    def test_temporal_convergence(self):
        fine=run_case((2,0),(0,1),.01)
        for key in ("peak_source","max_h_plus"):
            rel=abs(fine[key]-self.r90[key])/abs(fine[key])
            self.assertLess(rel,2e-3)

if __name__=="__main__":
    for r in (run_case((2,0),(0,1),.02),run_case((2,0),(1,1),.02)):
        print(f"angulo={r['angle']:.1f} graus; k_saida={r['kout']}")
        print(f"e_plus.p.q={r['polarization_plus']:+.9e}; e_cross.p.q={r['polarization_cross']:+.9e}")
        print(f"pico fonte direta={r['peak_source']:.9e}")
        print(f"max |h_plus|={r['max_h_plus']:.9e}; max |h_cross|={r['max_h_cross']:.9e}; h_plus(final)={r['final_h_plus']:+.9e}")
    unittest.main(verbosity=2)
