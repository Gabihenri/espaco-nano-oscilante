#!/usr/bin/env python3
"""Characteristic-scale scan of phase-averaged Hadamard stress differences."""
import numpy as np
from scipy.integrate import solve_ivp, simpson
from estados_hadamard_excitados_flrw import MASS, background

KCS=(0.5,1.0,2.0,4.0,8.0)
TIMES=(1.2,1.5,2.0)
AMPLITUDE=0.1
KMAX=32.0
DK=0.025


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


def observables(eta,ks,v,vp,kc):
    a,ap,app=background(eta)
    h=ap/a
    hp=app/a-h*h
    q=vp-h*v
    f=np.exp(-(ks/kc)**2)
    om=ks**2+MASS**2*a*a
    c=ks**2/3+MASS**2*a*a
    pref=ks**2/(4*np.pi**2*a**4)
    weight=2*AMPLITUDE**2*f*f*pref
    core=np.abs(q)**2+om*np.abs(v)**2
    pcore=np.abs(q)**2-c*np.abs(v)**2
    rho=simpson(weight*core,x=ks)
    pressure=simpson(weight*pcore,x=ks)
    vpp=-(ks**2+MASS**2*a*a-app/a)*v
    qp=vpp-hp*v-h*vp
    corep=(2*np.real(qp*np.conjugate(q))
           +2*MASS**2*a*ap*np.abs(v)**2
           +2*om*np.real(vp*np.conjugate(v)))
    rhop=simpson(weight*(corep-4*h*core),x=ks)
    residual=rhop+3*h*(rho+pressure)
    scale=max(abs(rhop),abs(3*h*(rho+pressure)),1e-30)
    return rho,pressure,abs(residual)/scale


def main():
    ks,sol=evolve(KMAX,DK)
    max_wr=0.0
    max_cons=0.0
    results={}
    for eta in TIMES:
        y=sol.sol(eta)
        v,vp=y[:len(ks)],y[len(ks):]
        wr=v*np.conjugate(vp)-np.conjugate(v)*vp
        max_wr=max(max_wr,float(np.max(np.abs(wr-1j))))
        for kc in KCS:
            rho,p,cons=observables(eta,ks,v,vp,kc)
            max_cons=max(max_cons,cons)
            results[(eta,kc)]=(rho,p)
            print(f"eta={eta:.1f}, kc={kc:.1f}: "
                  f"Delta_rho={rho:+.10e}, Delta_p={p:+.10e}, "
                  f"w={p/rho:+.8f}, continuity={cons:.3e}")
    # Independent cutoff and momentum-grid checks for every scale and time.
    k24,s24=evolve(24.0,DK)
    max_cut=0.0
    for eta in TIMES:
        y=sol.sol(eta); v,vp=y[:len(ks)],y[len(ks):]
        y2=s24.sol(eta); v2,vp2=y2[:len(k24)],y2[len(k24):]
        for kc in KCS:
            base=results[(eta,kc)]
            alt=observables(eta,k24,v2,vp2,kc)[:2]
            for x,z in zip(base,alt):
                max_cut=max(max_cut,abs(x-z)/max(abs(x),1e-14))
    kcoarse,scoarse=evolve(KMAX,0.05)
    max_grid=0.0
    for eta in TIMES:
        y=sol.sol(eta); v,vp=y[:len(ks)],y[len(ks):]
        yc=scoarse.sol(eta); vc,vpc=yc[:len(kcoarse)],yc[len(kcoarse):]
        for kc in KCS:
            base=results[(eta,kc)]
            alt=observables(eta,kcoarse,vc,vpc,kc)[:2]
            for x,z in zip(base,alt):
                max_grid=max(max_grid,abs(x-z)/max(abs(x),1e-14))
    print(f"Maximum reference Wronskian error: {max_wr:.3e}")
    print(f"Maximum phase-averaged continuity residual: {max_cons:.3e}")
    print(f"Maximum relative cutoff difference K=24 -> 32: {max_cut:.3e}")
    print(f"Maximum relative grid difference dk=.05 -> .025: {max_grid:.3e}")
    if max_wr>2e-8 or max_cons>2e-8:
        raise AssertionError("Wronskian or conservation failed")
    if max_cut>2e-5:
        raise AssertionError(f"UV cutoff convergence failed: {max_cut:.3e}")
    if max_grid>2e-3:
        raise AssertionError(f"Momentum grid convergence failed: {max_grid:.3e}")
    print("PASS: scale scan, Wronskian, analytic conservation, cutoff and grid checks.")
    print("LIMIT: prescribed FLRW, finite numerical quadrature, no backreaction.")


if __name__=="__main__":
    main()
