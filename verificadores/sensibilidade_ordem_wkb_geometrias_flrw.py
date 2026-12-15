#!/usr/bin/env python3
"""Sensitivity of common-Cauchy FLRW response to WKB2 vs WKB4 preparation."""
import numpy as np
import sympy as sp
from scipy.integrate import simpson, solve_ivp
import dados_cauchy_comuns_geometrias_flrw as base

ORDERS=("WKB2","WKB4")
SAMPLE_TIMES=(1.0,1.2,1.5,2.0)


def prepare(ks,order):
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
    if order=="WKB2":
        W, Wp=omega+w2,sp.diff(omega,eta)+sp.diff(w2,eta)
    elif order=="WKB4":
        W, Wp=omega+w2+w4,sp.diff(omega,eta)+sp.diff(w2,eta)+sp.diff(w4,eta)
    else:
        raise ValueError(order)
    funcs=[sp.lambdify((eta,k),z,modules="numpy",cse=True) for z in (W,Wp)]
    w,wp=[f(base.ETA0,ks) for f in funcs]
    if np.any(~np.isfinite(w)) or np.any(w<=0):
        raise AssertionError(f"{order}: nonpositive WKB frequency")
    v=1/np.sqrt(2*w)+0j
    vp=(-1j*w-wp/(2*w))*v
    # Same physical Cauchy data are then imposed in both geometries.
    phi=v.copy()
    phi_prime=vp-2.0*v
    return phi,phi_prime,float(np.min(w))


def solve(p,ks,phi,phi_p):
    a=base.ETA0**p
    v0=a*phi
    vp0=p*base.ETA0**(p-1)*phi+a*phi_p
    y0=np.concatenate((v0,vp0))
    nk=len(ks)
    def rhs(eta,y):
        pot=ks**2+base.MASS**2*eta**(2*p)-p*(p-1)/eta**2
        return np.concatenate((y[nk:],-pot*y[:nk]))
    sol=solve_ivp(rhs,(base.ETA0,base.ETA1),y0,method="DOP853",
                  rtol=2e-11,atol=2e-13,max_step=0.12/base.K_MAX,
                  dense_output=True)
    if not sol.success:
        raise AssertionError(sol.message)
    return sol


def state_delta(eta,ks,y,p,b,theta):
    exc=base.bogoliubov(y,ks,b,theta)
    r0,p0,_=base.exact_integrands(eta,ks,y,p)
    r1,p1,_=base.exact_integrands(eta,ks,exc,p)
    return np.array([simpson(r1-r0,x=ks),simpson(p1-p0,x=ks)])


def main():
    ks=np.linspace(0,base.K_MAX,int(round(base.K_MAX/base.DK))+1)
    results={}
    minfreq={}
    maxwr=0.0
    maxcons=0.0
    maxinit=0.0
    for order in ORDERS:
        phi,phi_p,minfreq[order]=prepare(ks,order)
        results[order]={}
        for p in base.P_VALUES:
            sol=solve(p,ks,phi,phi_p)
            nk=len(ks)
            y0=sol.sol(base.ETA0)
            v,vp=y0[:nk],y0[nk:]
            wr=v*np.conjugate(vp)-np.conjugate(v)*vp
            maxwr=max(maxwr,float(np.max(np.abs(wr-1j))))
            # Reconstruct physical data to check common Cauchy prescription.
            rec_phi=v/base.ETA0**p
            rec_phi_p=(vp-(p/base.ETA0)*v)/base.ETA0**p
            maxinit=max(maxinit,float(np.max(np.abs(rec_phi-phi))),
                        float(np.max(np.abs(rec_phi_p-phi_p))))
            for b,theta in base.STATES:
                vals=[]
                for eta in np.linspace(base.ETA0,base.ETA1,101):
                    y=sol.sol(eta)
                    exc=base.bogoliubov(y,ks,b,theta)
                    r0,p0,dr0=base.exact_integrands(eta,ks,y,p)
                    r1,p1,dr1=base.exact_integrands(eta,ks,exc,p)
                    dr=float(simpson(r1-r0,x=ks))
                    dp=float(simpson(p1-p0,x=ks))
                    drp=float(simpson(dr1-dr0,x=ks))
                    h=p/eta
                    residual=drp+3*h*(dr+dp)
                    scale=max(abs(drp),abs(3*h*(dr+dp)),1e-14)
                    maxcons=max(maxcons,abs(residual)/scale)
                    vals.append((dr,dp))
                results[order][(p,b,theta)]=np.asarray(vals)

    if maxwr>1e-8 or maxinit>2e-12 or maxcons>2e-8:
        raise AssertionError("Canonical normalization, common data or continuity failed")
    print("WKB preparation sensitivity: common data within each order across p=2,2.5")
    for order in ORDERS:
        print(f"{order}: minimum initial W={minfreq[order]:.9e}")
    print(f"max Wronskian error={maxwr:.3e}")
    print(f"max common-data reconstruction error={maxinit:.3e}")
    print(f"max analytic continuity residual={maxcons:.3e}")

    max_order_spread=0.0
    for b,theta in base.STATES:
        for p in base.P_VALUES:
            for eta in SAMPLE_TIMES:
                idx=round((eta-base.ETA0)/(base.ETA1-base.ETA0)*100)
                a=results["WKB2"][(p,b,theta)][idx]
                c=results["WKB4"][(p,b,theta)][idx]
                spread=float(np.max(np.abs(a-c)))
                max_order_spread=max(max_order_spread,spread)
                print(f"ORDER state=({b:.1f},{theta/np.pi:.2f}pi), p={p}, "
                      f"eta={eta:.1f}: max|WKB2-WKB4|={spread:.8e}")

    # Within each order, the two geometries must agree at eta=eta0.
    max_geometry_initial=0.0
    for order in ORDERS:
        for b,theta in base.STATES:
            x=results[order][(2.0,b,theta)][0]
            y=results[order][(2.5,b,theta)][0]
            max_geometry_initial=max(max_geometry_initial,float(np.max(np.abs(x-y))))
    if max_geometry_initial>2e-10:
        raise AssertionError("Initial stress mismatch across geometries")

    print(f"max initial geometry mismatch (within order)={max_geometry_initial:.3e}")
    print(f"max WKB-order response spread={max_order_spread:.8e}")
    print("PASS: WKB2/WKB4 preparation sensitivity, canonical normalization,")
    print("      common physical data per order, analytic continuity.")
    print("LIMIT: WKB2 and WKB4 are distinct finite-time states, not an error estimate")
    print("       for one identical state; neither is asserted exactly Hadamard.")


if __name__=="__main__":
    main()
