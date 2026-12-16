#!/usr/bin/env python3
"""Expand the local Fourier-Hill frequency domain at fixed narrow-band amplitudes."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.optimize import brentq

GAMMA=0.03
EPSILONS=np.linspace(0.7120757568125,0.7120758544625,5)
OMEGAS=np.linspace(0.6375,0.6395,101)
CENTER=0.63812485
TRUNCATIONS=(8,12,16)
SIGMA_BRACKET=(0.07,0.12)
RTOL=2.3e-13
ATOL=2.3e-14
DIRECT_TOL=2e-9
DET_TOL=2e-10


def hill_mu(eps,omega,N):
    a=4*(1-GAMMA**2)/(omega**2)
    Q=-2*eps/(omega**2)
    n=np.arange(-N,N+1)
    def selected(sigma):
        nu=1.0-1j*sigma
        H=np.diag((nu+2*n)**2).astype(complex)
        for j in range(2*N):
            H[j,j+1]=Q
            H[j+1,j]=Q
        vals=eigvals(H)
        return vals[int(np.argmin(np.abs(vals-a)))]
    def residual(s):
        val=selected(s)
        if abs(val.imag)>1e-7:
            raise ArithmeticError(f"non-real selected Hill eigenvalue: {val}")
        return float(val.real-a)
    sigma=brentq(residual,*SIGMA_BRACKET,xtol=5e-15,rtol=1e-14)
    return float(omega*sigma/2-GAMMA)


def direct_mu(eps,omega):
    period=2*np.pi/omega
    def lifted(t,v):
        M=v.reshape(2,2)
        A=np.array([[0.0,1.0],[-(1+eps*np.cos(omega*t)),-2*GAMMA]])
        return (A@M).reshape(4)
    sol=solve_ivp(lifted,(0,period),np.eye(2).reshape(4),method="DOP853",
                  rtol=RTOL,atol=ATOL,max_step=period/4000)
    if not sol.success:
        raise RuntimeError(sol.message)
    M=sol.y[:,-1].reshape(2,2)
    de=abs(float(np.linalg.det(M))-np.exp(-2*GAMMA*period))
    if de>DET_TOL:
        raise AssertionError(f"Liouville error {de:.3e}")
    rho=float(np.max(np.abs(np.linalg.eigvals(M))))
    return float(np.log(rho)/period),de


def main():
    rows=[]
    for eps in EPSILONS:
        vals=np.array([hill_mu(float(eps),float(w),12) for w in OMEGAS])
        mask=vals>0
        starts=np.where(mask & ~np.r_[False,mask[:-1]])[0]
        if len(starts)!=1 or mask[0] or mask[-1]:
            raise AssertionError(f"expanded frequency grid: expected one interior positive component, found {len(starts)}")
        left=brentq(lambda w:hill_mu(float(eps),w,12),OMEGAS[0],CENTER,
                    xtol=1e-14,rtol=1e-14)
        right=brentq(lambda w:hill_mu(float(eps),w,12),CENTER,OMEGAS[-1],
                     xtol=1e-14,rtol=1e-14)
        roots=[]
        for N in TRUNCATIONS:
            roots.extend([
                brentq(lambda w:hill_mu(float(eps),w,N),OMEGAS[0],CENTER,xtol=1e-14,rtol=1e-14),
                brentq(lambda w:hill_mu(float(eps),w,N),CENTER,OMEGAS[-1],xtol=1e-14,rtol=1e-14)
            ])
        spread=max(abs(x-y) for x,y in zip(roots[::2],roots[1::2])) if False else max(
            max(abs(roots[2*k]-left),abs(roots[2*k+1]-right)) for k in range(3))
        direct_l,det_l=direct_mu(float(eps),left)
        direct_r,det_r=direct_mu(float(eps),right)
        if max(abs(direct_l),abs(direct_r))>DIRECT_TOL:
            raise AssertionError("expanded neutral roots disagree with DOP853")
        rows.append((float(eps),left,right,right-left,int(mask.sum()),spread))
        print(f"ROW eps={eps:.13f}; components={len(starts)}; positive_grid={mask.sum()}; "
              f"left={left:.15f}; right={right:.15f}; width={right-left:.12e}; "
              f"trunc_spread={spread:.3e}; direct_mu=({direct_l:+.3e},{direct_r:+.3e}); "
              f"det_max={max(det_l,det_r):.3e}")
    widths=[r[3] for r in rows]
    if any(b<=a for a,b in zip(widths,widths[1:])):
        raise AssertionError("window width not increasing over sampled amplitudes")
    print(f"SUMMARY frequency_domain=[{OMEGAS[0]:.7f},{OMEGAS[-1]:.7f}], "
          f"span={OMEGAS[-1]-OMEGAS[0]:.7f}, grid={len(OMEGAS)}, "
          f"amplitudes={len(EPSILONS)}, width_range=({min(widths):.12e},{max(widths):.12e})")
    print("OK: expanded local frequency domain retains one positive component per sampled amplitude.")
    print("LIMIT: finite expanded rectangle and antiperiodic branch only; no global exclusion of other branches.")


if __name__=="__main__":
    main()
