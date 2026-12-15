#!/usr/bin/env python3
"""Uniform phase average of stress differences for Hadamard Gaussian states."""
import numpy as np
from scipy.integrate import solve_ivp, simpson
from estados_hadamard_excitados_flrw import MASS, KC, background

KMAX, DK = 16.0, 0.025
TIMES = (1.0, 1.2, 1.5, 2.0)
AMPLITUDES = (0.01, 0.04, 0.1, 0.3)
N_PHASES = 8


def evolve_modes():
    ks=np.linspace(0.0,KMAX,int(round(KMAX/DK))+1)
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


def evaluate(eta,ks,v,vp,b):
    a,ap,app=background(eta)
    h=ap/a
    hp=app/a-h*h
    q=vp-h*v
    f=np.exp(-(ks/KC)**2)
    om=ks**2+MASS**2*a*a
    c=ks**2/3+MASS**2*a*a
    pref=ks**2/(4*np.pi**2*a**4)
    weight=2*b*b*f*f*pref
    # Exact uniform phase average: all interference terms integrate to zero.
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
    # Independent discrete average of exact Bogoliubov-transformed modes.
    phases=2*np.pi*np.arange(N_PHASES)/N_PHASES
    vals=[]
    for theta in phases:
        beta=b*f*np.exp(1j*theta)
        alpha=np.sqrt(1+np.abs(beta)**2)
        ve=alpha*v+beta*np.conjugate(v)
        qe=alpha*q+beta*np.conjugate(q)
        dr= pref*((np.abs(qe)**2+om*np.abs(ve)**2)-core)
        dp= pref*((np.abs(qe)**2-c*np.abs(ve)**2)-pcore)
        vals.append((simpson(dr,x=ks),simpson(dp,x=ks)))
    discrete=np.mean(np.asarray(vals),axis=0)
    discrepancy=max(abs(discrete[0]-rho),abs(discrete[1]-pressure))
    return rho,pressure,rhop,residual/scale,discrepancy


def main():
    ks,sol=evolve_modes()
    max_wr=0.0
    max_cons=0.0
    max_phase=0.0
    for eta in TIMES:
        y=sol.sol(eta)
        v,vp=y[:len(ks)],y[len(ks):]
        wr=v*np.conjugate(vp)-np.conjugate(v)*vp
        max_wr=max(max_wr,float(np.max(np.abs(wr-1j))))
        for b in AMPLITUDES:
            rho,p,rhop,cons,phaseerr=evaluate(eta,ks,v,vp,b)
            max_cons=max(max_cons,cons)
            max_phase=max(max_phase,phaseerr)
            print(f"eta={eta:.1f}, b={b:.2f}: "
                  f"phase_avg_Drho={rho:+.10e}, "
                  f"phase_avg_Dp={p:+.10e}, "
                  f"w={p/rho:+.8f}, "
                  f"continuity={cons:.3e}, "
                  f"8-phase discrepancy={phaseerr:.3e}")
    print(f"Maximum reference Wronskian error: {max_wr:.3e}")
    print(f"Maximum phase-averaged continuity residual: {max_cons:.3e}")
    print(f"Maximum analytic-vs-8-phase average discrepancy: {max_phase:.3e}")
    if max_wr>2e-8:
        raise AssertionError("Hadamard reference Wronskian failed")
    if max_cons>2e-8:
        raise AssertionError("Phase-averaged conservation failed")
    if max_phase>2e-11:
        raise AssertionError("Discrete phase average disagrees with analytic average")
    print("PASS: exact phase average, discrete phase quadrature, Wronskian, conservation.")
    print("LIMIT: finite momentum cutoff/quadrature; prescribed FLRW; no backreaction.")


if __name__=="__main__":
    main()
