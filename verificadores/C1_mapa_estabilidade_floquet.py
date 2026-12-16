#!/usr/bin/env python3
"""Two-parameter stability map for the damped Mathieu/Floquet toy model.

q'' + 2 gamma q' + [omega0^2 + epsilon*cos(Omega*t)]q = 0.
A similarity transform q=exp(-gamma*t)y gives
mu_q = mu_y-gamma. This is not a cosmological derivation.
"""
from __future__ import annotations
import numpy as np

OMEGA0 = 1.0
GAMMAS = np.arange(0.0, 0.061, 0.01)
EPSILONS = np.arange(0.0, 0.321, 0.01)
OMEGA_OFFSETS = np.linspace(-0.18, 0.18, 41)
STEPS_PER_PERIOD = 256
TOL = 1e-4
DET_TOL = 5e-10


def floquet_mu(gamma: float, epsilon: float, modulation: float) -> tuple[float, float]:
    omega_eff = float(np.sqrt(OMEGA0**2-gamma**2))
    period = 2.0*np.pi/modulation
    h = period/STEPS_PER_PERIOD
    a00, a01, a10, a11 = 1.0, 0.0, 0.0, 1.0
    for j in range(STEPS_PER_PERIOD):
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


def main() -> None:
    matrix = []
    critical = []
    global_det_error = 0.0
    for gamma in GAMMAS:
        row = []
        for epsilon in EPSILONS:
            center = 2.0*np.sqrt(OMEGA0**2-gamma**2)
            peak, local_det = -1e9, 0.0
            for offset in OMEGA_OFFSETS:
                mu, det = floquet_mu(float(gamma), float(epsilon),
                                     float(center+offset))
                peak = max(peak, mu)
                local_det = max(local_det, abs(det-1.0))
            global_det_error = max(global_det_error, local_det)
            if local_det > DET_TOL:
                raise AssertionError("unit determinant check failed")
            row.append(peak)
        matrix.append(row)
        active = np.flatnonzero(np.asarray(row) > TOL)
        eps_c = float(EPSILONS[active[0]]) if len(active) else None
        critical.append(eps_c)
        print(
            f"gamma={gamma:.3f}; epsilon_critical_grid="
            f"{'none' if eps_c is None else f'{eps_c:.3f}'}; "
            f"unstable_cells={len(active)}; "
            f"max_mu={max(row):.8f}"
        )

    # Higher damping must not lower the first unstable epsilon on this grid.
    finite = [x for x in critical if x is not None]
    if len(finite) != len(critical):
        raise AssertionError("epsilon range failed to capture all thresholds")
    if not np.all(np.diff(np.asarray(finite)) >= 0):
        raise AssertionError("critical epsilon decreased with damping")
    # For every gamma, the first unstable grid point should be close to 4 gamma.
    for gamma, eps_c in zip(GAMMAS, critical):
        if abs(eps_c-4.0*gamma) > 0.025:
            raise AssertionError("grid threshold differs excessively from first-order estimate")
    if global_det_error > DET_TOL:
        raise AssertionError("global determinant tolerance exceeded")

    print("CRITICAL_EPSILON=" + ",".join(f"{x:.3f}" for x in critical))
    print(f"MAX_DET_ERROR={global_det_error:.3e}")
    print("OK: stability map has a nondecreasing damping threshold.")
    print("CLASSIFICATION: max_mu < -tol stable; |max_mu| <= tol marginal; max_mu > tol unstable.")


if __name__ == "__main__":
    main()
