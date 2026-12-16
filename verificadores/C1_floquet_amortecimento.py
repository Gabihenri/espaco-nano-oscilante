#!/usr/bin/env python3
"""Damped Mathieu/Floquet threshold study for a prescribed periodic modulation.

q'' + 2 gamma q' + [omega0^2 + epsilon*cos(Omega*t)]q = 0.
The substitution q=exp(-gamma*t)y gives a unit-determinant conservative
monodromy for y, while the physical Floquet exponent is mu_q=mu_y-gamma.
This remains a toy oscillator, not a cosmological derivation.
"""
from __future__ import annotations
import numpy as np

OMEGA0 = 1.0
GAMMAS = (0.01, 0.025, 0.05)
EPSILONS = np.arange(0.01, 0.241, 0.01)
OMEGAS = np.linspace(1.72, 2.28, 81)
STEPS_PER_PERIOD = 512
GROWTH_TOL = 1e-4
DET_TOL = 3e-10


def conservative_floquet(omega_eff: float, epsilon: float,
                         modulation: float) -> tuple[float, float]:
    period = 2.0*np.pi/modulation
    h = period/STEPS_PER_PERIOD
    m00, m01, m10, m11 = 1.0, 0.0, 0.0, 1.0
    for j in range(STEPS_PER_PERIOD):
        t = (j+0.5)*h
        nu2 = omega_eff**2 + epsilon*np.cos(modulation*t)
        if nu2 <= 0.0:
            raise AssertionError("non-positive transformed squared frequency")
        nu = float(np.sqrt(nu2))
        c, s = float(np.cos(nu*h)), float(np.sin(nu*h))
        a, b, cc, d = c, s/nu, -nu*s, c
        m00, m01, m10, m11 = (
            a*m00+b*m10, a*m01+b*m11,
            cc*m00+d*m10, cc*m01+d*m11
        )
    trace = m00+m11
    # For det=1, the largest multiplier modulus is 1 inside the stable
    # elliptic region and (|tr|+sqrt(tr^2-4))/2 outside it.
    if abs(trace) <= 2.0:
        radius = 1.0
    else:
        radius = 0.5*(abs(trace)+np.sqrt(trace*trace-4.0))
    return float(np.log(radius)/period), float(m00*m11-m01*m10)


def main() -> None:
    thresholds = []
    for gamma in GAMMAS:
        omega_eff = np.sqrt(OMEGA0**2-gamma**2)
        best_by_epsilon = []
        det_max = 0.0
        for epsilon in EPSILONS:
            mus = []
            for modulation in OMEGAS:
                mu_y, determinant = conservative_floquet(
                    omega_eff, float(epsilon), float(modulation)
                )
                mu_q = mu_y-gamma
                mus.append(mu_q)
                det_max = max(det_max, abs(determinant-1.0))
            best_by_epsilon.append(max(mus))
        growth = np.asarray(best_by_epsilon)
        active = np.flatnonzero(growth > GROWTH_TOL)
        if len(active) == 0:
            raise AssertionError(f"no unstable modulation found for gamma={gamma}")
        first = int(active[0])
        epsilon_threshold = float(EPSILONS[first])
        peak = float(growth[first])
        if first > 0 and growth[first-1] > GROWTH_TOL:
            raise AssertionError("threshold indexing inconsistency")
        if det_max > DET_TOL:
            raise AssertionError("conservative transformed monodromy lost unit determinant")
        if abs(epsilon_threshold-4.0*gamma) > 0.025:
            raise AssertionError("measured threshold inconsistent with weak-modulation estimate")
        if not np.all(np.diff(growth) >= -2e-4):
            raise AssertionError("maximum growth is unexpectedly non-monotonic over epsilon")
        thresholds.append(epsilon_threshold)
        print(
            f"gamma={gamma:.3f}; epsilon_threshold_grid={epsilon_threshold:.3f}; "
            f"4gamma={4*gamma:.3f}; mu_at_threshold={peak:.8f}; "
            f"max_mu={float(np.max(growth)):.8f}; "
            f"max_det_error={det_max:.3e}"
        )
    if not (thresholds[0] < thresholds[1] < thresholds[2]):
        raise AssertionError("damping threshold must rise with gamma")
    print("THRESHOLDS=" + ",".join(f"{x:.3f}" for x in thresholds))
    print("OK: stronger damping requires stronger periodic modulation in this toy model.")


if __name__ == "__main__":
    main()
