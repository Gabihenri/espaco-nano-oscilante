#!/usr/bin/env python3
"""Mode-resolved rho/p and conservation check for a massive minimal scalar.

The numerical test evolves exact mode solutions and reports the absolute
conservation defect of the raw fourth-order WKB kernels relative to the
unsubtracted exact-mode scale. It does not claim those raw kernels are
adiabatically re-expanded counterterms.
It does NOT claim a completed, IR-safe, renormalized stress tensor.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

ETA = sp.symbols("eta", positive=True)
K, MASS = sp.symbols("k m", positive=True)
A = ETA**2
H = sp.diff(A, ETA) / A
OMEGA = sp.sqrt(K**2 + MASS**2 * A**2)
W2 = (-sp.diff(A, ETA, 2) / (2*A*OMEGA)
      - sp.diff(OMEGA, ETA, 2) / (4*OMEGA**2)
      + 3*sp.diff(OMEGA, ETA)**2 / (8*OMEGA**3))
W4 = (-W2**2/(2*OMEGA)
      - sp.diff(W2, ETA, 2)/(4*OMEGA**2)
      + sp.diff(OMEGA, ETA, 2)*W2/(4*OMEGA**3)
      + 3*sp.diff(OMEGA, ETA)*sp.diff(W2, ETA)/(4*OMEGA**3)
      - 3*sp.diff(OMEGA, ETA)**2*W2/(4*OMEGA**4))
W = OMEGA + W2 + W4
W_FUN = sp.lambdify((ETA, K, MASS), W, "numpy")
WP_FUN = sp.lambdify((ETA, K, MASS), sp.diff(W, ETA), "numpy")

def kernels(eta, kval, mass, v, vp):
    a = eta**2
    h = 2.0/eta
    q = vp - h*v
    x = kval**2 + mass**2*a**2
    pref = kval**2/(4*np.pi**2*a**4)
    rho = pref*(abs(q)**2 + x*abs(v)**2)
    pressure = pref*(abs(q)**2 - (kval**2/3.0 + mass**2*a**2)*abs(v)**2)
    return float(rho), float(pressure)

def wkb_kernels(eta, kval, mass):
    a = eta**2
    h = 2.0/eta
    w = float(W_FUN(eta, kval, mass))
    wp = float(WP_FUN(eta, kval, mass))
    if not np.isfinite(w) or w <= 0:
        raise AssertionError(f"Nonpositive WKB frequency at k={kval}, eta={eta}")
    abs_v2 = 1.0/(2.0*w)
    abs_q2 = (w*w + (wp/(2.0*w) + h)**2)*abs_v2
    x = kval**2 + mass**2*a**2
    pref = kval**2/(4*np.pi**2*a**4)
    return (pref*(abs_q2+x*abs_v2),
            pref*(abs_q2-(kval**2/3.0+mass**2*a**2)*abs_v2))

def run_mode(kval):
    mass = 1.0
    eta0, eta1 = 0.8, 1.2
    grid = np.linspace(eta0, eta1, 1601)
    w0 = float(W_FUN(eta0, kval, mass))
    wp0 = float(WP_FUN(eta0, kval, mass))
    v0 = 1.0/np.sqrt(2.0*w0)
    vp0 = (-1j*w0-wp0/(2.0*w0))*v0

    def rhs(eta, y):
        v, vp = y
        a = eta**2
        potential = kval**2 + mass**2*a**2 - 2.0/(eta**2)
        return (vp, -potential*v)

    sol = solve_ivp(rhs, (eta0, eta1), np.array([v0, vp0], dtype=complex),
                    t_eval=grid, method="DOP853", rtol=1e-11, atol=1e-13)
    if not sol.success:
        raise AssertionError(sol.message)

    rho, pressure, rho_sub, pressure_sub = [], [], [], []
    for eta, v, vp in zip(grid, sol.y[0], sol.y[1]):
        re, pe = kernels(eta, kval, mass, v, vp)
        rw, pw = wkb_kernels(eta, kval, mass)
        rho.append(re); pressure.append(pe)
        rho_sub.append(re-rw); pressure_sub.append(pe-pw)

    rho = np.asarray(rho); pressure = np.asarray(pressure)
    rho_sub = np.asarray(rho_sub); pressure_sub = np.asarray(pressure_sub)
    hgrid = 2.0/grid
    exact_derivative = np.gradient(rho, grid, edge_order=2)
    sub_derivative = np.gradient(rho_sub, grid, edge_order=2)
    exact_res = exact_derivative + 3*hgrid*(rho+pressure)
    sub_res = sub_derivative + 3*hgrid*(rho_sub+pressure_sub)
    exact_scale = np.max(np.abs(exact_derivative)+3*hgrid*np.abs(rho+pressure))
    exact_rel = np.max(np.abs(exact_res))/max(exact_scale, 1e-30)
    sub_abs_rel = np.max(np.abs(sub_res))/max(exact_scale, 1e-30)
    return exact_rel, sub_abs_rel

def symbolic_identity():
    # q'= -H q - (k^2+m^2 a^2)v; derive E'-H E+3H P=0
    h, kval, mass, aa = sp.symbols("H k m a", positive=True)
    qr, qi, vr, vi = sp.symbols("qr qi vr vi", real=True)
    x = kval**2 + mass**2*aa**2
    q2, v2 = qr**2+qi**2, vr**2+vi**2
    # E'= -2H|q|² + 2H(k²+2m²a²)|v|² from the mode equation.
    eprime = -2*h*q2 + 2*h*(kval**2+2*mass**2*aa**2)*v2
    E = q2+x*v2
    P = q2-(kval**2/3+mass**2*aa**2)*v2
    return sp.simplify(eprime-h*E+3*h*P)

def main():
    assert symbolic_identity() == 0
    print("Symbolic mode conservation identity: exactly zero.")
    print("Background: a(eta)=eta^2, m=1; eta in [0.8,1.2].")
    print("k       exact conservation defect    raw WKB subtraction defect / exact scale")
    for kval in (8.0, 16.0, 32.0):
        exact_rel, sub_abs_rel = run_mode(kval)
        print(f"{kval:4.0f}    {exact_rel:.6e}                 {sub_abs_rel:.6e}")
        if not np.isfinite(exact_rel+sub_abs_rel):
            raise AssertionError("Non-finite conservation diagnostic")
        if exact_rel > 2e-5:
            raise AssertionError("Exact mode conservation test exceeded tolerance")
    print("PASS: spectral kernels, exact-mode conservation, and finite raw WKB-kernel diagnostics.")
    print("NOTE: finite k sampling and a truncated WKB kernel are not a full renormalization.")

if __name__ == "__main__":
    main()
