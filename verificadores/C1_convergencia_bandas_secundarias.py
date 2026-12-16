#!/usr/bin/env python3
"""Frequency-grid and time-step convergence for Mathieu tongues n=3,4."""
from __future__ import annotations
import numpy as np

W0 = 1.0
EPSILONS = (0.20, 0.30)
TONGUES = {3: (2.0/3.0, 0.035), 4: (0.5, 0.02)}
FREQ_COUNTS = (801, 1601, 3201)
TIME_STEPS = (512, 1024, 2048)
THRESHOLD = 1e-6
DET_TOL = 5e-10


def floquet(omega: float, eps: float, steps: int) -> tuple[float, float]:
    period = 2*np.pi/omega
    h = period/steps
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    for j in range(steps):
        nu2 = W0*W0 + eps*np.cos(omega*(j+0.5)*h)
        if nu2 <= 0:
            raise AssertionError("non-positive instantaneous squared frequency")
        nu = float(np.sqrt(nu2))
        cs, sn = float(np.cos(nu*h)), float(np.sin(nu*h))
        p, q, r, s = cs, sn/nu, -nu*sn, cs
        a, b, c, d = p*a+q*c, p*b+q*d, r*a+s*c, r*b+s*d
    tr = a+d
    if abs(tr) <= 2:
        mu = 0.0
    else:
        radius = 0.5*(abs(tr)+np.sqrt(tr*tr-4))
        mu = float(np.log(radius)/period)
    return mu, float(a*d-b*c)


def summarize(center: float, half: float, eps: float,
              count: int, steps: int) -> tuple[float, float, float, int, float]:
    freqs = np.linspace(center-half, center+half, count)
    mus = np.empty(count)
    det_err = 0.0
    for i, omega in enumerate(freqs):
        mus[i], det = floquet(float(omega), eps, steps)
        det_err = max(det_err, abs(det-1.0))
    active = np.flatnonzero(mus > THRESHOLD)
    peak = int(np.argmax(mus))
    if active.size:
        width = float(freqs[active[-1]]-freqs[active[0]])
        samples = int(active.size)
    else:
        width, samples = 0.0, 0
    return float(freqs[peak]), float(mus[peak]), width, samples, det_err


def main() -> None:
    for eps in EPSILONS:
        for order, (center, half) in TONGUES.items():
            print(f"CASE epsilon={eps:.2f} order={order}")
            # Frequency convergence: fixed temporal resolution.
            for count in FREQ_COUNTS:
                peak, mu, width, samples, det = summarize(
                    center, half, eps, count, 1024)
                print(f"frequency_grid count={count} steps=1024 "
                      f"peak={peak:.10f} mu={mu:.10e} "
                      f"sampled_width={width:.10e} active={samples} "
                      f"det_error={det:.3e}")
                if det > DET_TOL:
                    raise AssertionError("determinant error in frequency refinement")
            # Time convergence: fixed frequency resolution.
            for steps in TIME_STEPS:
                peak, mu, width, samples, det = summarize(
                    center, half, eps, 1601, steps)
                print(f"time_grid count=1601 steps={steps} "
                      f"peak={peak:.10f} mu={mu:.10e} "
                      f"sampled_width={width:.10e} active={samples} "
                      f"det_error={det:.3e}")
                if det > DET_TOL:
                    raise AssertionError("determinant error in time refinement")
            print()
    print("OK: all determinant checks passed.")
    print("CAUTION: thresholded widths are grid estimates, not exact boundaries.")


if __name__ == "__main__":
    main()
