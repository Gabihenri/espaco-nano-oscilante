#!/usr/bin/env python3
"""Evolve identical physical Cauchy data in two prescribed flat-FLRW metrics.

The common initial field modes phi_k and phi'_k are obtained from a finite-time
fourth-order WKB reference in the p=2 background at eta=1. They are then
mapped to v=a*phi in each geometry. The same Bogoliubov transformation is
applied to both backgrounds. This is a controlled common-state comparison,
not a claim that the finite-time WKB4 state is exactly Hadamard.
"""
import numpy as np
import sympy as sp
from scipy.integrate import simpson, solve_ivp

P_VALUES = (2.0, 2.5)
REFERENCE_P = 2.0
MASS = 1.0
ETA0, ETA1 = 1.0, 2.0
K_MAX, DK, K_C = 20.0, 0.05, 2.0
STATES = tuple((b, theta) for b in (0.1, 0.3)
               for theta in (0.0, np.pi/2.0, np.pi))
SAMPLE_TIMES = (1.0, 1.2, 1.5, 2.0)


def reference_wkb4(ks):
    eta, k = sp.symbols("eta k", positive=True, real=True)
    p = sp.Rational(2)
    a = eta**p
    omega = sp.sqrt(k**2 + MASS**2*a**2)
    w2 = (
        -sp.diff(a, eta, 2)/(2*a*omega)
        - sp.diff(omega, eta, 2)/(4*omega**2)
        + 3*sp.diff(omega, eta)**2/(8*omega**3)
    )
    w4 = (
        -w2**2/(2*omega)
        -sp.diff(w2, eta, 2)/(4*omega**2)
        + sp.diff(omega, eta, 2)*w2/(4*omega**3)
        + 3*sp.diff(omega, eta)*sp.diff(w2, eta)/(4*omega**3)
        - 3*sp.diff(omega, eta)**2*w2/(4*omega**4)
    )
    funcs = [sp.lambdify((eta,k), expr, modules="numpy", cse=True)
             for expr in (omega, sp.diff(omega,eta), w2,
                          sp.diff(w2,eta), w4, sp.diff(w4,eta))]
    om, omp, w2v, w2p, w4v, w4p = [fn(ETA0,ks) for fn in funcs]
    w = om+w2v+w4v
    wp = omp+w2p+w4p
    if np.any(~np.isfinite(w)) or np.any(w <= 0):
        raise AssertionError("Reference WKB4 frequency is not positive")
    v = 1/np.sqrt(2*w)+0j
    vp = (-1j*w-wp/(2*w))*v
    # At a(1)=1 and H_ref=2, these are the common physical field data.
    phi = v.copy()
    phi_prime = vp-2.0*v
    return phi, phi_prime


def solve_geometry(p, ks, phi0, phi_prime0):
    a0 = ETA0**p
    h0 = p/ETA0
    v0 = a0*phi0
    vp0 = p*ETA0**(p-1)*phi0+a0*phi_prime0
    y0 = np.concatenate((v0,vp0))
    nk = len(ks)

    def rhs(eta,y):
        a2 = eta**(2*p)
        potential = ks**2+MASS**2*a2-p*(p-1)/eta**2
        return np.concatenate((y[nk:],-potential*y[:nk]))

    sol=solve_ivp(rhs,(ETA0,ETA1),y0,method="DOP853",
                  rtol=2e-11,atol=2e-13,max_step=0.12/K_MAX,
                  dense_output=True)
    if not sol.success:
        raise AssertionError(f"Mode integration failed p={p}: {sol.message}")
    return sol


def bogoliubov(y,ks,b,theta):
    nk=len(ks)
    v,vp=y[:nk],y[nk:]
    beta=b*np.exp(-(ks/K_C)**2)*np.exp(1j*theta)
    alpha=np.sqrt(1+np.abs(beta)**2)
    return np.concatenate((alpha*v+beta*np.conjugate(v),
                           alpha*vp+beta*np.conjugate(vp)))


def exact_integrands(eta,ks,y,p):
    nk=len(ks)
    v,vp=y[:nk],y[nk:]
    a=eta**p
    h=p/eta
    hp=-p/eta**2
    a2=a*a
    om2=ks**2+MASS**2*a2
    c=ks**2/3+MASS**2*a2
    q=vp-h*v
    vpp=-(ks**2+MASS**2*a2-p*(p-1)/eta**2)*v
    qp=vpp-hp*v-h*vp
    core=np.abs(q)**2+om2*np.abs(v)**2
    pcore=np.abs(q)**2-c*np.abs(v)**2
    om2p=2*MASS**2*p*eta**(2*p-1)
    corep=(2*np.real(qp*np.conjugate(q))+om2p*np.abs(v)**2
           +2*om2*np.real(vp*np.conjugate(v)))
    pref=ks**2/(4*np.pi**2*a**4)
    return pref*core,pref*pcore,pref*(corep-4*h*core)


def integrated_delta(eta,ks,y,p,b,theta):
    excited=bogoliubov(y,ks,b,theta)
    r0,p0,d0=exact_integrands(eta,ks,y,p)
    r1,p1,d1=exact_integrands(eta,ks,excited,p)
    return tuple(float(simpson(x1-x0,x=ks))
                 for x0,x1 in ((r0,r1),(p0,p1),(d0,d1)))


def physical_initial_data(ks,sol,p):
    y=sol.sol(ETA0)
    nk=len(ks)
    v,vp=y[:nk],y[nk:]
    a=ETA0**p
    h=p/ETA0
    return v/a,(vp-h*v)/a


def main():
    ks=np.linspace(0,K_MAX,int(round(K_MAX/DK))+1)
    phi0,phi_prime0=reference_wkb4(ks)
    solutions={p:solve_geometry(p,ks,phi0,phi_prime0) for p in P_VALUES}

    # Verify that both metrics start from identical physical field Cauchy data.
    initial_errors=[]
    wronskian_errors=[]
    for p,sol in solutions.items():
        phi,phi_prime=physical_initial_data(ks,sol,p)
        initial_errors.extend((np.max(np.abs(phi-phi0)),
                               np.max(np.abs(phi_prime-phi_prime0))))
        y=sol.sol(ETA0)
        v,vp=y[:len(ks)],y[len(ks):]
        wr=v*np.conjugate(vp)-np.conjugate(v)*vp
        wronskian_errors.append(float(np.max(np.abs(wr-1j))))
    max_initial=float(max(initial_errors))
    max_wronskian=float(max(wronskian_errors))
    if max_initial>2e-12 or max_wronskian>1e-8:
        raise AssertionError("Common Cauchy data or canonical Wronskian failed")

    times=np.linspace(ETA0,ETA1,101)
    all_results={}
    max_conservation=0.0
    for p,sol in solutions.items():
        results={}
        for b,theta in STATES:
            vals=[]
            for eta in times:
                y=sol.sol(eta)
                dr,dp,drp=integrated_delta(eta,ks,y,p,b,theta)
                h=p/eta
                residual=drp+3*h*(dr+dp)
                scale=max(abs(drp),abs(3*h*(dr+dp)),1e-14)
                max_conservation=max(max_conservation,abs(residual)/scale)
                vals.append((dr,dp,drp))
            results[(b,theta)]=np.asarray(vals)
        all_results[p]=results

    if max_conservation>2e-8:
        raise AssertionError("Analytic continuity residual exceeded tolerance")

    # Identical physical data imply identical state-difference stress at eta0.
    max_initial_delta=0.0
    for key in STATES:
        values=[all_results[p][key][0,:2] for p in P_VALUES]
        max_initial_delta=max(max_initial_delta,
                              float(np.max(np.abs(values[0]-values[1]))))
    if max_initial_delta>2e-10:
        raise AssertionError("Initial stress differences do not match")

    print("Common physical Cauchy data across prescribed FLRW geometries")
    print(f"p={P_VALUES}, common reference state from p={REFERENCE_P}, "
          f"eta0={ETA0}, K={K_MAX}, dk={DK}")
    print(f"max initial-data reconstruction error={max_initial:.3e}")
    print(f"max Wronskian error={max_wronskian:.3e}")
    print(f"max analytic conservation residual={max_conservation:.3e}")
    print(f"max initial Delta(rho,p) mismatch={max_initial_delta:.3e}")

    for target in SAMPLE_TIMES:
        i=int(np.argmin(np.abs(times-target)))
        print(f"\neta={times[i]:.2f}")
        for key in STATES:
            pieces=[]
            for p in P_VALUES:
                dr,dp,_=all_results[p][key][i]
                pieces.append(f"p={p}: dRho={dr:+.8e}, dP={dp:+.8e}")
            print(f"state b={key[0]:.1f}, theta={key[1]/np.pi:.2f}pi | "
                  +" | ".join(pieces))

    max_spread=0.0
    for key in STATES:
        for target in (1.2,1.5,2.0):
            i=int(np.argmin(np.abs(times-target)))
            spread=all_results[P_VALUES[0]][key][i,0]-all_results[P_VALUES[1]][key][i,0]
            max_spread=max(max_spread,abs(float(spread)))
            print(f"GEOMETRY RESPONSE state={key}, eta={target}: "
                  f"Delta_rho(p=2)-Delta_rho(p=2.5)={spread:+.8e}")
    if max_spread<1e-7:
        raise AssertionError("No resolved geometry-dependent response")

    print("\nPASS: shared physical Cauchy data, canonical normalization,")
    print("      analytic conservation, common initial stress, geometry response.")
    print("LIMIT: finite-time WKB4 reference and finite momentum cutoff;")
    print("       no exact Hadamard proof, semiclassical backreaction, or nano action.")


if __name__=="__main__":
    main()
