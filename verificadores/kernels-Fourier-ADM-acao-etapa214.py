#!/usr/bin/env python3
"""Etapa 214: reconstrução explícita dos kernels de Fourier ADM e ação."""
import runpy, unittest, math
import numpy as np
from scipy.interpolate import CubicSpline

B=runpy.run_path("verificadores/comparacao-ADM-acao-etapa212.py")
bg=B["bg"]; scalar_mode=B["scalar_mode"]; geom_source=B["geom_source"]
action_coeffs=B["action_coeffs"]; pol=B["plus_polarization"]
kap=B["kap"]

def signed_modes(p,q,sp,sq,t):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    out=[]
    for v,sol in ((p,sp),(q,sq)):
        amp,adot=sol(t)
        alpha=kap*pd/(2*H)*amp
        rhs=-kap*a*a/(2*H)*(pd*adot+Vp*amp+2*V*alpha)
        chi=-rhs/float(v@v)
        for sign in (1.,-1.):
            w=sign*np.asarray(v,dtype=float)
            out.append((w,amp/2,alpha/2,chi/2))
    return out

def geometry_kernel(t,p,q,sp,sq,e):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    modes=signed_modes(p,q,sp,sq,t)
    k=np.asarray(p)+np.asarray(q)
    I=np.eye(3,dtype=complex)
    JL=np.zeros((3,3),complex); JB=np.zeros_like(JL); JM=np.zeros_like(JL)
    for r,Qr,ar,cr in modes:
        beta=1j*r*cr/a**2
        Er=np.outer(r,r)*cr-a*a*H*ar*I
        Xr=np.outer(r,r)*cr/a**2-H*ar*I
        for s,Qs,ass,cs in modes:
            if np.linalg.norm(r+s-k)>1e-9: continue
            betas=1j*s*cs/a**2
            Es=np.outer(s,s)*cs-a*a*H*ass*I
            Xs=np.outer(s,s)*cs/a**2-H*ass*I
            for i in range(3):
                for j in range(3):
                    JL[i,j]+=np.dot(beta,1j*s)*Es[i,j]
                    JL[i,j]+=Er[i,:] @ (1j*s[j]*betas)
                    JL[i,j]+=Er[:,j] @ (1j*s[i]*betas)
            JB+=a*a*(2*Xr@Xs-np.trace(Xr)*Xs+H*ar*Xs)
            JM+=-kap*np.outer(r,s)*Qr*Qs
    return np.array([4/a**2*np.real(np.einsum("ij,ij->",e,Z))
                     for Z in (JL,JB,JM)])

def action_kernel(t,p,q,sp,sq,e):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    modes=signed_modes(p,q,sp,sq,t)
    k=np.asarray(p)+np.asarray(q)
    gamma_modes=[(k,e/2),(-k,e/2)]
    Ad=0j; Ash=0j; Ag=0j; Bv=0j
    for g,G in gamma_modes:
        for v,Qv,av,chv in modes:
            for w,Qw,aw,chw in modes:
                if np.linalg.norm(g+v+w)>1e-9: continue
                gv=np.outer(v,w)
                Ad+=(a/2)*np.einsum("ij,i,j",G,1j*v*Qv,1j*w*Qw)
                Ash+=a*pd*np.einsum("ij,j,i",G,1j*v*chv,1j*w*Qw)
        for v,Qv,av,chv in modes:
            R=(-G@np.outer(v,v)
               -.5*(np.outer(g,G@v)+np.outer(g,G.T@v)-np.dot(g,v)*G))*chv/a**2
            for r,Qr,ar,chr in modes:
                if np.linalg.norm(g+v+r)>1e-9: continue
                Ag+=a**3/(2*kap)*(4*H*ar*np.trace(R))
        for r,Qr,ar,chr in modes:
            Sr=np.outer(r,r)*chr/a**2
            T=G/2
            for v,Qv,av,chv in modes:
                if np.linalg.norm(g+v+r)>1e-9: continue
                R=(-G@np.outer(v,v)
                   -.5*(np.outer(g,G@v)+np.outer(g,G.T@v)-np.dot(g,v)*G))*chv/a**2
                Ag+=a**3/(2*kap)*(2*np.trace(Sr@R)-2*np.trace(Sr)*np.trace(R))
                Sv=np.outer(v,v)*chv/a**2
                Bv+=a**3/(2*kap)*(-2*ar*np.trace(T@Sv))
    return np.real(np.array([Ad,Ash,Ag,Bv]))

def grid_extrinsic_source(t,p,q,sp,sq,e):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Q,Qd,alpha,chi=B["scalar_fields"](t,p,q,sp,sq)
    N=B["N"]; d=B["d"]
    X=np.zeros((3,3,N,N))
    for i in range(3):
        for j in range(3):
            hess=d(d(chi,j),i) if i<2 and j<2 else np.zeros_like(Q)
            X[i,j]=-hess/a**2-H*alpha*(1. if i==j else 0.)
    trX=np.einsum("iixy->xy",X)
    Z=np.zeros_like(X)
    for i in range(3):
        for j in range(3):
            for m in range(3):
                Z[i,j]+=2*X[i,m]*X[m,j]
            Z[i,j]-=trX*X[i,j]
            Z[i,j]+=H*alpha*X[i,j]
            Z[i,j]*=a*a
    kout=p+q
    coeff=np.fft.fft2(np.einsum("ij,ijxy->xy",e,Z))[int(kout[0])%N,int(kout[1])%N]/(N*N)
    return 4/a**2*np.real(coeff)

def x_mode_error(t,p,q,sp,sq):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Q,Qd,alpha,chi=B["scalar_fields"](t,p,q,sp,sq)
    N=B["N"]; d=B["d"]
    X=np.zeros((3,3,N,N))
    for i in range(3):
        for j in range(3):
            hess=d(d(chi,j),i) if i<2 and j<2 else np.zeros_like(Q)
            X[i,j]=-hess/a**2-H*alpha*(1. if i==j else 0.)
    modes=signed_modes(p,q,sp,sq,t)
    errs=[]
    for r,Qr,ar,cr in modes:
        actual=np.empty((3,3),complex)
        for i in range(3):
            for j in range(3):
                actual[i,j]=np.fft.fft2(X[i,j])[int(r[0])%N,int(r[1])%N]/(N*N)
        expected=np.outer(r,r)*cr/a**2-H*ar*np.eye(3)
        errs.append(np.max(np.abs(actual-expected)))
    return max(errs)

def audit(p,q,dt=.02):
    sp=scalar_mode(np.linalg.norm(p)); sq=scalar_mode(np.linalg.norm(q))
    e=pol(p+q); ts=np.arange(-3,3+dt/2,dt)
    gk=[]; ak=[]; gr=[]; ar=[]
    for t in ts:
        gk.append(geometry_kernel(t,p,q,sp,sq,e))
        ak.append(action_kernel(t,p,q,sp,sq,e))
        gr.append(geom_source(t,p,q,sp,sq,e))
        ar.append(action_coeffs(t,p,q,sp,sq,e))
    gk=np.asarray(gk); ak=np.asarray(ak); gr=np.asarray(gr); ar=np.asarray(ar)
    geom_kernel_error=np.max(np.abs(gk-gr),axis=0)/np.maximum(np.max(np.abs(gr),axis=0),1e-30)
    gridB=np.array([grid_extrinsic_source(t,p,q,sp,sq,e) for t in ts])
    gridB_error=float(np.max(np.abs(gk[:,1]-gridB))/max(np.max(np.abs(gridB)),1e-30))
    action_kernel_error=np.max(np.abs(ak-ar),axis=0)/np.maximum(np.max(np.abs(ar),axis=0),1e-30)
    aa=np.array([bg(t)[2] for t in ts])
    src_k=8*kap/aa**3*(ak[:,0]+ak[:,1]+ak[:,2]-CubicSpline(ts,ak[:,3]).derivative()(ts))
    src_real=8*kap/aa**3*(ar[:,0]+ar[:,1]+ar[:,2]-CubicSpline(ts,ar[:,3]).derivative()(ts))
    geom_k=gk.sum(axis=1); geom_real=gr.sum(axis=1)
    mismatch=np.max(np.abs(geom_k-src_k))/max(np.max(np.abs(src_k)),1e-30)
    return {"geom_kernel_error_by_block":geom_kernel_error.tolist(),
            "action_kernel_error_by_block":action_kernel_error.tolist(),
            "grid_B_error":gridB_error,
            "x_mode_error":float(max(x_mode_error(t,p,q,sp,sq) for t in ts)),
            "kernel_total_mismatch":float(mismatch),
            "realspace_total_mismatch":float(np.max(np.abs(geom_real-src_real))/max(np.max(np.abs(src_real)),1e-30))}

class Stage214Tests(unittest.TestCase):
    def test_fourier_kernels_reproduce_real_space_blocks(self):
        for label,p,q in (
            ("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
            ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=audit(p,q,.02)
            print(label,r)
            self.assertLess(r["grid_B_error"],2e-8)
            self.assertLess(r["geom_kernel_error_by_block"][0],2e-8)
            self.assertLess(r["geom_kernel_error_by_block"][2],2e-8)
            self.assertLess(max(r["action_kernel_error_by_block"]),2e-8)
            self.assertLess(abs(r["kernel_total_mismatch"]-r["realspace_total_mismatch"]),2e-8)
            limit=0.011 if label=="90deg" else 0.0065
            self.assertLess(r["kernel_total_mismatch"],limit)

if __name__=="__main__":
    unittest.main(verbosity=2)
