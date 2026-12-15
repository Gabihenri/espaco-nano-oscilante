#!/usr/bin/env python3
"""Sixth-order adiabatic WKB recursion and UV comparison with WKB4."""
import numpy as np
import sympy as sp
from scipy.integrate import simpson

ETA,K,M=sp.symbols("eta k m", positive=True, real=True)
LAM=sp.symbols("lam", real=True)
A=ETA**2
OMEGA=sp.sqrt(K**2+M**2*A**2)
A2=sp.diff(A,ETA,2)/A

W2=(-A2/(2*OMEGA)-sp.diff(OMEGA,ETA,2)/(4*OMEGA**2)
    +3*sp.diff(OMEGA,ETA)**2/(8*OMEGA**3))
W4=(-W2**2/(2*OMEGA)
    -sp.diff(W2,ETA,2)/(4*OMEGA**2)
    +sp.diff(OMEGA,ETA,2)*W2/(4*OMEGA**3)
    +3*sp.diff(OMEGA,ETA)*sp.diff(W2,ETA)/(4*OMEGA**3)
    -3*sp.diff(OMEGA,ETA)**2*W2/(4*OMEGA**4))

# Scale each conformal-time derivative by lambda. A''/A is order two.
Wbase=OMEGA+LAM**2*W2+LAM**4*W4
D1= LAM*sp.diff(OMEGA,ETA)+LAM**3*sp.diff(W2,ETA)+LAM**5*sp.diff(W4,ETA)
D2= LAM**2*sp.diff(OMEGA,ETA,2)+LAM**4*sp.diff(W2,ETA,2)+LAM**6*sp.diff(W4,ETA,2)
Rbase=(Wbase**2-(OMEGA**2-LAM**2*A2)
       +D2/(2*Wbase)-sp.Rational(3,4)*D1**2/Wbase**2)
c6=sp.expand(sp.series(Rbase,LAM,0,7).removeO()).coeff(LAM,6)
W6=sp.factor(-c6/(2*OMEGA))
W6=sp.cancel(W6)

W4tot=OMEGA+W2+W4
W6tot=OMEGA+W2+W4+W6
def build_funcs(expr):
    return [sp.lambdify((ETA,K,M),q,modules="numpy",cse=True)
            for q in (expr,sp.diff(expr,ETA))]

F4=build_funcs(W4tot)
F6=build_funcs(W6tot)
KVAL=np.geomspace(8.0,2048.0,257)
FIT_MIN=64.0

def mode(funcs,ks):
    w,wp=[np.asarray(f(1.0,ks,1.0),dtype=float) for f in funcs]
    if np.any(~np.isfinite(w)) or np.any(w<=0):
        raise AssertionError("WKB frequency nonpositive/nonfinite")
    v=1/np.sqrt(2*w)+0j
    vp=(-1j*w-wp/(2*w))*v
    return v,vp,w

def wronskian(x,xp,y,yp):
    return x*yp-xp*y

def main():
    # Verify the formal Riccati recursion cancels adiabatic orders 0,2,4,6.
    Wformal=OMEGA+LAM**2*W2+LAM**4*W4+LAM**6*W6
    Dformal=(LAM*sp.diff(OMEGA,ETA)+LAM**3*sp.diff(W2,ETA)
             +LAM**5*sp.diff(W4,ETA)+LAM**7*sp.diff(W6,ETA))
    DDformal=(LAM**2*sp.diff(OMEGA,ETA,2)+LAM**4*sp.diff(W2,ETA,2)
              +LAM**6*sp.diff(W4,ETA,2)+LAM**8*sp.diff(W6,ETA,2))
    R=(Wformal**2-(OMEGA**2-LAM**2*A2)
       +DDformal/(2*Wformal)-sp.Rational(3,4)*Dformal**2/Wformal**2)
    coeffs=[sp.simplify(sp.expand(sp.series(R,LAM,0,8).removeO()).coeff(LAM,n))
            for n in (0,2,4,6)]
    if any(q!=0 for q in coeffs):
        raise AssertionError("WKB recurrence does not cancel orders 0,2,4,6")

    v4,vp4,w4=mode(F4,KVAL)
    v6,vp6,w6=mode(F6,KVAL)
    alpha=wronskian(v6,vp6,np.conjugate(v4),np.conjugate(vp4))/1j
    beta=wronskian(v4,vp4,v6,vp6)/1j
    norm=np.max(np.abs(np.abs(alpha)**2-np.abs(beta)**2-1))
    wr4=np.max(np.abs(wronskian(v4,vp4,np.conjugate(v4),np.conjugate(vp4))-1j))
    wr6=np.max(np.abs(wronskian(v6,vp6,np.conjugate(v6),np.conjugate(vp6))-1j))
    if max(norm,wr4,wr6)>2e-8:
        raise AssertionError("Bogoliubov normalization failure")

    mask=KVAL>=FIT_MIN
    slope,_=np.polyfit(np.log(KVAL[mask]),np.log(np.abs(beta[mask])),1)
    integrand=KVAL**3*np.abs(beta)**2
    cuts=[]
    for cut in (32,64,128,256,512,1024,2048):
        mm=KVAL<=cut
        cuts.append((cut,float(simpson(integrand[mm],x=KVAL[mm]))))
    print("WKB6 recurrence: coefficients at adiabatic orders 0,2,4,6 vanish exactly")
    print(f"minimum WKB4 frequency={np.min(w4):.12e}")
    print(f"minimum WKB6 frequency={np.min(w6):.12e}")
    print(f"max Bogoliubov identity error={norm:.3e}")
    print(f"Wronskian errors WKB4={wr4:.3e}, WKB6={wr6:.3e}")
    print(f"UV fitted |beta_4,6| ~ k^{slope:.6f} for k>={FIT_MIN:g}")
    for cut,val in cuts:
        print(f"K={cut:4d}: I(K)={val:.12e}")
    if slope>=-2.5:
        raise AssertionError("UV excitation integral not supported as convergent")
    print("PASS: WKB6 symbolic recursion, canonical normalization, UV energy test.")
    print("LIMIT: finite-order WKB6 is not thereby an exact Hadamard state.")

if __name__=="__main__":
    main()
