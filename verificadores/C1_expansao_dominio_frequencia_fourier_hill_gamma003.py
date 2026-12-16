#!/usr/bin/env python3
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
GAMMA=0.03
EPSILONS=np.linspace(0.7120757568125,0.7120758544625,5)
OMEGAS=np.linspace(0.6375,0.6395,101)
RTOL=2.3e-13
ATOL=2.3e-14
DET_TOL=2e-10
def monodromy(eps,omega):
    period=2*np.pi/omega
    def lifted(t,v):
        M=v.reshape(2,2)
        A=np.array([[0.,1.],[-(1+eps*np.cos(omega*t)),-2*GAMMA]])
        return (A@M).reshape(4)
    sol=solve_ivp(lifted,(0.,period),np.eye(2).reshape(4),method="DOP853",rtol=RTOL,atol=ATOL,max_step=period/4000)
    if not sol.success: raise RuntimeError(sol.message)
    M=sol.y[:,-1].reshape(2,2)
    de=abs(float(np.linalg.det(M))-np.exp(-2*GAMMA*period))
    if de>DET_TOL: raise AssertionError(f"Liouville error {de:.3e}")
    rho=float(np.max(np.abs(np.linalg.eigvals(M))))
    return float(np.log(rho)/period),de
def components(mask): return int(np.sum(mask & ~np.r_[False,mask[:-1]]))
def main():
    widths=[]
    for eps in EPSILONS:
        vals=[]; dets=[]
        for om in OMEGAS:
            mu,de=monodromy(float(eps),float(om)); vals.append(mu); dets.append(de)
        vals=np.asarray(vals); pos=vals>0
        starts=np.where(pos & ~np.r_[False,pos[:-1]])[0]
        ncomp=components(pos)
        if ncomp!=1 or pos[0] or pos[-1]:
            raise AssertionError(f"expected one interior component, got {ncomp}; edge_mu=({vals[0]:+.4e},{vals[-1]:+.4e})")
        i0=int(starts[0]); i1=int(np.where(pos)[0][-1])
        left=brentq(lambda w:monodromy(float(eps),w)[0],float(OMEGAS[i0-1]),float(OMEGAS[i0]),xtol=1e-14,rtol=1e-14)
        right=brentq(lambda w:monodromy(float(eps),w)[0],float(OMEGAS[i1]),float(OMEGAS[i1+1]),xtol=1e-14,rtol=1e-14)
        ml,dl=monodromy(float(eps),left); mr,dr=monodromy(float(eps),right)
        if max(abs(ml),abs(mr))>2e-9: raise AssertionError("neutral-root residual too large")
        width=right-left; widths.append(width)
        print(f"ROW eps={eps:.13f}; components={ncomp}; positive_points={pos.sum()}; left={left:.15f}; right={right:.15f}; width={width:.12e}; peak_grid={vals.max():.12e}; max_det={max(dets):.3e}; neutral_residual={max(abs(ml),abs(mr)):.3e}")
    if any(b<=a for a,b in zip(widths,widths[1:])): raise AssertionError("width not increasing")
    print(f"SUMMARY omega=[{OMEGAS[0]:.7f},{OMEGAS[-1]:.7f}], grid={len(OMEGAS)}, amplitudes={len(EPSILONS)}, widths=({min(widths):.12e},{max(widths):.12e})")
    print("OK: expanded frequency scan verified by direct damped monodromy.")
    print("LIMIT: finite grid and fixed amplitude interval; not a global Floquet-branch classification.")
if __name__=="__main__": main()
