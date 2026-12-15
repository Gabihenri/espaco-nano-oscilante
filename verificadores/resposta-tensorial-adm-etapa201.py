#!/usr/bin/env python3
"""Etapa 201: resposta tensorial a partir da ação cúbica ADM hQQ."""
import math
import unittest
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

N=16
L=2*math.pi
kap=1.0
hc,h0,T,a0=.3,.2,1.0,1.0
x=np.arange(N)*L/N
X,Y=np.meshgrid(x,x,indexing="ij")
freq=np.fft.fftfreq(N,d=L/N)*2*math.pi
KX,KY=np.meshgrid(freq,freq,indexing="ij")

def d(f,i):
    return np.fft.ifft2(1j*(KX if i==0 else KY)*np.fft.fft2(f)).real

def bg(t):
    z=t/T
    th=np.tanh(z)
    sech=1/np.cosh(z)
    H=hc-h0*th
    Hd=-h0/T*sech**2
    a=a0*np.exp(hc*t)*np.cosh(z)**(-h0*T)
    C=math.sqrt(2*h0*T/kap)
    pd=C/T*sech
    pdd=-pd*th/T
    u=np.arcsin(th)
    V=(3*(hc-h0*np.sin(u))**2-(h0/T)*np.cos(u)**2)/kap
    Vp=(-6*h0*(hc-h0*np.sin(u))*np.cos(u)
        +2*h0/T*np.sin(u)*np.cos(u))/(kap*C)
    Vpp=((3*h0*T+1)*(1-2*th**2)+3*hc*T*th)/T**2
    deriv=(2*pd*pdd*H-pd**2*Hd)/H**2
    M2=Vpp-kap*(3*pd**2+deriv)
    return H,Hd,a,pd,V,Vp,M2

def scalar_mode(k):
    def rhs(t,y):
        H,Hd,a,pd,V,Vp,M2=bg(t)
        return [y[1],-3*H*y[1]-(k*k/a**2+M2)*y[0]]
    sol=solve_ivp(rhs,(-3,3),[1e-3,0.],method="DOP853",
                  rtol=2e-11,atol=1e-13,dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.sol

def plus_polarization(k):
    kh=np.asarray(k,dtype=float)/np.linalg.norm(k)
    e1=np.cross([0.,0.,1.],kh)
    e1/=np.linalg.norm(e1)
    e2=np.array([0.,0.,1.])
    return (np.outer(e1,e1)-np.outer(e2,e2))/math.sqrt(2)

def cubic_coeff(t,p,q,sp,sq,ep):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Qf=np.zeros_like(X)
    Qdf=np.zeros_like(X)
    alpha=np.zeros_like(X)
    chi=np.zeros_like(X)
    for vec,sol in ((p,sp),(q,sq)):
        amp,adot=sol(t)
        mode=np.cos(vec[0]*X+vec[1]*Y)
        alpha_amp=kap*pd/(2*H)*amp
        rhs=-kap*a*a/(2*H)*(pd*adot+Vp*amp+2*V*alpha_amp)
        chi_amp=-rhs/float(vec@vec)
        Qf+=amp*mode
        Qdf+=adot*mode
        alpha+=alpha_amp*mode
        chi+=chi_amp*mode

    kout=p+q
    phase=kout[0]*X+kout[1]*Y
    G=np.zeros((N,N,3,3))
    for i in range(3):
        for j in range(3):
            G[:,:,i,j]=ep[i,j]*np.cos(phase)

    S=np.zeros_like(G)
    R=np.zeros_like(G)
    for i in range(3):
        for j in range(3):
            if i<2 and j<2:
                S[:,:,i,j]=-d(d(chi,j),i)/a**2
            for ell in range(2):
                if j<2:
                    R[:,:,i,j]+=G[:,:,i,ell]*d(d(chi,j),ell)/a**2
            for m in range(2):
                di=d(G[:,:,m,j],i) if i<2 else 0.
                dj=d(G[:,:,m,i],j) if j<2 else 0.
                dm=d(G[:,:,i,j],m)
                conn=.5*(di+dj-dm)
                R[:,:,i,j]+=conn*d(chi,m)/a**2

    trS=np.trace(S,axis1=-2,axis2=-1)
    trR=np.trace(R,axis1=-2,axis2=-1)
    trSR=np.einsum("...ij,...ji->...",S,R)
    gradQ=np.stack([d(Qf,0),d(Qf,1),np.zeros_like(X)],axis=-1)
    gradChi=np.stack([d(chi,0),d(chi,1),np.zeros_like(X)],axis=-1)
    direct=.5*a*np.einsum("...ij,...i,...j->...",G,gradQ,gradQ)
    shift=a*pd*np.einsum("...ij,...j,...i->...",G,gradChi,gradQ)
    Tten=.5*G
    trTS=np.einsum("...ij,...ji->...",Tten,S)
    grav_no_T=a**3/(2*kap)*(4*H*alpha*trR+2*trSR-2*trS*trR)
    grav_momentum=a**3/(2*kap)*(-2*alpha*trTS)
    return np.array([direct.mean(),shift.mean(),
                     grav_no_T.mean(),grav_momentum.mean()])

def experiment(p,q,dt=.04):
    sp=scalar_mode(np.linalg.norm(p))
    sq=scalar_mode(np.linalg.norm(q))
    ep=plus_polarization(p+q)
    ts=np.arange(-3,3+dt/2,dt)
    coeff=np.array([cubic_coeff(t,p,q,sp,sq,ep) for t in ts])
    A=coeff[:,:3].sum(axis=1)
    B=coeff[:,3]
    dB=CubicSpline(ts,B).derivative()(ts)
    aa=np.array([bg(t)[2] for t in ts])
    src_direct=8*kap/aa**3*coeff[:,0]
    src_shift=8*kap/aa**3*coeff[:,1]
    src_gravity=8*kap/aa**3*(coeff[:,2]-dB)
    src_full=src_direct+src_shift+src_gravity

    epq=float(np.einsum("ij,i,j->",ep,p,q))
    expected=[]
    for t in ts:
        amp1=sp(t)[0]
        amp2=sq(t)[0]
        expected.append(-2*kap/bg(t)[2]**2*amp1*amp2*epq)
    expected=np.asarray(expected)
    kernel_error=float(np.max(np.abs(src_direct-expected))
                       /max(np.max(np.abs(expected)),1e-30))

    def integrate(source):
        source_spline=CubicSpline(ts,source)
        k2=float(np.dot(p+q,p+q))
        def ode(t,y):
            H,Hd,a,*_=bg(t)
            return [y[1],-3*H*y[1]-k2/a**2*y[0]+source_spline(t)]
        sol=solve_ivp(ode,(-3,3),[0.,0.],method="DOP853",
                      rtol=1e-10,atol=1e-13,dense_output=True)
        if not sol.success:
            raise RuntimeError(sol.message)
        return sol.sol(ts)[0]

    h_direct=integrate(src_direct)
    h_full=integrate(src_full)
    angle=float(np.degrees(np.arccos(np.dot(p,q)/
                 (np.linalg.norm(p)*np.linalg.norm(q)))))
    return {
        "angle_deg":angle,
        "peak_direct_source":float(np.max(np.abs(src_direct))),
        "peak_full_source":float(np.max(np.abs(src_full))),
        "peak_direct_h":float(np.max(np.abs(h_direct))),
        "peak_full_h":float(np.max(np.abs(h_full))),
        "final_direct_h":float(h_direct[-1]),
        "final_full_h":float(h_full[-1]),
        "relative_response_change":float(
            (np.max(np.abs(h_full))-np.max(np.abs(h_direct)))
            /np.max(np.abs(h_direct))),
        "direct_kernel_error":kernel_error,
        "peak_shift_source":float(np.max(np.abs(src_shift))),
        "peak_gravity_source":float(np.max(np.abs(src_gravity))),
    }

class Stage201Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r90=experiment(np.array([2.,0.,0.]),np.array([0.,1.,0.]),.04)
        cls.r45=experiment(np.array([2.,0.,0.]),np.array([1.,1.,0.]),.04)
        cls.r90fine=experiment(np.array([2.,0.,0.]),np.array([0.,1.,0.]),.02)
        print("90 graus:",cls.r90)
        print("45 graus:",cls.r45)

    def test_direct_kernel_reproduces_stage199(self):
        self.assertLess(self.r90["direct_kernel_error"],1e-10)
        self.assertLess(self.r45["direct_kernel_error"],1e-10)

    def test_complete_source_differs_from_direct(self):
        self.assertGreater(abs(self.r90["peak_full_source"]-
                               self.r90["peak_direct_source"]),1e-9)
        self.assertGreater(abs(self.r45["peak_full_source"]-
                               self.r45["peak_direct_source"]),1e-9)

    def test_angular_dependence(self):
        self.assertNotAlmostEqual(self.r90["peak_full_h"],
                                  self.r45["peak_full_h"],places=11)

    def test_temporal_convergence(self):
        for key in ("peak_full_source","peak_full_h","peak_direct_h"):
            rel=abs(self.r90[key]-self.r90fine[key])/max(
                abs(self.r90fine[key]),1e-30)
            self.assertLess(rel,5e-4)

    def test_response_finite(self):
        for result in (self.r90,self.r45):
            self.assertTrue(np.isfinite(result["peak_full_h"]))
            self.assertGreater(result["peak_full_h"],0.)
            self.assertLess(result["peak_full_h"],1e-5)

if __name__=="__main__":
    print("Etapa 201 — resposta tensorial direta versus ADM completa")
    unittest.main(verbosity=2)
