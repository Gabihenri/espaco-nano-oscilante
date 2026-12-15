#!/usr/bin/env python3
"""Test the ultraviolet radiation-like asymptotics of phase-averaged excitations."""
import numpy as np
from scipy.integrate import solve_ivp, simpson
from estados_hadamard_excitados_flrw import MASS, background

KCS=(4.0,8.0,12.0)
TIMES=(1.2,2.0)
B=0.1
KMAX=72.0
DK=0.05


def evolve(kmax,dk):
    ks=np.linspace(0.0,kmax,int(round(kmax/dk))+1)
    nk=len(ks)
    w0=np.sqrt(ks**2+MASS**2)
    v0=1/np.sqrt(2*w0)+0j
    vp0=-1j*w0*v0
    def rhs(eta,y):
        v,vp=y[:nk],y[nk:]
        a,_,app=background(eta)
        return np.concatenate((vp,-(ks**2+MASS**2*a*a-app/a)*v))
    sol=solve_ivp(rhs,(0.5,2.0),np.concatenate((v0,vp0)),
        method="DOP853",rtol=2e-12,atol=2e-14,
        max_step=0.005,dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return ks,sol


def stress(eta,ks,v,vp,kc):
    a,ap,app=background(eta)
    h=ap/a
    q=vp-h*v
    f2=np.exp(-2*(ks/kc)**2)
    omega2=ks**2+MASS**2*a*a
    c=ks**2/3+MASS**2*a*a
    pref=ks**2/(4*np.pi**2*a**4)
    weight=2*B**2*f2*pref
    rho=simpson(weight*(np.abs(q)**2+omega2*np.abs(v)**2),x=ks)
    pressure=simpson(weight*(np.abs(q)**2-c*np.abs(v)**2),x=ks)
    uv_rho=B**2*kc**4/(16*np.pi**2*a**4)
    return rho,pressure,uv_rho


def main():
    ks,sol=evolve(KMAX,DK)
    coarse_k,coarse_sol=evolve(KMAX,0.1)
    cut_k,cut_sol=evolve(60.0,DK)
    max_wr=0.0
    max_cut=0.0
    max_grid=0.0
    for eta in TIMES:
        y=sol.sol(eta); v,vp=y[:len(ks)],y[len(ks):]
        wr=v*np.conjugate(vp)-np.conjugate(v)*vp
        max_wr=max(max_wr,float(np.max(np.abs(wr-1j))))
        yc=coarse_sol.sol(eta); vc,vpc=yc[:len(coarse_k)],yc[len(coarse_k):]
        yt=cut_sol.sol(eta); vt,vpt=yt[:len(cut_k)],yt[len(cut_k):]
        for kc in KCS:
            rho,p,uv=stress(eta,ks,v,vp,kc)
            rc,pc,_=stress(eta,coarse_k,vc,vpc,kc)
            rt,pt,_=stress(eta,cut_k,vt,vpt,kc)
            griderr=max(abs(rho-rc)/abs(rho),abs(p-pc)/max(abs(p),1e-30))
            cuterr=max(abs(rho-rt)/abs(rho),abs(p-pt)/max(abs(p),1e-30))
            max_grid=max(max_grid,griderr)
            max_cut=max(max_cut,cutterr if False else cuterr)
            print(f"eta={eta:.1f}, kc={kc:.1f}: "
                  f"rho={rho:.10e}, p={p:.10e}, w={p/rho:.8f}, "
                  f"rho/UV={rho/uv:.8f}, UV_pressure_ratio={p/rho:.8f}, "
                  f"grid={griderr:.3e}, cutoff={cuterr:.3e}")
    print(f"Maximum Wronskian error: {max_wr:.3e}")
    print(f"Maximum grid difference dk=.1 -> .05: {max_grid:.3e}")
    print(f"Maximum cutoff difference K=60 -> 72: {max_cut:.3e}")
    if max_wr>2e-8:
        raise AssertionError("Wronskian failed")
    if max_grid>3e-3:
        raise AssertionError(f"Momentum-grid convergence failed: {max_grid:.3e}")
    if max_cut>2e-5:
        raise AssertionError(f"UV cutoff convergence failed: {max_cut:.3e}")
    # The largest-kc response must be closer to the UV radiation limit than kc=4.
    for eta in TIMES:
        y=sol.sol(eta); v,vp=y[:len(ks)],y[len(ks):]
        ratios=[stress(eta,ks,v,vp,kc)[1]/stress(eta,ks,v,vp,kc)[0] for kc in KCS]
        if abs(ratios[-1]-1/3)>=abs(ratios[0]-1/3):
            raise AssertionError("Large-kc pressure ratio did not approach radiation value")
    print("PASS: UV scaling diagnostic, Wronskian, cutoff and grid convergence.")
    print("LIMIT: asymptotic estimate only; prescribed FLRW; no backreaction.")


if __name__=="__main__":
    main()
