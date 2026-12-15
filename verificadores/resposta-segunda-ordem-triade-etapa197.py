#!/usr/bin/env python3
"""Etapa 197: resposta quadratica de uma triade de Fourier via acao ADM cubica."""
import math
import unittest
import numpy as np

HC,H0,T,KAPPA,A0=0.3,0.2,1.0,1.0,1.0
C0=math.sqrt(2*H0*T/KAPPA)
NG=64
X=2*np.pi*np.arange(NG)/NG
KN=np.fft.fftfreq(NG,1/NG)
AMP=1e-3
HFD=1e-4

def bg(t):
    z=math.tanh(t); s=1/math.cosh(t)
    H=HC-H0*z
    a=A0*math.exp(HC*t-H0*math.log(math.cosh(t)))
    pd=C0*s
    u=math.asin(z)
    V=(3*(HC-H0*math.sin(u))**2-H0*math.cos(u)**2)/KAPPA
    Vp=(-6*H0*(HC-H0*math.sin(u))*math.cos(u)+2*H0*math.cos(u)*math.sin(u))/(KAPPA*C0)
    Vpp=((3*H0+1)*(1-2*z*z)+3*HC*z)
    Vppp=s/C0*(3*HC-(12*H0+4)*z)
    return H,a,pd,V,Vp,Vpp,Vppp

def lin_rhs(t,y,k):
    H,a,pd,V,Vp,Vpp,Vppp=bg(t)
    return np.array([y[1],-3*H*y[1]-(k*k/a**2+Vpp)*y[0]])

def lin_mode(k,dt):
    ts=np.arange(-3,3+dt/2,dt)
    ys=np.zeros((len(ts),2)); ys[0]=[AMP,0]
    for i,t in enumerate(ts[:-1]):
        y=ys[i]; h=dt
        k1=lin_rhs(t,y,k); k2=lin_rhs(t+h/2,y+h*k1/2,k)
        k3=lin_rhs(t+h/2,y+h*k2/2,k); k4=lin_rhs(t+h,y+h*k3,k)
        ys[i+1]=y+h*(k1+2*k2+2*k3+k4)/6
    return ts,ys

def L3(t,A,B,C,Ad,Bd,Cd):
    H,a,pd,V,Vp,Vpp,Vppp=bg(t)
    q=A*np.cos(X)+B*np.cos(2*X)+C*np.cos(3*X)
    qd=Ad*np.cos(X)+Bd*np.cos(2*X)+Cd*np.cos(3*X)
    alpha=KAPPA*pd*q/(2*H)
    lapchi=-KAPPA*a*a/(2*H)*(pd*qd+Vp*q+2*V*alpha)
    sh=np.fft.fft(lapchi); ch=np.zeros_like(sh,dtype=complex)
    nz=KN!=0
    ch[nz]=-sh[nz]/KN[nz]**2
    gradchi=np.fft.ifft(1j*KN*ch).real
    gradq=np.fft.ifft(1j*KN*np.fft.fft(q)).real
    # In one spatial dimension, (chi_xx)^2-(chi_xx)^2 vanishes identically.
    dens=(3*H*H*alpha**3/KAPPA+2*H*alpha**2*lapchi/(KAPPA*a*a)
      -qd*gradchi*gradq/a**2-alpha*qd**2/2
      +alpha*pd*gradchi*gradq/a**2+alpha**2*pd*qd-alpha**3*pd**2/2
      -alpha*gradq**2/(2*a*a)-alpha*Vpp*q*q/2-Vppp*q**3/6)
    return a**3*np.mean(dens)

def variations(t,A,B,Ad,Bd,h=HFD):
    dLdC=(L3(t,A,B,h,Ad,Bd,0)-L3(t,A,B,-h,Ad,Bd,0))/(2*h)
    dLdCd=(L3(t,A,B,0,Ad,Bd,h)-L3(t,A,B,0,Ad,Bd,-h))/(2*h)
    return dLdC,dLdCd

def experiment(dt=.002):
    ts,m1=lin_mode(1,dt); _,m2=lin_mode(2,dt)
    dLdC=np.zeros(len(ts)); pC=np.zeros(len(ts))
    for i,t in enumerate(ts):
        dLdC[i],pC[i]=variations(t,m1[i,0],m2[i,0],m1[i,1],m2[i,1])
    E3=np.gradient(pC,ts,edge_order=2)-dLdC
    Epot=np.array([bg(t)[1]**3*bg(t)[6]*m1[i,0]*m2[i,0]/4
                   for i,t in enumerate(ts)])
    Egrav=E3-Epot
    force=-2*E3/np.array([bg(t)[1]**3 for t in ts])
    resp=np.zeros((len(ts),2))
    for i,t in enumerate(ts[:-1]):
        h=ts[i+1]-t; f0,f1=force[i],force[i+1]; fm=(f0+f1)/2
        def rhs(tt,y,f):
            H,a,pd,V,Vp,Vpp,Vppp=bg(tt)
            return np.array([y[1],-3*H*y[1]-(9/a**2+Vpp)*y[0]+f])
        y=resp[i]; k1=rhs(t,y,f0); k2=rhs(t+h/2,y+h*k1/2,fm)
        k3=rhs(t+h/2,y+h*k2/2,fm); k4=rhs(t+h,y+h*k3,f1)
        resp[i+1]=y+h*(k1+2*k2+2*k3+k4)/6
    j=int(np.argmax(np.abs(E3)))
    parent=max(np.max(np.abs(m1[:,0])),np.max(np.abs(m2[:,0])))
    return dict(ts=ts,m1=m1,m2=m2,E3=E3,Epot=Epot,Egrav=Egrav,resp=resp,
      peak_t=float(ts[j]),peak_E=float(E3[j]),peak_pot=float(Epot[j]),
      peak_grav=float(Egrav[j]),max_resp=float(np.max(np.abs(resp[:,0]))),
      final_resp=float(resp[-1,0]),ratio=float(np.max(np.abs(resp[:,0]))/parent))

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=experiment(.002)
    def test_poisson_constraint(self):
        t=.1; H,a,pd,V,Vp,Vpp,Vppp=bg(t)
        q=AMP*(np.cos(X)+np.cos(2*X)); qd=AMP*(.2*np.cos(X)-.1*np.cos(2*X))
        al=KAPPA*pd*q/(2*H); src=-KAPPA*a*a/(2*H)*(pd*qd+Vp*q+2*V*al)
        sh=np.fft.fft(src); ch=np.zeros_like(sh,dtype=complex); nz=KN!=0
        ch[nz]=-sh[nz]/KN[nz]**2
        recovered=np.fft.ifft(-KN**2*ch).real
        self.assertLess(np.max(np.abs(recovered-(src-np.mean(src)))),1e-12)
        self.assertAlmostEqual(float(np.mean(np.fft.ifft(ch).real)),0,places=13)
    def test_potential_triad_projection(self):
        t=.4; H,a,pd,V,Vp,Vpp,Vppp=bg(t); A,B=7e-4,9e-4; h=1e-4
        def potential_only(C):
            q=A*np.cos(X)+B*np.cos(2*X)+C*np.cos(3*X)
            return -a**3*Vppp*np.mean(q**3)/6
        num=(potential_only(h)-potential_only(-h))/(2*h)
        self.assertAlmostEqual(num,-a**3*Vppp*A*B/4,delta=2e-12)
    def test_quadratic_scaling_of_source(self):
        t=.2; A=B=AMP
        d1=variations(t,A,B,.2*AMP,-.1*AMP)[0]
        d2=variations(t,2*A,2*B,.4*AMP,-.2*AMP)[0]
        self.assertAlmostEqual(d2/d1,4,delta=2e-5)
    def test_response_finite_and_perturbative(self):
        self.assertTrue(np.all(np.isfinite(self.r["resp"])))
        self.assertGreater(self.r["max_resp"],0)
        self.assertLess(self.r["ratio"],1e-2)
    def test_step_convergence(self):
        fine=experiment(.001); coarse=self.r
        es=abs(fine["peak_E"]-coarse["peak_E"])/abs(fine["peak_E"])
        er=abs(fine["max_resp"]-coarse["max_resp"])/fine["max_resp"]
        self.assertLess(es,2e-3); self.assertLess(er,2e-3)

if __name__=="__main__":
    r=experiment(.002)
    print("Etapa 197 — triade classica k1=1, k2=2 -> k3=3")
    print(f"pico: t={r['peak_t']:+.4f}, E3={r['peak_E']:+.8e}")
    print(f"decomposicao: potencial={r['peak_pot']:+.8e}, ADM={r['peak_grav']:+.8e}")
    print(f"max |Q3(2)|={r['max_resp']:.8e}; razao pais={r['ratio']:.8e}")
    print(f"Q3(2)(tf)={r['final_resp']:+.8e}")
    unittest.main(verbosity=2)
