#!/usr/bin/env python3
"""Etapa 218: derivada funcional espacial independente dos termos ADM hQQ."""
import runpy, unittest
import numpy as np

B=runpy.run_path("verificadores/comparacao-ADM-acao-etapa212.py")
K=runpy.run_path("verificadores/kernels-Fourier-ADM-acao-etapa214.py")
bg=B["bg"]; scalar_mode=B["scalar_mode"]; scalar_fields=B["scalar_fields"]
d=B["d"]; N=B["N"]; Xg=B["Xg"]; Yg=B["Yg"]; kap=B["kap"]
pol=B["plus_polarization"]; action_kernel=K["action_kernel"]

def deriv(f,i):
    return d(f,i)

def spatial_euler_lagrange(t,p,q,sp,sq,e):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Q,Qd,alpha,chi=scalar_fields(t,p,q,sp,sq)
    k=np.asarray(p)+np.asarray(q)
    phase=k[0]*Xg+k[1]*Yg
    c=np.cos(phase)
    # S^i_j = -a^-2 partial_i partial_j chi, with z components zero.
    S=np.zeros((3,3,N,N))
    gradchi=np.zeros((3,N,N))
    for i in range(2): gradchi[i]=deriv(chi,i)
    for i in range(2):
        for j in range(2): S[i,j]=-deriv(deriv(chi,j),i)/a**2
    trS=np.einsum("iixy->xy",S)
    C=np.zeros_like(S)
    for i in range(3):
        for j in range(3):
            C[i,j]=2*S[i,j]
            if i==j: C[i,j]+=4*H*alpha-2*trS
    # Euler derivative of the R-dependent gravitational density:
    # pref/a^2 [ C^j_a d_b d_j chi
    # + 1/2(-d_l(C^b_l d_a chi)-d_j(C^j_b d_a chi)
    #       +d_m(C^b_a d_m chi)) ], symmetrized in (a,b).
    P=np.zeros_like(S)
    for aidx in range(3):
        for bidx in range(3):
            first=0.
            for j in range(2):
                first += C[j,aidx]*deriv(deriv(chi,j),bidx) if bidx<2 else 0.
            terms=0.
            if aidx<2:
                for ell in range(2):
                    terms -= deriv(C[bidx,ell]*gradchi[aidx],ell)
                for j in range(2):
                    terms -= deriv(C[j,bidx]*gradchi[aidx],j)
            for m in range(2):
                terms += deriv(C[bidx,aidx]*gradchi[m],m)
            P[aidx,bidx]=first+.5*terms
    P=.5*(P+np.swapaxes(P,0,1))
    pref=a**3/(2*kap*a**2)
    ELgrav=pref*P
    A_grav=float(np.mean(c*np.einsum("ij,ijxy->xy",e,ELgrav)))
    # Independent variation of the matter-shift term (no derivatives of gamma).
    gradQ=np.zeros((3,N,N))
    for i in range(2): gradQ[i]=deriv(Q,i)
    A_shift=float(np.mean(c*a*pd*np.einsum("ij,jxy,ixy->xy",e,gradchi,gradQ)))
    # Direct term control.
    A_direct=float(np.mean(c*.5*a*np.einsum("ij,ixy,jxy->xy",e,gradQ,gradQ)))
    return np.array([A_direct,A_shift,A_grav])

def run_case(p,q,label):
    sp=scalar_mode(float(np.linalg.norm(p))); sq=scalar_mode(float(np.linalg.norm(q)))
    e=pol(np.asarray(p)+np.asarray(q))
    times=(-2.4,-1.1,-.2,.6,1.7,2.6)
    rows=[]
    for t in times:
        independent=spatial_euler_lagrange(t,p,q,sp,sq,e)
        fourier=action_kernel(t,p,q,sp,sq,e)[:3]
        rows.append((t,independent,fourier))
    print("\n",label)
    for t,x,y in rows:
        rel=np.abs(x-y)/np.maximum(np.abs(y),1e-24)
        print("t=%.2f independent=%s Fourier=%s relative=%s"%(t,x,y,rel))
    return rows

class Stage218Tests(unittest.TestCase):
    def test_spatial_euler_lagrange_matches_fourier_action(self):
        for label,p,q in (
            ("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
            ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            rows=run_case(p,q,label)
            for t,x,y in rows:
                scale=np.maximum(np.abs(y),1e-24)
                err=np.abs(x-y)/scale
                self.assertLess(float(np.max(err)),2e-8)
    def test_direct_and_shift_controls_are_finite(self):
        p=np.array([2.,0.,0.]); q=np.array([0.,1.,0.])
        sp=scalar_mode(2.); sq=scalar_mode(1.)
        for t in (-2.,0.,2.):
            x=spatial_euler_lagrange(t,p,q,sp,sq,pol(p+q))
            self.assertTrue(np.isfinite(x).all())
            self.assertGreater(abs(x[0]),0.)
            self.assertGreater(abs(x[1]),0.)

if __name__=="__main__":
    unittest.main(verbosity=2)
