#!/usr/bin/env python3
"""UV Bogoliubov comparison between finite-time WKB2 and WKB4 states."""
import numpy as np
import sympy as sp
from scipy.integrate import simpson

ETA0=1.0
K_VALUES=np.geomspace(8.0,2048.0,257)
FIT_MIN=64.0


def wkb(order,ks):
    eta,k=sp.symbols("eta k",positive=True,real=True)
    a=eta**2
    omega=sp.sqrt(k**2+a**2)
    w2=(-sp.diff(a,eta,2)/(2*a*omega)
        -sp.diff(omega,eta,2)/(4*omega**2)
        +3*sp.diff(omega,eta)**2/(8*omega**3))
    w4=(-w2**2/(2*omega)
        -sp.diff(w2,eta,2)/(4*omega**2)
        +sp.diff(omega,eta,2)*w2/(4*omega**3)
        +3*sp.diff(omega,eta)*sp.diff(w2,eta)/(4*omega**3)
        -3*sp.diff(omega,eta)**2*w2/(4*omega**4))
    if order==2:
        W,Wp=omega+w2,sp.diff(omega,eta)+sp.diff(w2,eta)
    else:
        W,Wp=omega+w2+w4,sp.diff(omega,eta)+sp.diff(w2,eta)+sp.diff(w4,eta)
    funcs=[sp.lambdify((eta,k),z,modules="numpy",cse=True) for z in (W,Wp)]
    w,wp=[np.asarray(f(ETA0,ks),dtype=float) for f in funcs]
    if np.any(w<=0) or np.any(~np.isfinite(w)):
        raise AssertionError("Nonpositive or nonfinite WKB frequency")
    v=1/np.sqrt(2*w)+0j
    vp=(-1j*w-wp/(2*w))*v
    return v,vp,w


def wronskian(x,xp,y,yp):
    return x*yp-xp*y


def main():
    v2,vp2,w2=wkb(2,K_VALUES)
    v4,vp4,w4=wkb(4,K_VALUES)
    # v4 = alpha*v2 + beta*v2*, with W[v2,v2*]=i.
    beta=wronskian(v2,vp2,v4,vp4)/1j
    alpha=wronskian(v4,vp4,np.conjugate(v2),np.conjugate(vp2))/1j
    norm_error=np.max(np.abs(np.abs(alpha)**2-np.abs(beta)**2-1))
    wr2=np.max(np.abs(wronskian(v2,vp2,np.conjugate(v2),np.conjugate(vp2))-1j))
    wr4=np.max(np.abs(wronskian(v4,vp4,np.conjugate(v4),np.conjugate(vp4))-1j))
    if max(norm_error,wr2,wr4)>2e-8:
        raise AssertionError("Bogoliubov normalization failed")

    mask=K_VALUES>=FIT_MIN
    slope,intercept=np.polyfit(np.log(K_VALUES[mask]),np.log(np.abs(beta[mask])),1)
    # UV excitation integral in 3+1 dimensions, proportional to int k^3 |beta|^2 dk.
    integrand=K_VALUES**3*np.abs(beta)**2
    cumulative=simpson(integrand,x=K_VALUES)
    cut_integrals=[]
    for cut in (32,64,128,256,512,1024,2048):
        m=K_VALUES<=cut
        cut_integrals.append((cut,float(simpson(integrand[m],x=K_VALUES[m]))))
    print(f"max Bogoliubov identity error={norm_error:.3e}")
    print(f"WKB2 Wronskian error={wr2:.3e}; WKB4={wr4:.3e}")
    print(f"UV fitted beta power law |beta| ~ k^{slope:.6f} (fit k>={FIT_MIN:g})")
    print("cutoff, integral int k^3 |beta|^2 dk (arbitrary common normalization)")
    for cut,value in cut_integrals:
        print(f"K={cut:4d}: {value:.12e}")
    print(f"integral to K=2048={cumulative:.12e}")
    if slope>=-2.5:
        raise AssertionError("Observed UV decay does not support finite excitation-energy integral")
    # A finite power-law energy integral does not establish Hadamard regularity.
    print("PASS: canonical Bogoliubov decomposition and finite UV excitation-energy test.")
    print("LIMIT: finite-order WKB states are not thereby proven Hadamard;")
    print("       this comparison is asymptotic/numerical over a finite k window.")


if __name__=="__main__":
    main()
