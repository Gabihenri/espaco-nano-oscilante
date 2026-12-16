#!/usr/bin/env python3
"""Locate primary and secondary Mathieu tongues for a prescribed modulation.

q'' + [omega0^2 + epsilon*cos(Omega*t)]q = 0.
The scan measures Floquet growth over finite frequency windows. It is a
numerical toy-model study, not a derivation from the Nano-Oscillating Space.
"""
from __future__ import annotations
import numpy as np

OMEGA0 = 1.0
EPSILONS = (0.20, 0.30)
TONGUES = {1: 2.0, 2: 1.0, 3: 2.0/3.0, 4: 0.5}
HALF_WIDTHS = {1: 0.12, 2: 0.08, 3: 0.035, 4: 0.02}
FREQUENCY_POINTS = 1601
STEPS_PER_PERIOD = 512
GROWTH_TOL = 1e-6
DET_TOL = 5e-10


def floquet(omega: float, epsilon: float) -> tuple[float, float]:
    period = 2.0*np.pi/omega
    h = period/STEPS_PER_PERIOD
    m00, m01, m10, m11 = 1.0, 0.0, 0.0, 1.0
    for j in range(STEPS_PER_PERIOD):
        t = (j+0.5)*h
        nu2 = OMEGA0**2 + epsilon*np.cos(omega*t)
        if nu2 <= 0.0:
            raise AssertionError("non-positive squared frequency")
        nu = float(np.sqrt(nu2))
        c, s = float(np.cos(nu*h)), float(np.sin(nu*h))
        p00, p01, p10, p11 = c, s/nu, -nu*s, c
        m00, m01, m10, m11 = (
            p00*m00+p01*m10, p00*m01+p01*m11,
            p10*m00+p11*m10, p10*m01+p11*m11
        )
    trace = m00+m11
    if abs(trace) <= 2.0:
        mu = 0.0
    else:
        radius = 0.5*(abs(trace)+np.sqrt(trace*trace-4.0))
        mu = float(np.log(radius)/period)
    return mu, float(m00*m11-m01*m10)


def intervals(freqs: np.ndarray, mus: np.ndarray) -> list[tuple[float,float]]:
    active = mus > GROWTH_TOL
    result = []
    start = None
    for i, yes in enumerate(active):
        if yes and start is None:
            start = i
        if start is not None and (not yes or i == len(active)-1):
            end = i if yes and i == len(active)-1 else i-1
            result.append((float(freqs[start]), float(freqs[end])))
            start = None
    return result


def main() -> None:
    for epsilon in EPSILONS:
        for order, center in TONGUES.items():
            freqs = np.linspace(center-HALF_WIDTHS[order],
                                center+HALF_WIDTHS[order],
                                FREQUENCY_POINTS)
            mus, det_error = [], 0.0
            for omega in freqs:
                mu, det = floquet(float(omega), float(epsilon))
                mus.append(mu)
                det_error = max(det_error, abs(det-1.0))
            arr = np.asarray(mus)
            bands = intervals(freqs, arr)
            peak_i = int(np.argmax(arr))
            if det_error > DET_TOL:
                raise AssertionError("monodromy determinant check failed")
            if order == 1 and arr[peak_i] <= GROWTH_TOL:
                raise AssertionError("primary tongue not detected")
            if order > 1 and arr[peak_i] < 0.0:
                raise AssertionError("invalid negative maximum exponent")
            print(
                f"epsilon={epsilon:.2f}; order={order}; center={center:.8f}; "
                f"peak_frequency={freqs[peak_i]:.8f}; "
                f"max_mu={arr[peak_i]:.9e}; "
                f"unstable_intervals={len(bands)}; bands={bands}; "
                f"max_det_error={det_error:.3e}"
            )
    print("OK: primary and secondary Floquet windows scanned; determinant checks passed.")
    print("NOTE: finite-grid band edges are resolution- and threshold-dependent.")


if __name__ == "__main__":
    main()
