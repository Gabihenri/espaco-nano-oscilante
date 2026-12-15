#!/usr/bin/env python3
"""Time evolution and analytic conservation of FLRW state differences."""
import numpy as np
from scipy.integrate import simpson

from integral_renormalizada_escalar_flrw import integrate_modes

K_MAX, DK = 20.0, 0.05
ETA_MIN, ETA_MAX, K_C = 1.0, 2.0, 2.0
STATES = tuple((b, ph) for b in (0.1, 0.3)
               for ph in (0.0, np.pi / 2.0, np.pi))


def bogoliubov(y, ks, amplitude, phase):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    beta = amplitude * np.exp(-(ks / K_C) ** 2) * np.exp(1j * phase)
    alpha = np.sqrt(1.0 + np.abs(beta) ** 2)
    return np.concatenate((alpha*v + beta*np.conjugate(v),
                           alpha*vp + beta*np.conjugate(vp)))


def exact_integrands_and_rho_derivative(eta, ks, y):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    a = eta**2
    h = 2.0 / eta
    omega2 = ks**2 + a**2
    c = ks**2 / 3.0 + a**2
    pref = ks**2 / (4.0 * np.pi**2 * a**4)
    q = vp - h*v
    # v''=-(k^2+a^2-a''/a)v and q'=v''-H'v-Hv'.
    vpp = -(ks**2 + eta**4 - 2.0/eta**2)*v
    hp = -2.0/eta**2
    qp = vpp - hp*v - h*vp
    rho_core = np.abs(q)**2 + omega2*np.abs(v)**2
    pressure_core = np.abs(q)**2 - c*np.abs(v)**2
    omega2p = 4.0*eta**3
    rho_core_p = (
        2.0*np.real(qp*np.conjugate(q))
        + omega2p*np.abs(v)**2
        + 2.0*omega2*np.real(vp*np.conjugate(v))
    )
    # d(a^-4)/deta = -4 H_conf a^-4.
    rho = pref*rho_core
    pressure = pref*pressure_core
    rho_prime = pref*(rho_core_p - 4.0*h*rho_core)
    return rho, pressure, rho_prime


def state_difference(eta, ks, yref, amplitude, phase):
    ys = bogoliubov(yref, ks, amplitude, phase)
    rr, pr, dr = exact_integrands_and_rho_derivative(eta, ks, yref)
    rs, ps, ds = exact_integrands_and_rho_derivative(eta, ks, ys)
    return tuple(float(simpson(s-r, x=ks))
                 for s, r in ((rs, rr), (ps, pr), (ds, dr)))


def calculate_history(n_time, rtol=2e-11):
    ks, sol, _ = integrate_modes(K_MAX, DK, ETA_MAX, rtol=rtol, dense_output=True)
    etas = np.linspace(ETA_MIN, ETA_MAX, n_time)
    history, max_w = {}, 0.0
    for b, phase in STATES:
        rho, pressure, rho_prime = [], [], []
        for eta in etas:
            y = sol.sol(eta)
            nk = len(ks)
            v, vp = y[:nk], y[nk:]
            w = v*np.conjugate(vp) - np.conjugate(v)*vp
            max_w = max(max_w, float(np.max(np.abs(w-1j))))
            dr, dp, drp = state_difference(eta, ks, y, b, phase)
            rho.append(dr); pressure.append(dp); rho_prime.append(drp)
        history[(b, phase)] = tuple(np.asarray(z) for z in
                                    (rho, pressure, rho_prime))
    return etas, history, max_w


def residuals(etas, history):
    h = 2.0/etas
    worst, per_state = 0.0, {}
    for key, (rho, pressure, rho_prime) in history.items():
        term = 3.0*h*(rho+pressure)
        residual = rho_prime + term
        scale = np.maximum(np.maximum(np.abs(rho_prime), np.abs(term)), 1e-14)
        rel = float(np.max(np.abs(residual)/scale))
        per_state[key] = rel
        worst = max(worst, rel)
    return worst, per_state


def finite_difference_residual(etas, history):
    h = 2.0/etas
    worst = 0.0
    for rho, pressure, _ in history.values():
        derivative = np.gradient(rho, etas, edge_order=2)
        term = 3.0*h*(rho+pressure)
        scale = np.maximum(np.maximum(np.abs(derivative), np.abs(term)), 1e-14)
        rel = np.abs(derivative+term)/scale
        worst = max(worst, float(np.max(rel[2:-2])))
    return worst


def main():
    print("State-difference evolution: a(eta)=eta^2, m=1, eta in [1,2]")
    print(f"K={K_MAX}, dk={DK}, Gaussian beta with kc={K_C}")
    ec, hc, wc = calculate_history(81, rtol=2e-11)
    ef, hf, wf = calculate_history(161, rtol=2e-11)
    er, hr, wr = calculate_history(161, rtol=2e-12)
    if not np.array_equal(ec, ef[::2]) or not np.array_equal(ef, er):
        raise AssertionError("Temporal grids are not nested")

    analytic_max, per_state = residuals(er, hr)
    fd_coarse = finite_difference_residual(ec, hc)
    fd_fine = finite_difference_residual(ef, hf)
    print(f"Maximum Wronskian error: {max(wc,wf,wr):.3e}")
    print(f"Analytic conservation residual (relative): {analytic_max:.3e}")
    print(f"Finite-difference residual, 81 points: {fd_coarse:.3e}")
    print(f"Finite-difference residual, 161 points: {fd_fine:.3e}")
    for key, value in per_state.items():
        print(f"  analytic b={key[0]:.1f}, theta={key[1]/np.pi:.2f}pi: {value:.3e}")

    max_sampling_difference = 0.0
    max_solver_difference = 0.0
    for key in STATES:
        for idx, label in ((0, "rho"), (1, "p")):
            cvals, fvals = hc[key][idx], hf[key][idx][::2]
            scale = max(float(np.max(np.abs(fvals))), 1e-12)
            rel_sample = float(np.max(np.abs(cvals-fvals))/scale)
            max_sampling_difference = max(max_sampling_difference, rel_sample)
            nominal, refined = hf[key][idx], hr[key][idx]
            scale_solver = max(float(np.max(np.abs(refined))), 1e-12)
            rel_solver = float(np.max(np.abs(nominal-refined))/scale_solver)
            max_solver_difference = max(max_solver_difference, rel_solver)
            print(f"NESTED SAMPLING {key} {label}: {rel_sample:.3e}")
            print(f"SOLVER RTOL 2e-11 -> 2e-12 {key} {label}: {rel_solver:.3e}")

    if max(wc,wf,wr) > 1e-8:
        raise AssertionError("Canonical Wronskian condition failed")
    if analytic_max > 2e-8:
        raise AssertionError(f"Analytic conservation failed: {analytic_max:.3e}")
    if fd_fine >= fd_coarse:
        raise AssertionError("Finite-difference diagnostic did not improve")
    if max_solver_difference > 2e-6:
        raise AssertionError(f"Solver-tolerance refinement failed: {max_solver_difference:.3e}")
    for key, (rho, pressure, _) in hr.items():
        if np.ptp(rho) < 1e-8 or np.ptp(pressure) < 1e-8:
            raise AssertionError(f"Temporal evolution unresolved: {key}")

    print("\nSelected samples:")
    for target in (1.0, 1.2, 1.5, 2.0):
        i = int(np.argmin(np.abs(er-target)))
        print(f"eta={er[i]:.2f}")
        for key in STATES:
            rho, pressure, _ = hr[key]
            print(f"  b={key[0]:.1f}, theta={key[1]/np.pi:.2f}pi: "
                  f"delta_rho={rho[i]:+.9e}, delta_p={pressure[i]:+.9e}, "
                  f"w_delta={pressure[i]/rho[i]:+.7f}")

    print("\nPASS: analytic conservation, Wronskian, temporal-grid refinement,")
    print("      and finite-difference residual improvement.")
    print("LIMIT: fixed FLRW background and chosen Gaussian states; no backreaction.")
    print("LIMIT: finite-time WKB4 reference is not proved exactly Hadamard.")


if __name__ == "__main__":
    main()
