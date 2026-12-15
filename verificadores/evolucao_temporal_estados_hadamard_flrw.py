#!/usr/bin/env python3
"""Time evolution of stress differences for Hadamard Gaussian states in FLRW."""
import numpy as np
from scipy.integrate import solve_ivp
from estados_hadamard_excitados_flrw import (
    MASS, ETA0, KC, AMPLITUDES, PHASES, background, stress_difference
)

ETA_START, ETA_END = 0.5, 2.0
KMAX, DK = 12.0, 0.025
SAMPLE_TIMES = np.linspace(1.0, 2.0, 41)


def evolve(kmax=KMAX, dk=DK, step_factor=0.08):
    n = int(round(kmax/dk))
    ks = np.linspace(0.0, kmax, n+1)
    omega0 = np.sqrt(ks**2+MASS**2)
    v0 = 1.0/np.sqrt(2.0*omega0)+0.0j
    vp0 = -1j*omega0*v0
    nk = len(ks)

    def rhs(eta, y):
        v, vp = y[:nk], y[nk:]
        a, _, app = background(eta)
        freq2 = ks**2+MASS**2*a*a-app/a
        return np.concatenate((vp,-freq2*v))

    sol=solve_ivp(rhs,(ETA_START,ETA_END),np.concatenate((v0,vp0)),
                  method="DOP853",rtol=2e-12,atol=2e-14,
                  max_step=step_factor/kmax,dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return ks,sol.sol


def evaluate(kmax,dk,step_factor):
    ks,solution=evolve(kmax,dk,step_factor)
    result={}
    worst_wr=0.0
    for eta in SAMPLE_TIMES:
        y=solution(float(eta))
        v,vp=y[:len(ks)],y[len(ks):]
        wr=v*np.conjugate(vp)-np.conjugate(v)*vp
        worst_wr=max(worst_wr,float(np.max(np.abs(wr-1j))))
        for b in AMPLITUDES:
            for phase in PHASES:
                vals=stress_difference(float(eta),ks,v,vp,b,phase)
                rho,p,rhop,_,normerr=vals
                a,ap,_=background(float(eta))
                h=ap/a
                residual=rhop+3*h*(rho+p)
                scale=max(abs(rhop),abs(3*h*(rho+p)),1e-14)
                result[(float(eta),b,phase)]=(rho,p,abs(residual)/scale,normerr)
    return result,worst_wr


def main():
    print("Hadamard Gaussian states: temporal evolution on prescribed smooth FLRW")
    print("m=1, a(eta)=eta^2 for eta>=1, eta in [1,2], kc=2")
    fine,wf=evaluate(12.0,0.025,0.08)
    refined,wr=evaluate(12.0,0.025,0.02)
    coarse,_=evaluate(12.0,0.05,0.08)

    worst_cons=max(x[2] for x in fine.values())
    worst_norm=max(x[3] for x in fine.values())
    max_step_abs=0.0
    max_grid_abs=0.0
    signal_scale=max(max(abs(x[idx]) for x in fine.values())
                     for idx in (0,1))
    for key,val in fine.items():
        for idx in (0,1):
            max_step_abs=max(max_step_abs,abs(val[idx]-refined[key][idx]))
            max_grid_abs=max(max_grid_abs,abs(val[idx]-coarse[key][idx]))
    max_stepdiff=max_step_abs/signal_scale
    max_griddiff=max_grid_abs/signal_scale

    # Representative trajectory b=.1, theta=0.
    print("Representative trajectory b=0.1, theta=0:")
    for eta in (1.0,1.2,1.5,2.0):
        rho,p,cons,norm=fine[(eta,0.1,0.0)]
        print(f"eta={eta:.1f}: Delta_rho={rho:+.10e}, Delta_p={p:+.10e}, "
              f"continuity={cons:.3e}, norm={norm:.3e}")

    print(f"Maximum analytic continuity residual: {worst_cons:.3e}")
    print(f"Maximum excited-state Wronskian/Bogoliubov error: {worst_norm:.3e}")
    print(f"Reference Wronskian fine/refined: {wf:.3e}/{wr:.3e}")
    print(f"Maximum absolute change under max_step refinement: {max_step_abs:.3e}")
    print(f"Maximum absolute change under dk refinement: {max_grid_abs:.3e}")
    print(f"Changes normalized by global signal scale {signal_scale:.3e}: "
          f"ODE={max_stepdiff:.3e}, grid={max_griddiff:.3e}")

    if max(wf,wr,worst_norm)>2e-8:
        raise AssertionError("Wronskian or canonical normalization failed")
    if worst_cons>2e-8:
        raise AssertionError("Analytic conservation failed")
    if max_stepdiff>2e-7:
        raise AssertionError(f"ODE step convergence failed: {max_stepdiff:.3e}")
    if max_griddiff>2e-3:
        raise AssertionError(f"Momentum-grid convergence failed: {max_griddiff:.3e}")
    print("PASS: Hadamard-state normalization, analytic conservation,")
    print("      temporal evolution, ODE and momentum-grid convergence.")
    print("LIMIT: fixed background; state differences only; no semiclassical backreaction.")


if __name__=="__main__":
    main()
