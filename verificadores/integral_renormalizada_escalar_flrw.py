#!/usr/bin/env python3
"""Finite-time adiabatic subtraction for a massive scalar in FLRW.

Background: a(eta)=eta**2, m=1, eta0=1 -> eta*=1.2.
Initial state: fourth-order WKB data at eta0.
The code integrates exact mode equations and subtracts the explicitly
re-expanded adiabatic kernels of orders 0, 2, and 4.

This is a controlled numerical example, not a universal cosmological result.
"""
import numpy as np
import sympy as sp
from scipy.integrate import simpson, solve_ivp

ETA, K = sp.symbols("eta k", positive=True, real=True)
A_BG = ETA**2
OMEGA = sp.sqrt(K**2 + A_BG**2)
W2 = (
    -sp.diff(A_BG, ETA, 2) / (2 * A_BG * OMEGA)
    - sp.diff(OMEGA, ETA, 2) / (4 * OMEGA**2)
    + 3 * sp.diff(OMEGA, ETA)**2 / (8 * OMEGA**3)
)
W4 = (
    -W2**2 / (2 * OMEGA)
    - sp.diff(W2, ETA, 2) / (4 * OMEGA**2)
    + sp.diff(OMEGA, ETA, 2) * W2 / (4 * OMEGA**3)
    + 3 * sp.diff(OMEGA, ETA) * sp.diff(W2, ETA) / (4 * OMEGA**3)
    - 3 * sp.diff(OMEGA, ETA)**2 * W2 / (4 * OMEGA**4)
)


def compile_expr(expr):
    return sp.lambdify((ETA, K), expr, modules="numpy", cse=True)


OMEGA_F = compile_expr(OMEGA)
OMEGA_P_F = compile_expr(sp.diff(OMEGA, ETA))
W2_F = compile_expr(W2)
W2_P_F = compile_expr(sp.diff(W2, ETA))
W4_F = compile_expr(W4)
W4_P_F = compile_expr(sp.diff(W4, ETA))


def subtraction_brackets(eta, ks):
    """Return rho_sub and p_sub brackets, excluding k^2/(4*pi^2*a^4)."""
    a = eta**2
    h = 2.0 / eta
    om = OMEGA_F(eta, ks)
    omp = OMEGA_P_F(eta, ks)
    z2 = W2_F(eta, ks)
    z2p = W2_P_F(eta, ks)
    z4 = W4_F(eta, ks)
    aa = h + omp / (2.0 * om)
    bb = z2p / (2.0 * om) - omp * z2 / (2.0 * om**2)
    c = ks**2 / 3.0 + a**2

    rho0 = om
    rho2 = aa**2 / (2.0 * om)
    rho4 = z2**2 / (2.0 * om) + aa * bb / om - aa**2 * z2 / (2.0 * om**2)

    p0 = (om - c / om) / 2.0
    p2 = z2 * (1.0 + c / om**2) / 2.0 + aa**2 / (2.0 * om)
    p4 = (
        z4 * (1.0 + c / om**2) / 2.0
        - c * z2**2 / (2.0 * om**3)
        + aa * bb / om
        - aa**2 * z2 / (2.0 * om**2)
    )
    return rho0 + rho2 + rho4, p0 + p2 + p4


def make_initial_data(ks, eta0=1.0):
    """Fourth-order WKB state; canonical v' has no extra -H*v term."""
    om = OMEGA_F(eta0, ks)
    w = om + W2_F(eta0, ks) + W4_F(eta0, ks)
    wp = OMEGA_P_F(eta0, ks) + W2_P_F(eta0, ks) + W4_P_F(eta0, ks)
    if np.any(~np.isfinite(w)) or np.any(w <= 0.0):
        raise AssertionError("Initial WKB frequency is not finite and positive")
    v = 1.0 / np.sqrt(2.0 * w) + 0.0j
    vp = (-1j * w - wp / (2.0 * w)) * v
    return np.concatenate((v, vp)), w


def integrate_modes(kmax, dk, eta_eval=1.2, rtol=2e-11, dense_output=False):
    n = int(round(kmax / dk))
    ks = np.linspace(0.0, kmax, n + 1)
    y0, w0 = make_initial_data(ks)
    nk = len(ks)

    def rhs(eta, y):
        v = y[:nk]
        vp = y[nk:]
        effective_omega2 = ks**2 + eta**4 - 2.0 / eta**2
        return np.concatenate((vp, -effective_omega2 * v))

    sol = solve_ivp(
        rhs, (1.0, eta_eval), y0, method="DOP853",
        rtol=rtol, atol=rtol * 1e-2, max_step=0.12 / kmax,
        dense_output=dense_output,
    )
    if not sol.success:
        raise AssertionError(sol.message)
    y_end = sol.y[:, -1]
    v_end, vp_end = y_end[:nk], y_end[nk:]
    wronskian = v_end * np.conjugate(vp_end) - np.conjugate(v_end) * vp_end
    wronskian_error = np.max(np.abs(wronskian - 1j))
    if wronskian_error > 1e-8:
        raise AssertionError(f"Canonical Wronskian drift: {wronskian_error:.3e}")
    return ks, sol, w0


def renormalized_integrands(eta, ks, y):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    a = eta**2
    h = 2.0 / eta
    omega2 = ks**2 + a**2
    c = ks**2 / 3.0 + a**2
    covariant_derivative = vp - h * v

    rho_exact = np.abs(covariant_derivative)**2 + omega2 * np.abs(v)**2
    p_exact = np.abs(covariant_derivative)**2 - c * np.abs(v)**2
    rho_sub, p_sub = subtraction_brackets(eta, ks)
    prefactor = ks**2 / (4.0 * np.pi**2 * a**4)
    rho_ren = prefactor * (rho_exact - rho_sub)
    p_ren = prefactor * (p_exact - p_sub)
    if not np.all(np.isfinite(rho_ren)) or not np.all(np.isfinite(p_ren)):
        raise AssertionError("Non-finite renormalized mode integrand")
    if abs(rho_ren[0]) > 1e-14 or abs(p_ren[0]) > 1e-14:
        raise AssertionError("The k=0 radial integrand should vanish as k^2")
    return rho_ren, p_ren


def integrate_stress(ks, sol, eta):
    y = sol.sol(eta) if sol.sol is not None else sol.y[:, -1]
    rho_i, p_i = renormalized_integrands(eta, ks, y)
    return simpson(rho_i, x=ks), simpson(p_i, x=ks), rho_i, p_i


def main():
    eta_star = 1.2
    print("Model: a(eta)=eta^2, m=1, eta0=1, eta*=1.2")
    print("State: fourth-order WKB initial data; units m=1")
    print("Initial W positivity, canonical Wronskian, and UV-cutoff convergence")

    cutoff_results = {}
    for kmax in (20.0, 40.0, 60.0):
        ks, sol, w0 = integrate_modes(kmax, 0.05, eta_star)
        rho, pressure, rho_i, p_i = integrate_stress(ks, sol, eta_star)
        cutoff_results[kmax] = (rho, pressure)
        print(
            f"K={kmax:4.0f}: rho_ren={rho:+.10e}, "
            f"p_ren={pressure:+.10e}, max|tail integrand|="
            f"{max(abs(rho_i[-1]), abs(p_i[-1])):.3e}"
        )
        if np.min(w0) <= 0.0:
            raise AssertionError("WKB initial frequency lost positivity")

    rho40, p40 = cutoff_results[40.0]
    rho60, p60 = cutoff_results[60.0]
    cutoff_rho_rel = abs(rho60 - rho40) / max(abs(rho60), 1e-30)
    cutoff_p_rel = abs(p60 - p40) / max(abs(p60), 1e-30)
    print(
        f"Cutoff stability K=40 -> 60: "
        f"rho={cutoff_rho_rel:.3e}, p={cutoff_p_rel:.3e}"
    )
    if cutoff_rho_rel > 2e-5 or cutoff_p_rel > 2e-5:
        raise AssertionError("UV cutoff convergence test failed")

    print("\nMomentum-grid convergence at K=40")
    grid_results = {}
    for dk in (0.1, 0.05, 0.025):
        ks, sol, _ = integrate_modes(40.0, dk, eta_star)
        rho, pressure, _, _ = integrate_stress(ks, sol, eta_star)
        grid_results[dk] = (rho, pressure)
        print(f"dk={dk:.3f}: rho_ren={rho:+.10e}, p_ren={pressure:+.10e}")
    rho_coarse, p_coarse = grid_results[0.05]
    rho_fine, p_fine = grid_results[0.025]
    grid_rho_rel = abs(rho_fine-rho_coarse)/max(abs(rho_fine),1e-30)
    grid_p_rel = abs(p_fine-p_coarse)/max(abs(p_fine),1e-30)
    print(f"Grid stability dk=.05 -> .025: rho={grid_rho_rel:.3e}, p={grid_p_rel:.3e}")
    if grid_rho_rel > 5e-5 or grid_p_rel > 5e-5:
        raise AssertionError("Momentum-grid convergence test failed")

    print("\nIntegrated continuity check (central finite difference)")
    ks, sol, _ = integrate_modes(40.0, 0.05, eta_star + 0.001, dense_output=True)
    r0, p0, _, _ = integrate_stress(ks, sol, eta_star)
    h = 2.0/eta_star
    continuity = []
    for dh in (0.001, 0.0005):
        rm, _, _, _ = integrate_stress(ks, sol, eta_star-dh)
        rp, _, _, _ = integrate_stress(ks, sol, eta_star+dh)
        drho = (rp-rm)/(2.0*dh)
        residual = drho + 3.0*h*(r0+p0)
        scale = max(abs(drho), abs(3.0*h*(r0+p0)), 1e-30)
        relative = abs(residual)/scale
        continuity.append((residual, relative))
        print(f"dh={dh:.4f}: residual={residual:+.6e}, relative={relative:.3e}")
    ratio = abs(continuity[0][0]/continuity[1][0])
    print(f"Central-difference residual ratio after halving dh: {ratio:.3f}")
    print(f"rho={r0:+.10e}, p={p0:+.10e}")
    if continuity[1][1] > 1e-5 or ratio < 2.5:
        raise AssertionError("Integrated continuity check failed")

    print("PASS: finite IR integrand, UV cutoff/grid convergence, Wronskian, and continuity.")
    print("LIMIT: one finite-time fourth-order adiabatic state and one test background only.")
    print("LIMIT: no fit to observations, semiclassical backreaction, or nano-sector action.")


if __name__ == "__main__":
    main()
