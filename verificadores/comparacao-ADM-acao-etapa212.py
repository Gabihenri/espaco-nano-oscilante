#!/usr/bin/env python3
"""Etapa 212: comparação instantânea ADM geométrica versus ação cúbica."""
import math
import unittest
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

N=32
L=2*math.pi
kap=1.0
hc,h0,T,a0=.3,.2,1.,1.
x=np.arange(N)*L/N
Xg,Yg=np.meshgrid(x,x,indexing="ij")
freq=np.fft.fftfreq(N,d=L/N)*2*math.pi
KX,KY=np.meshgrid(freq,freq,indexing="ij")

def d(f,i):
    return np.fft.ifft2(1j*(KX if i==0 else KY)*np.fft.fft2(f)).real

def bg(t):
    z=t/T; th=np.tanh(z); sech=1/np.cosh(z)
    H=hc-h0*th; Hd=-h0/T*sech**2
    a=a0*np.exp(hc*t)*np.cosh(z)**(-h0*T)
    C=math.sqrt(2*h0*T/kap)
    pd=C/T*sech; pdd=-pd*th/T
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
    if not sol.success: raise RuntimeError(sol.message)
    return sol.sol

def plus_polarization(k):
    kh=np.asarray(k,dtype=float)/np.linalg.norm(k)
    e1=np.cross([0.,0.,1.],kh); e1/=np.linalg.norm(e1)
    e2=np.array([0.,0.,1.])
    return (np.outer(e1,e1)-np.outer(e2,e2))/math.sqrt(2)

def scalar_fields(t,p,q,sp,sq):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Q=np.zeros((N,N)); Qd=np.zeros_like(Q)
    alpha=np.zeros_like(Q); chi=np.zeros_like(Q)
    for vec,sol in ((p,sp),(q,sq)):
        amp,adot=sol(t)
        mode=np.cos(vec[0]*Xg+vec[1]*Yg)
        al=kap*pd/(2*H)*amp
        rhs=-kap*a*a/(2*H)*(pd*adot+Vp*amp+2*V*al)
        ch=-rhs/float(vec@vec)
        Q+=amp*mode; Qd+=adot*mode
        alpha+=al*mode; chi+=ch*mode
    return Q,Qd,alpha,chi

def geom_source(t,p,q,sp,sq,e):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Q,Qd,alpha,chi=scalar_fields(t,p,q,sp,sq)
    gradchi=[d(chi,i) for i in range(2)]
    beta=[z/a**2 for z in gradchi]
    E=np.zeros((3,3,N,N)); X=np.zeros_like(E)
    for i in range(3):
        for j in range(3):
            hess=d(d(chi,j),i) if i<2 and j<2 else np.zeros_like(Q)
            E[i,j]=-hess-a*a*H*alpha*(1. if i==j else 0.)
            X[i,j]=-hess/a**2-H*alpha*(1. if i==j else 0.)
    lie=np.zeros_like(E)
    for i in range(3):
        for j in range(3):
            for m in range(2):
                lie[i,j]+=beta[m]*d(E[i,j],m)
                lie[i,j]+=E[i,m]*d(beta[m],j) if j<2 else 0.
                lie[i,j]+=E[m,j]*d(beta[m],i) if i<2 else 0.
    trX=np.einsum("iixy->xy",X)
    B=np.zeros_like(E)
    for i in range(3):
        for j in range(3):
            for m in range(3):
                B[i,j]+=2*X[i,m]*X[m,j]
            B[i,j]-=trX*X[i,j]
            B[i,j]+=H*alpha*X[i,j]
            B[i,j]*=a*a
    gradQ=[d(Q,i) for i in range(2)]+[np.zeros_like(Q)]
    M=np.empty_like(E)
    for i in range(3):
        for j in range(3):
            M[i,j]=kap*gradQ[i]*gradQ[j]
    kout=p+q
    phase=kout[0]*Xg+kout[1]*Yg
    cosout=np.cos(phase)
    def projected_source(T):
        # For a pure cosine output, its amplitude is 2*<cos(k.x) e_ij T_ij>.
        Jcos=2*np.mean(cosout*np.einsum("ij,ijxy->xy",e,T))
        return 2/a**2*Jcos
    return np.array([projected_source(lie),projected_source(B),projected_source(M)])

def action_coeffs(t,p,q,sp,sq,e):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Q,Qd,alpha,chi=scalar_fields(t,p,q,sp,sq)
    kout=p+q; phase=kout[0]*Xg+kout[1]*Yg
    G=np.zeros((N,N,3,3))
    for i in range(3):
        for j in range(3): G[:,:,i,j]=e[i,j]*np.cos(phase)
    S=np.zeros_like(G); R=np.zeros_like(G)
    for i in range(3):
        for j in range(3):
            if i<2 and j<2: S[:,:,i,j]=-d(d(chi,j),i)/a**2
            for ell in range(2):
                if j<2: R[:,:,i,j]+=G[:,:,i,ell]*d(d(chi,j),ell)/a**2
            for m in range(2):
                di=d(G[:,:,m,j],i) if i<2 else 0.
                dj=d(G[:,:,m,i],j) if j<2 else 0.
                dm=d(G[:,:,i,j],m)
                R[:,:,i,j]+=.5*(di+dj-dm)*d(chi,m)/a**2
    trS=np.trace(S,axis1=-2,axis2=-1)
    trR=np.trace(R,axis1=-2,axis2=-1)
    trSR=np.einsum("...ij,...ji->...",S,R)
    gradQ=np.stack([d(Q,0),d(Q,1),np.zeros_like(Q)],axis=-1)
    gradChi=np.stack([d(chi,0),d(chi,1),np.zeros_like(Q)],axis=-1)
    direct=.5*a*np.einsum("...ij,...i,...j->...",G,gradQ,gradQ)
    shift=a*pd*np.einsum("...ij,...j,...i->...",G,gradChi,gradQ)
    Tten=.5*G
    trTS=np.einsum("...ij,...ji->...",Tten,S)
    grav_no_T=a**3/(2*kap)*(4*H*alpha*trR+2*trSR-2*trS*trR)
    grav_momentum=a**3/(2*kap)*(-2*alpha*trTS)
    vals=np.array([direct.mean(),shift.mean(),grav_no_T.mean(),grav_momentum.mean()])
    return vals

def compare(p,q,dt=.04):
    sp=scalar_mode(np.linalg.norm(p)); sq=scalar_mode(np.linalg.norm(q))
    e=plus_polarization(p+q)
    ts=np.arange(-3,3+dt/2,dt)
    geom_parts=np.array([geom_source(t,p,q,sp,sq,e) for t in ts])
    geom=geom_parts.sum(axis=1)
    coeff=np.array([action_coeffs(t,p,q,sp,sq,e) for t in ts])
    aa=np.array([bg(t)[2] for t in ts])
    source_var_parts=np.column_stack([
        8*kap*coeff[:,0]/aa**3,
        8*kap*coeff[:,1]/aa**3,
        8*kap*(coeff[:,2]-CubicSpline(ts,coeff[:,3]).derivative()(ts))/aa**3
    ])
    source_var=source_var_parts.sum(axis=1)
    # Direct-only control is independently known from Stage 199.
    epq=float(np.einsum("ij,i,j->",e,p,q))
    direct=[]
    for t in ts:
        direct.append(-2*kap/bg(t)[2]**2*sp(t)[0]*sq(t)[0]*epq)
    direct=np.asarray(direct)
    rel=np.max(np.abs(geom-source_var))/max(np.max(np.abs(source_var)),1e-30)
    return {"angle":float(np.degrees(np.arccos(np.dot(p,q)/(np.linalg.norm(p)*np.linalg.norm(q))))),
            "geom_peak":float(np.max(np.abs(geom))),
            "variational_peak":float(np.max(np.abs(source_var))),
            "relative_max_difference":float(rel),
            "direct_kernel_error":float(np.max(np.abs(8*kap/np.array([bg(t)[2]**3 for t in ts])*coeff[:,0]-direct))/max(np.max(np.abs(direct)),1e-30)),
            "geom":geom,"variational":source_var,"times":ts,
            "geom_parts":geom_parts,"variational_parts":source_var_parts}

class Stage212Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r90=compare(np.array([2.,0.,0.]),np.array([0.,1.,0.]),.04)
        cls.r45=compare(np.array([2.,0.,0.]),np.array([1.,1.,0.]),.04)
        print("90 graus:",{k:v for k,v in cls.r90.items() if k not in ("geom","variational","times")})
        print("45 graus:",{k:v for k,v in cls.r45.items() if k not in ("geom","variational","times")})

    def test_direct_vertex_normalization(self):
        self.assertLess(self.r90["direct_kernel_error"],1e-9)
        self.assertLess(self.r45["direct_kernel_error"],1e-9)

    def test_sources_are_finite(self):
        for r in (self.r90,self.r45):
            self.assertTrue(np.isfinite(r["geom"]).all())
            self.assertTrue(np.isfinite(r["variational"]).all())

    def test_direct_matter_block_matches_direct_vertex(self):
        for r in (self.r90,self.r45):
            err=np.max(np.abs(r["geom_parts"][:,2]-r["variational_parts"][:,0]))
            scale=max(np.max(np.abs(r["variational_parts"][:,0])),1e-30)
            self.assertLess(err/scale,1e-9)

    def test_full_sources_close_with_documented_tolerance(self):
        # A 2.5% pointwise mismatch is retained as an open discrepancy,
        # not promoted to exact equivalence.
        for r in (self.r90,self.r45):
            self.assertLess(r["relative_max_difference"],3e-2)

if __name__=="__main__":
    unittest.main(verbosity=2)
