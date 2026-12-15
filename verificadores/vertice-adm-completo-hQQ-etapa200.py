#!/usr/bin/env python3
"""Etapa 200: teste independente do vértice ADM completo hQQ."""
import math
import unittest
import numpy as np

N=24
L=2*math.pi
eg=1e-3
eq=1.0
kap=1.0
hc,h0,T,a0=.3,.2,1.,1.
p=np.array([2.,0.,0.]); q=np.array([0.,1.,0.]); kout=p+q
x=np.arange(N)*L/N
X,Y=np.meshgrid(x,x,indexing="ij")
freq=np.fft.fftfreq(N,d=L/N)*2*math.pi
KX,KY=np.meshgrid(freq,freq,indexing="ij")
kh=kout/np.linalg.norm(kout)
e1=np.cross([0.,0.,1.],kh); e1=e1/np.linalg.norm(e1)
e2=np.array([0.,0.,1.])
ep=(np.outer(e1,e1)-np.outer(e2,e2))/math.sqrt(2)

def d(f,i):
    return np.fft.ifft2(1j*(KX if i==0 else KY)*np.fft.fft2(f)).real

def bg():
    H=hc
    a=a0
    C=math.sqrt(2*h0*T/kap)
    pd=C/T
    V=3*hc**2-h0/T
    Vp=h0/(kap*C)*(-6*hc)
    return H,a,pd,V,Vp

H,a,pd,V,Vp=bg()
Q=np.zeros_like(X); Qd=np.zeros_like(X); alpha=np.zeros_like(X); chi=np.zeros_like(X)
for vec,amp,damp in [(p,1e-3,2e-4),(q,8e-4,-1e-4)]:
    mode=np.cos(vec[0]*X+vec[1]*Y)
    al=kap*pd/(2*H)*amp
    rhs=-kap*a*a/(2*H)*(pd*damp+Vp*amp+2*V*al)
    ch=-rhs/float(vec@vec)
    Q+=amp*mode; Qd+=damp*mode; alpha+=al*mode; chi+=ch*mode

G=np.zeros((N,N,3,3)); Gdot=np.zeros_like(G)
phase=kout[0]*X+kout[1]*Y
for i in range(3):
    for j in range(3):
        G[:,:,i,j]=ep[i,j]*np.cos(phase)
        Gdot[:,:,i,j]=.2*G[:,:,i,j]

def full_density(g,lam):
    h=np.zeros_like(G); hd=np.zeros_like(G)
    dh=np.zeros((3,N,N,3,3))
    for i in range(3):
        for j in range(3):
            delta=1. if i==j else 0.
            h[:,:,i,j]=a*a*(delta+g*G[:,:,i,j])
            hd[:,:,i,j]=a*a*(2*H*(delta+g*G[:,:,i,j])+g*Gdot[:,:,i,j])
            for k in range(2): dh[k,:,:,i,j]=a*a*g*d(G[:,:,i,j],k)
    inv=np.linalg.inv(h); sq=np.sqrt(np.linalg.det(h))
    gc=np.zeros((N,N,3)); gq=np.zeros_like(gc)
    for k in range(2): gc[:,:,k]=d(chi,k); gq[:,:,k]=d(Q,k)
    Ni=lam*gc
    dNi=np.zeros((3,N,N,3))
    for k in range(2):
        for j in range(2): dNi[k,:,:,j]=lam*d(gc[:,:,j],k)
    conn=np.zeros((N,N,3,3,3))
    for i in range(3):
        for j in range(3):
            for m in range(3):
                z=np.zeros((N,N))
                for ell in range(3):
                    di=dh[i,:,:,ell,j] if i<2 else 0.
                    dj=dh[j,:,:,ell,i] if j<2 else 0.
                    dl=dh[ell,:,:,i,j] if ell<2 else 0.
                    z+=inv[:,:,m,ell]*(di+dj-dl)
                conn[:,:,m,i,j]=.5*z
    E=np.zeros_like(G)
    for i in range(3):
        for j in range(3):
            di=dNi[i,:,:,j] if i<2 else 0.
            dj=dNi[j,:,:,i] if j<2 else 0.
            E[:,:,i,j]=.5*hd[:,:,i,j]-.5*(di+dj)
            for m in range(3): E[:,:,i,j]+=conn[:,:,m,i,j]*Ni[:,:,m]
    Eup=np.einsum("...ik,...jl,...kl->...ij",inv,inv,E)
    tr=np.einsum("...ij,...ij->...",inv,E)
    E2=np.einsum("...ij,...ij->...",E,Eup)
    lapse=1+lam*alpha
    Nup=np.einsum("...ij,...j->...i",inv,Ni)
    gradterm=lam*np.sum(Nup*gq,axis=-1)
    phid=pd+lam*Qd
    kinetic=(phid-gradterm)**2/(2*lapse)
    grad=lam**2*np.einsum("...ij,...i,...j->...",inv,gq,gq)
    phi=lam*Q
    pot=V+Vp*phi+.5*phi**2
    dens=sq*((E2-tr**2)/(2*kap*lapse)+kinetic-.5*lapse*grad-lapse*pot)
    return float(dens.mean())

def full_coefficient(gstep=eg,qstep=eq):
    vals=[]
    for g in (gstep,-gstep):
        z=(full_density(g,qstep)+full_density(g,-qstep)-2*full_density(g,0))/(2*qstep**2)
        vals.append(z)
    return (vals[0]-vals[1])/(2*gstep)

def explicit_parts():
    S=np.zeros_like(G); Tten=.5*Gdot; R=np.zeros_like(G)
    for i in range(3):
        for j in range(3):
            if i<2 and j<2: S[:,:,i,j]=-d(d(chi,j),i)/a**2
            for ell in range(2):
                if j<2: R[:,:,i,j]+=G[:,:,i,ell]*d(d(chi,j),ell)/a**2
            for m in range(2):
                di=d(G[:,:,m,j],i) if i<2 else 0.
                dj=d(G[:,:,m,i],j) if j<2 else 0.
                dm=d(G[:,:,i,j],m)
                conn=.5*(di+dj-dm)
                R[:,:,i,j]+=conn*d(chi,m)/a**2
    trS=np.trace(S,axis1=-2,axis2=-1)
    trR=np.trace(R,axis1=-2,axis2=-1)
    trTS=np.einsum("...ij,...ji->...",Tten,S)
    trSR=np.einsum("...ij,...ji->...",S,R)
    gradQ=np.stack([d(Q,0),d(Q,1),np.zeros_like(X)],axis=-1)
    gradChi=np.stack([d(chi,0),d(chi,1),np.zeros_like(X)],axis=-1)
    direct=.5*a*np.einsum("...ij,...i,...j->...",G,gradQ,gradQ)
    shift=a*pd*np.einsum("...ij,...j,...i->...",G,gradChi,gradQ)
    grav=a**3/(2*kap)*(4*H*alpha*trR+2*trSR-2*trS*trR-2*alpha*trTS)
    return {"direct":float(direct.mean()),"shift":float(shift.mean()),
            "gravity":float(grav.mean()),"total":float((direct+shift+grav).mean())}

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full=full_coefficient()
        cls.parts=explicit_parts()
    def test_background_and_constraints_finite(self):
        self.assertTrue(np.isfinite(Q).all() and np.isfinite(alpha).all() and np.isfinite(chi).all())
        self.assertGreater(H,0); self.assertGreater(a,0); self.assertGreater(pd,0)
    def test_tensor_is_transverse_traceless(self):
        self.assertAlmostEqual(float(np.trace(ep)),0.,places=14)
        self.assertLess(np.max(np.abs(ep@kh)),1e-14)
        self.assertAlmostEqual(float(np.sum(ep*ep)),1.,places=14)
    def test_shift_and_gravity_are_nonzero(self):
        self.assertNotAlmostEqual(self.parts["shift"],0.,places=12)
        self.assertNotAlmostEqual(self.parts["gravity"],0.,places=12)
    def test_explicit_cubic_matches_full_adm(self):
        rel=abs(self.full-self.parts["total"])/max(abs(self.full),1e-14)
        self.assertLess(rel,2e-5)
    def test_complete_term_differs_from_direct_vertex(self):
        self.assertGreater(abs(self.full-self.parts["direct"]),1e-9)
    def test_finite_difference_converges(self):
        coarse=full_coefficient(2e-3,1.2)
        fine=full_coefficient(1e-3,1.0)
        rel=abs(coarse-fine)/max(abs(fine),1e-14)
        self.assertLess(rel,2e-3)

if __name__=="__main__":
    parts=explicit_parts(); full=full_coefficient()
    print("ADM completo = %.12e" % full)
    print("direto = %.12e; shift = %.12e; gravitacional = %.12e" %
          (parts["direct"],parts["shift"],parts["gravity"]))
    print("soma explicita = %.12e; erro relativo = %.6e" %
          (parts["total"],abs(full-parts["total"])/abs(full)))
    unittest.main(verbosity=2)
