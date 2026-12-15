#!/usr/bin/env python3
"""Grid, cutoff and ODE-tolerance convergence for common-Cauchy FLRW response."""
import numpy as np
from scipy.integrate import simpson, solve_ivp
import dados_cauchy_comuns_geometrias_flrw as base

CASES = (
    ("baseline",20.0,0.05,2e-11,2e-13),
    ("higher_cutoff",30.0,0.05,2e-11,2e-13),
    ("finer_grid",20.0,0.025,2e-11,2e-13),
    ("looser_ode",20.0,0.05,2e-9,2e-11),
)
SAMPLE_TIMES=(1.2,1.5,2.0)


def solve(p,ks,phi,phi_p,rtol,atol,kmax):
    a0=base.ETA0**p
    v0=a0*phi
    vp0=p*base.ETA0**(p-1)*phi+a0*phi_p
    y0=np.concatenate((v0,vp0))
    nk=len(ks)
    def rhs(eta,y):
        pot=ks**2+base.MASS**2*eta**(2*p)-p*(p-1)/eta**2
        return np.concatenate((y[nk:],-pot*y[:nk]))
    sol=solve_ivp(rhs,(base.ETA0,base.ETA1),y0,method="DOP853",
                  rtol=rtol,atol=atol,max_step=0.12/kmax,dense_output=True)
    if not sol.success:
        raise AssertionError(sol.message)
    return sol


def integrate_delta(eta,ks,y,p,b,theta):
    excited=base.bogoliubov(y,ks,b,theta)
    r0,p0,_=base.exact_integrands(eta,ks,y,p)
    r1,p1,_=base.exact_integrands(eta,ks,excited,p)
    return np.array([simpson(r1-r0,x=ks),simpson(p1-p0,x=ks)])


def run_case(case):
    name,kmax,dk,rtol,atol=case
    ks=np.linspace(0,kmax,int(round(kmax/dk))+1)
    phi,phi_p=base.reference_wkb4(ks)
    output={}
    wr_error=0.0
    for p in base.P_VALUES:
        sol=solve(p,ks,phi,phi_p,rtol,atol,kmax)
        y0=sol.sol(base.ETA0)
        nk=len(ks)
        v,vp=y0[:nk],y0[nk:]
        wr=v*np.conjugate(vp)-np.conjugate(v)*vp
        wr_error=max(wr_error,float(np.max(np.abs(wr-1j))))
        for b,theta in base.STATES:
            for eta in SAMPLE_TIMES:
                output[(p,b,theta,eta)]=integrate_delta(eta,ks,sol.sol(eta),p,b,theta)
    return output,wr_error


def main():
    results={}
    for case in CASES:
        name=case[0]
        results[name],wr=run_case(case)
        print(f"CASE {name}: max Wronskian error={wr:.3e}")
        if wr>1e-8:
            raise AssertionError(f"Wronskian failure in {name}")

    reference=results["baseline"]
    for name in ("higher_cutoff","finer_grid","looser_ode"):
        max_abs=0.0
        max_rel=0.0
        worst=None
        for key,ref in reference.items():
            val=results[name][key]
            diff=np.abs(val-ref)
            scale=np.maximum(np.abs(ref),1e-10)
            rel=diff/scale
            if float(np.max(diff))>max_abs:
                max_abs=float(np.max(diff))
                worst=key
            max_rel=max(max_rel,float(np.max(rel)))
        print(f"COMPARE baseline vs {name}: max_abs={max_abs:.6e}, "
              f"max_rel={max_rel:.6e}, worst={worst}")
        # Absolute criterion avoids misleading relative errors near zero crossings.
        if max_abs>2e-6:
            raise AssertionError(f"Convergence difference too large: {name}")

    print("PASS: cutoff, momentum-grid and ODE-tolerance robustness.")
    print("LIMIT: WKB4 preparation fixed; this is not an adiabatic-order comparison.")


if __name__=="__main__":
    main()
