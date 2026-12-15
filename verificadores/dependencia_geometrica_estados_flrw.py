#!/usr/bin/env python3
"""Compare Bogoliubov state differences across FLRW expansion histories.

For each a(eta)=eta**p, the reference state is initialized with fourth-order
adiabatic WKB data at eta=1. State differences use exact stress integrands;
the common local subtraction cancels. Conservation is checked analytically
from the exact mode equation.
"""
import numpy as np
import sympy as sp
from scipy.integrate import simpson, solve_ivp

P_VALUES = (2.0, 2.5, 3.0)
MASS = 1.0
ETA0, ETA1 = 1.0, 2.0
K_MAX, DK, K_C = 20.0, 0.05, 2.0
STATES = tuple((b, theta) for b in (0.1, 0.3)
               for theta in (0.0, np.pi/2.0, np.pi))
SAMPLE_TIMES = (1.0, 1.2, 1.5, 2.0)


def make_wkb_functions(p_value):
    eta, k = sp.symbols("eta k", positive=True, real=True)
    a = eta**sp.Rational(str(p_value))
    omega = sp.sqrt(k**2 + MASS**2*a**2)
    w2 = (
        -sp.diff(a, eta, 2)/(2*a*omega)
        -sp.diff(omega, eta, 2)/(4*omega**2)
        + 3*sp.diff(omega, eta)**2/(8*omega**3)
    )
    w4 = (
        -w2**2/(2*omega)
        -sp.diff(w2, eta, 2)/(4*omega**2)
        + sp.diff(omega, eta, 2)*w2/(4*omega**3)
        + 3*sp.diff(omega, eta)*sp.diff(w2, eta)/(4*omega**3)
        - 3*sp.diff(omega, eta)**2*w2/(4*omega**4)
    )
    expressions = (omega, sp.diff(omega, eta), w2,
                   sp.diff(w2, eta), w4, sp.diff(w4, eta))
    return tuple(sp.lambdify((eta, k), expr, modules="numpy", cse=True)
                 for expr in expressions)


def solve_background(p):
    ks = np.linspace(0.0, K_MAX, int(round(K_MAX/DK))+1)
    omf, ompf, w2f, w2pf, w4f, w4pf = make_wkb_functions(p)
    om, omp = omf(ETA0, ks), ompf(ETA0, ks)
    w2, w2p = w2f(ETA0, ks), w2pf(ETA0, ks)
    w4, w4p = w4f(ETA0, ks), w4pf(ETA0, ks)
    w = om + w2 + w4
    wp = omp + w2p + w4p
    if np.any(~np.isfinite(w)) or np.any(w <= 0):
        raise AssertionError(f"Non-positive fourth-order WKB frequency for p={p}")
    v0 = 1.0/np.sqrt(2.0*w) + 0.0j
    vp0 = (-1j*w - wp/(2.0*w))*v0
    y0 = np.concatenate((v0, vp0))
    nk = len(ks)

    def rhs(eta, y):
        a2 = eta**(2*p)
        effective = ks**2 + MASS**2*a2 - p*(p-1)/eta**2
        return np.concatenate((y[nk:], -effective*y[:nk]))

    sol = solve_ivp(
        rhs, (ETA0, ETA1), y0, method="DOP853",
        rtol=2e-11, atol=2e-13, max_step=0.12/K_MAX,
        dense_output=True,
    )
    if not sol.success:
        raise AssertionError(f"Mode integration failed for p={p}: {sol.message}")
    return ks, sol


def bogoliubov(y, ks, amplitude, theta):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    beta = amplitude*np.exp(-(ks/K_C)**2)*np.exp(1j*theta)
    alpha = np.sqrt(1.0+np.abs(beta)**2)
    return np.concatenate((alpha*v+beta*np.conjugate(v),
                           alpha*vp+beta*np.conjugate(vp)))


def exact_rho_p_rhop(eta, ks, y, p):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    a = eta**p
    h = p/eta
    hp = -p/eta**2
    a2 = a*a
    omega2 = ks**2 + MASS**2*a2
    c = ks**2/3.0 + MASS**2*a2
    q = vp-h*v
    vpp = -(ks**2 + MASS**2*a2 - p*(p-1)/eta**2)*v
    qp = vpp-hp*v-h*vp
    core = np.abs(q)**2 + omega2*np.abs(v)**2
    pressure_core = np.abs(q)**2-c*np.abs(v)**2
    omega2p = 2.0*MASS**2*p*eta**(2*p-1)
    corep = (2.0*np.real(qp*np.conjugate(q))
             + omega2p*np.abs(v)**2
             + 2.0*omega2*np.real(vp*np.conjugate(v)))
    pref = ks**2/(4.0*np.pi**2*a**4)
    rho = pref*core
    pressure = pref*pressure_core
    rho_prime = pref*(corep-4.0*h*core)
    return rho, pressure, rho_prime


def integrated_difference(eta, ks, yref, p, b, theta):
    ystate = bogoliubov(yref, ks, b, theta)
    r0, p0, d0 = exact_rho_p_rhop(eta, ks, yref, p)
    r1, p1, d1 = exact_rho_p_rhop(eta, ks, ystate, p)
    return tuple(float(simpson(x1-x0, x=ks))
                 for x0, x1 in ((r0,r1),(p0,p1),(d0,d1)))


def analyze_background(p):
    ks, sol = solve_background(p)
    times = np.linspace(ETA0, ETA1, 101)
    results = {}
    max_w = 0.0
    max_cons = 0.0
    for b, theta in STATES:
        vals = []
        for eta in times:
            y = sol.sol(eta)
            nk = len(ks)
            v, vp = y[:nk], y[nk:]
            wr = v*np.conjugate(vp)-np.conjugate(v)*vp
            max_w = max(max_w, float(np.max(np.abs(wr-1j))))
            dr, dp, drp = integrated_difference(eta, ks, y, p, b, theta)
            h = p/eta
            residual = drp+3.0*h*(dr+dp)
            scale = max(abs(drp), abs(3.0*h*(dr+dp)), 1e-14)
            max_cons = max(max_cons, abs(residual)/scale)
            vals.append((dr,dp,drp))
        results[(b,theta)] = np.asarray(vals)
    return ks, sol, times, results, max_w, max_cons


def main():
    print("Geometry dependence of quantum-state differences")
    print(f"Background family: a(eta)=eta**p, p={P_VALUES}, m={MASS}")
    print(f"eta=[{ETA0},{ETA1}], K={K_MAX}, dk={DK}, kc={K_C}")
    print("Each background has its own fourth-order WKB reference state.")
    all_results = {}
    for p in P_VALUES:
        ks, sol, times, results, wr_error, cons_error = analyze_background(p)
        all_results[p] = (times, results)
        print(f"\np={p:.1f}: max Wronskian error={wr_error:.3e}, "
              f"max analytic conservation residual={cons_error:.3e}")
        if wr_error > 1e-8 or cons_error > 2e-8:
            raise AssertionError(f"Canonical or conservation test failed for p={p}")
        for target in SAMPLE_TIMES:
            i = int(np.argmin(np.abs(times-target)))
            print(f"  eta={times[i]:.2f}")
            for key in STATES:
                dr, dp, _ = results[key][i]
                print(f"    b={key[0]:.1f}, theta={key[1]/np.pi:.2f}pi: "
                      f"Delta_rho={dr:+.8e}, Delta_p={dp:+.8e}")

    # Verify that geometry changes the state response, not just roundoff.
    max_geometry_spread = 0.0
    for key in STATES:
        for target in (1.2, 1.5, 2.0):
            vals = []
            for p in P_VALUES:
                times, results = all_results[p]
                i = int(np.argmin(np.abs(times-target)))
                vals.append(results[key][i,0])
            spread = max(vals)-min(vals)
            max_geometry_spread = max(max_geometry_spread, abs(spread))
            print(f"GEOMETRY SPREAD state={key}, eta={target}: "
                  f"Delta_rho spread={spread:+.8e}")
    if max_geometry_spread < 1e-7:
        raise AssertionError("No resolved geometry dependence in tested cases")

    print("\nPASS: WKB positivity, canonical Wronskian, analytic conservation,")
    print("      and resolved dependence on the expansion history.")
    print("LIMIT: selected power-law FLRW backgrounds and finite-time WKB4 states;")
    print("       no unique state selection, renormalized absolute stress, or backreaction.")


if __name__ == "__main__":
    main()
