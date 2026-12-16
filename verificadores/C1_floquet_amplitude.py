#!/usr/bin/env python3
"""Amplitude dependence of the primary Floquet instability band.

Toy equation: q'' + [omega0^2 + epsilon*cos(Omega*t)]q = 0.
Monodromy is approximated by midpoint-frozen exact oscillator propagators.
This is a numerical study of a linear periodic oscillator, not a cosmological
derivation.
"""
from __future__ import annotations
import numpy as np

OMEGA0 = 1.0
EPSILONS = (0.05, 0.10, 0.20, 0.30)
OMEGAS = np.linspace(1.70, 2.30, 121)
STEPS_PER_PERIOD = 1024
GROWTH_TOL = 1e-4
DET_TOL = 2e-10


def floquet(omega: float, epsilon: float, modulation: float) -> tuple[float, float]:
    period = 2.0 * np.pi / modulation
    h = period / STEPS_PER_PERIOD
    m = np.eye(2)
    for j in range(STEPS_PER_PERIOD):
        t = (j + 0.5) * h
        nu2 = omega * omega + epsilon * np.cos(modulation * t)
        if nu2 <= 0.0:
            raise AssertionError("non-positive instantaneous squared frequency")
        nu = float(np.sqrt(nu2))
        c, s = float(np.cos(nu*h)), float(np.sin(nu*h))
        step = np.array([[c, s/nu], [-nu*s, c]])
        m = step @ m
    eig = np.linalg.eigvals(m)
    radius = float(np.max(np.abs(eig)))
    mu = max(0.0, float(np.log(radius) / period))
    return mu, float(np.linalg.det(m))


def band_edges(x: np.ndarray, y: np.ndarray) -> tuple[float, float, int]:
    active = np.flatnonzero(y > GROWTH_TOL)
    if len(active) == 0:
        raise AssertionError("no instability points found")
    lo, hi = int(active[0]), int(active[-1])
    if lo == 0 or hi == len(x)-1:
        raise AssertionError("frequency scan did not enclose the full band")
    # Linear interpolation at the threshold on both band edges.
    left = x[lo-1] + (GROWTH_TOL-y[lo-1])*(x[lo]-x[lo-1])/(y[lo]-y[lo-1])
    right = x[hi] + (GROWTH_TOL-y[hi])*(x[hi+1]-x[hi])/(y[hi+1]-y[hi])
    return float(left), float(right), int(len(active))


def main() -> None:
    summaries = []
    for epsilon in EPSILONS:
        mus = []
        det_errors = []
        for modulation in OMEGAS:
            mu, determinant = floquet(OMEGA0, epsilon, float(modulation))
            mus.append(mu)
            det_errors.append(abs(determinant-1.0))
        values = np.asarray(mus)
        left, right, count = band_edges(OMEGAS, values)
        peak_i = int(np.argmax(values))
        peak_omega = float(OMEGAS[peak_i])
        peak_mu = float(values[peak_i])
        width = right-left
        if max(det_errors) > DET_TOL:
            raise AssertionError("monodromy determinant tolerance exceeded")
        if peak_mu <= GROWTH_TOL or abs(peak_omega-2.0*OMEGA0) > 0.015:
            raise AssertionError("primary resonance peak not located near 2*omega0")
        summaries.append((epsilon, left, right, width, peak_omega, peak_mu, count))
        print(
            f"epsilon={epsilon:.3f}; band_left={left:.6f}; band_right={right:.6f}; "
            f"width={width:.6f}; peak_Omega={peak_omega:.3f}; "
            f"mu_max={peak_mu:.9f}; active_grid={count}; "
            f"max_det_error={max(det_errors):.3e}"
        )

    widths = np.array([r[3] for r in summaries])
    peaks = np.array([r[5] for r in summaries])
    if not np.all(np.diff(widths) > 0) or not np.all(np.diff(peaks) > 0):
        raise AssertionError("band width and peak growth must increase across this tested sweep")
    # Weak-modulation scaling: width ~ epsilon and mu_max ~ epsilon/4.
    width_ratios = widths / np.asarray(EPSILONS)
    peak_ratios = peaks / np.asarray(EPSILONS)
    if not (0.70 < width_ratios[0] < 1.30):
        raise AssertionError("weak-modulation band width is inconsistent with first-order scaling")
    if not (0.18 < peak_ratios[0] < 0.32):
        raise AssertionError("weak-modulation peak exponent is inconsistent with epsilon/4")
    print("WIDTH_OVER_EPSILON=" + ",".join(f"{x:.6f}" for x in width_ratios))
    print("MU_MAX_OVER_EPSILON=" + ",".join(f"{x:.6f}" for x in peak_ratios))
    print("OK: stronger modulation widens and strengthens the primary Floquet band.")


if __name__ == "__main__":
    main()
