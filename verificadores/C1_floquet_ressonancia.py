#!/usr/bin/env python3
"""Floquet scan for a periodically modulated oscillator.

q'' + [omega^2 + epsilon*cos(Omega*t)] q = 0.
The monodromy matrix is integrated over one modulation period using
midpoint piecewise-constant exact propagators (determinant one per step).
This is a local toy model, not a derived equation of the cosmological model.
"""
from __future__ import annotations
import numpy as np

OMEGA0 = 1.0
EPSILON = 0.2
FREQUENCIES = np.linspace(1.6, 2.4, 41)
STEPS_PER_PERIOD = 4096
DET_TOL = 1e-10
GROWTH_TOL = 1e-4


def monodromy(omega: float, epsilon: float, modulation: float) -> tuple[float, float, float]:
    period = 2.0 * np.pi / modulation
    h = period / STEPS_PER_PERIOD
    matrix = np.eye(2)
    for j in range(STEPS_PER_PERIOD):
        t_mid = (j + 0.5) * h
        nu2 = omega * omega + epsilon * np.cos(modulation * t_mid)
        if nu2 <= 0:
            raise AssertionError("instantaneous squared frequency became non-positive")
        nu = float(np.sqrt(nu2))
        c = float(np.cos(nu * h))
        s = float(np.sin(nu * h))
        # Exact transfer matrix for the midpoint-frozen oscillator.
        transfer = np.array([[c, s / nu], [-nu * s, c]])
        matrix = transfer @ matrix
    multipliers = np.linalg.eigvals(matrix)
    spectral_radius = float(np.max(np.abs(multipliers)))
    exponent = max(0.0, float(np.log(spectral_radius) / period))
    return exponent, float(np.linalg.det(matrix)), float(np.trace(matrix))


def main() -> None:
    results = []
    for modulation in FREQUENCIES:
        mu, determinant, trace = monodromy(OMEGA0, EPSILON, float(modulation))
        if abs(determinant - 1.0) > DET_TOL:
            raise AssertionError(f"monodromy determinant drift at Omega={modulation}")
        results.append((float(modulation), mu, determinant, trace))
        print(
            f"Omega={modulation:.3f}; mu={mu:.9f}; "
            f"detM={determinant:.12f}; traceM={trace:.9f}"
        )

    unstable = [r for r in results if r[1] > GROWTH_TOL]
    if not unstable:
        raise AssertionError("primary instability band was not detected")
    peak = max(results, key=lambda r: r[1])
    if abs(peak[0] - 2.0 * OMEGA0) > 0.041:
        raise AssertionError("maximum growth is not near the primary parametric resonance")
    if not (unstable[0][0] < 2.0 * OMEGA0 < unstable[-1][0]):
        raise AssertionError("detected instability band does not bracket 2*omega")

    # Unmodulated control: no exponential Floquet growth.
    controls = [1.7, 2.0, 2.3]
    for modulation in controls:
        mu0, det0, _ = monodromy(OMEGA0, 0.0, modulation)
        if mu0 > 1e-8 or abs(det0 - 1.0) > DET_TOL:
            raise AssertionError("unmodulated control should remain stable")
    print(
        f"PRIMARY_BAND_GRID={unstable[0][0]:.3f}..{unstable[-1][0]:.3f}; "
        f"PEAK={peak[0]:.3f}; MU_MAX={peak[1]:.9f}; "
        f"UNSTABLE_GRID_POINTS={len(unstable)}"
    )
    print("OK: Floquet instability detected near Omega=2*omega; controls stable.")


if __name__ == "__main__":
    main()
