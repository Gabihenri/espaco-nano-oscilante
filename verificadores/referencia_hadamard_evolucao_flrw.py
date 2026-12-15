#!/usr/bin/env python3
"""Construct a Hadamard reference by smooth FLRW evolution and compare finite WKB data."""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import expit

ETA, K, MASS = sp.symbols("eta k m", positive=True, real=True)

# WKB recurrence on the eta>=1 branch, where a(eta)=eta**2 exactly.
A = ETA**2
OMEGA = sp.sqrt(K**2 + MASS**2*A**2)
OMEGA_P = sp.diff(OMEGA, ETA)
OMEGA_PP = sp.diff(OMEGA, ETA, 2)
C2 = sp.diff(A, ETA, 2)/A + OMEGA_PP/(2*OMEGA) - 3*OMEGA_P**2/(4*OMEGA**2)
W2 = -C2/(2*OMEGA)
W2P, W2PP = sp.diff(W2, ETA), sp.diff(W2, ETA, 2)
C4 = (W2**2 + W2PP/(2*OMEGA) - OMEGA_PP*W2/(2*OMEGA**2)
      - 3*OMEGA_P*W2P/(2*OMEGA**2)
      + 3*OMEGA_P**2*W2/(2*OMEGA**3))
W4 = -C4/(2*OMEGA)
W4P, W4PP = sp.diff(W4, ETA), sp.diff(W4, ETA, 2)
C6 = (2*W2*W4 + W4PP/(2*OMEGA) - W2PP*W2/(2*OMEGA**2)
      + OMEGA_PP*(W2**2/OMEGA**3-W4/OMEGA**2)/2
      - sp.Rational(3,4)*((W2P**2+2*OMEGA_P*W4P)/OMEGA**2
      - 4*OMEGA_P*W2P*W2/OMEGA**3
      + OMEGA_P**2*(3*W2**2/OMEGA**4-2*W4/OMEGA**3)))
W6 = -C6/(2*OMEGA)
WKB4, WKB6 = OMEGA+W2+W4, OMEGA+W2+W4+W6

def compile_w(expr):
    return [sp.lambdify((ETA,K,MASS),q,"numpy",cse=True)
            for q in (expr,sp.diff(expr,ETA))]

F4, F6 = compile_w(WKB4), compile_w(WKB6)
KS = np.geomspace(8.0, 2048.0, 257)
KMAX = float(KS[-1])

def wkb_data(funcs):
    w, wp = (np.asarray(f(1.0,KS,1.0),dtype=float) for f in funcs)
    if np.any(w<=0) or np.any(~np.isfinite(w)):
        raise AssertionError("nonpositive WKB frequency")
    v = 1/np.sqrt(2*w)+0j
    vp = (-1j*w-wp/(2*w))*v
    return v,vp

def background(eta):
    if eta <= 0.5:
        return 1.0, 0.0
    if eta >= 1.0:
        return eta**2, 2.0/eta**2
    t=eta-0.5
    L=-1.0/t+1.0/(1.0-t)
    s=float(expit(L))
    Lp=1.0/t**2+1.0/(1.0-t)**2
    Lpp=-2.0/t**3+2.0/(1.0-t)**3
    sp1=s*(1.0-s)*Lp
    sp2=s*(1.0-s)*((1.0-2.0*s)*Lp**2+Lpp)
    a=1.0+s*(eta**2-1.0)
    app=sp2*(eta**2-1.0)+4.0*eta*sp1+2.0*s
    return a,app/a

def rhs(eta,y):
    n=KS.size
    v=y[:n]
    vp=y[n:]
    a,curvature=background(eta)
    om2=KS**2+a*a-curvature
    return np.concatenate((vp,-om2*v))

def wronskian(v,vp,u,up):
    return v*up-vp*u

def main():
    # Exact Minkowski positive-frequency data in the static past eta<=1/2.
    omega0=np.sqrt(KS**2+1.0)
    v0=1/np.sqrt(2*omega0)+0j
    vp0=-1j*omega0*v0
    y0=np.concatenate((v0,vp0))
    sol=solve_ivp(rhs,(0.5,1.0),y0,method="DOP853",rtol=2e-11,
                  atol=2e-13,max_step=np.pi/(16*KMAX),dense_output=False)
    if not sol.success:
        raise RuntimeError(sol.message)
    vr, vpr=sol.y[:KS.size,-1],sol.y[KS.size:,-1]
    wr_ref=np.max(np.abs(wronskian(vr,vpr,np.conjugate(vr),
                                   np.conjugate(vpr))-1j))
    v4,vp4=wkb_data(F4)
    v6,vp6=wkb_data(F6)
    # ref = alpha * wkb + beta * wkb*, so beta = W[wkb,ref]/i.
    beta4=wronskian(v4,vp4,vr,vpr)/1j
    beta6=wronskian(v6,vp6,vr,vpr)/1j
    alpha4=wronskian(vr,vpr,np.conjugate(v4),np.conjugate(vp4))/1j
    alpha6=wronskian(vr,vpr,np.conjugate(v6),np.conjugate(vp6))/1j
    err4=np.max(np.abs(np.abs(alpha4)**2-np.abs(beta4)**2-1))
    err6=np.max(np.abs(np.abs(alpha6)**2-np.abs(beta6)**2-1))
    if max(wr_ref,err4,err6)>2e-7:
        raise AssertionError("reference Wronskian or Bogoliubov normalization failed")
    for name,beta in (("WKB4 vs Hadamard reference",beta4),
                      ("WKB6 vs Hadamard reference",beta6)):
        mask=(KS>=64)&(np.abs(beta)>1e-14)
        slope,intercept=np.polyfit(np.log(KS[mask]),np.log(np.abs(beta[mask])),1)
        print(f"{name}: fitted beta ~ k^{slope:.6f}, k>=64")
        print(f"{name}: beta(k=2048)={abs(beta[-1]):.12e}")
    print(f"reference Wronskian error={wr_ref:.3e}")
    print(f"WKB4 Bogoliubov identity error={err4:.3e}")
    print(f"WKB6 Bogoliubov identity error={err6:.3e}")
    print(f"ODE evaluations={sol.nfev}; max_step={np.pi/(16*KMAX):.6e}")
    print("PASS: smooth static-past Hadamard reference evolved to eta=1.")
    print("LIMIT: fitted finite-band powers are diagnostics, not a microlocal proof.")
if __name__=="__main__":
    main()
