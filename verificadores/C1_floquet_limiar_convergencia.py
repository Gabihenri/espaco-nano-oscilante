#!/usr/bin/env python3
"""Refined damped-Floquet threshold and time-step convergence.

For q''+2 gamma q'+[omega0^2+epsilon cos(Omega t)]q=0,
q=exp(-gamma t)y gives y''+[omega0^2-gamma^2+
epsilon cos(Omega t)]y=0 and mu_q=mu_y-gamma.

The threshold is operationally defined by max_Omega(mu_q)>1e-4.
This remains a prescribed-coefficient toy oscillator.
"""
from __future__ import annotations
import numpy as np

OMEGA0 = 1.0
GAMMAS = (0.01, 0.025, 0.05)
STEPS = (256, 512, 1024)
GROWTH_TOL = 1e-4
BISECTION_STEPS = 18
OMEGA_OFFSETS = np.linspace(-0.025, 0.025, 11)
DET_TOL = 5e-10


def mu_physical(gamma: float, epsilon: float, modulation: float,
                steps: int) -> tuple[float, float]:
    omega_eff = float(np.sqrt(OMEGA0**2-gamma**2))
    period = 2.0*np.pi/modulation
    h = period/steps
    a00, a01, a10, a11 = 1.0, 0.0, 0.0, 1.0
    for j in range(steps):
        t = (j+0.5)*h
        nu2 = omega_eff**2+epsilon*np.cos(modulation*t)
        if nu2 <= 0.0:
            raise AssertionError("non-positive transformed squared frequency")
        nu = float(np.sqrt(nu2))
        c, s = float(np.cos(nu*h)), float(np.sin(nu*h))
        p00, p01, p10, p11 = c, s/nu, -nu*s, c
        a00, a01, a10, a11 = (
            p00*a00+p01*a10, p00*a01+p01*a11,
            p10*a00+p11*a10, p10*a01+p11*a11
        )
    trace = a00+a11
    if abs(trace) <= 2.0:
        mu_y = 0.0
    else:
        radius = 0.5*(abs(trace)+np.sqrt(trace*trace-4.0))
        mu_y = float(np.log(radius)/period)
    return mu_y-gamma, float(a00*a11-a01*a10)


def max_growth(gamma: float, epsilon: float, steps: int) -> tuple[float, float]:
    center = 2.0*np.sqrt(OMEGA0**2-gamma**2)
    values, det_error = [], 0.0
    for offset in OMEGA_OFFSETS:
        mu, det = mu_physical(gamma, epsilon, center+float(offset), steps)
        values.append(mu)
        det_error = max(det_error, abs(det-1.0))
    return max(values), det_error


def threshold(gamma: float, steps: int) -> tuple[float, float, float]:
    lo, hi = 0.0, 0.30
    g_hi, det_hi = max_growth(gamma, hi, steps)
    if g_hi <= GROWTH_TOL:
        raise AssertionError("upper amplitude does not reach instability")
    for _ in range(BISECTION_STEPS):
        mid = 0.5*(lo+hi)
        g_mid, det_mid = max_growth(gamma, mid, steps)
        det_hi = max(det_hi, det_mid)
        if g_mid > GROWTH_TOL:
            hi = mid
        else:
            lo = mid
    g_final, det_final = max_growth(gamma, hi, steps)
    return hi, g_final, max(det_hi, det_final)


def main() -> None:
    all_results = {}
    for gamma in GAMMAS:
        vals = []
        for steps in STEPS:
            eps_c, mu_at, det_error = threshold(gamma, steps)
            vals.append(eps_c)
            if det_error > DET_TOL:
                raise AssertionError("unit determinant check failed")
            print(
                f"gamma={gamma:.3f}; steps={steps}; epsilon_critical={eps_c:.8f}; "
                f"mu_at_critical={mu_at:.8e}; det_error={det_error:.3e}; "
                f"first_order= {4*gamma*OMEGA0:.8f}"
            )
        all_results[gamma] = vals
        spread = max(vals)-min(vals)
        if spread > 0.0015:
            raise AssertionError(f"threshold not converged across step counts: {spread}")
        print(f"CONVERGENCE gamma={gamma:.3f}; spread={spread:.8f}")
    thresholds = [all_results[g][1] for g in GAMMAS]
    if not thresholds[0] < thresholds[1] < thresholds[2]:
        raise AssertionError("critical modulation must increase with damping")
    print("THRESHOLD_512=" + ",".join(f"{x:.8f}" for x in thresholds))
    print("OK: refined thresholds converge across time steps and rise with damping.")


if __name__ == "__main__":
    main()
