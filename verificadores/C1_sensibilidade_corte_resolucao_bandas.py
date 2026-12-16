#!/usr/bin/env python3
"""Sensitivity of near-threshold Mathieu brackets to cutoff and resolution."""
from __future__ import annotations
import numpy as np

CASES = (
    (0.01, 3, (0.4974121094, 0.4974182129, 0.4974243164)),
    (0.03, 3, (0.7120727539, 0.7120788574, 0.7120849609)),
)
WINDOW = 0.16
THRESHOLDS = (1e-7, 1e-6, 1e-5)
RESOLUTIONS = ((3201, 1024), (6401, 2048))
DET_TOL = 5e-10


def scan(eps: float, gamma: float, order: int,
         points: int, steps: int) -> tuple[float, float]:
    center = 2.0*np.sqrt(1.0-gamma*gamma)/order
    freqs = np.linspace(center-WINDOW, center+WINDOW, points)
    period = 2.0*np.pi/freqs
    h = period/steps
    a = np.ones(points); b = np.zeros(points)
    c = np.zeros(points); d = np.ones(points)
    for j in range(steps):
        phase = freqs*(j+0.5)*h
        nu2 = 1.0-gamma*gamma+eps*np.cos(phase)
        if np.any(nu2 <= 0.0):
            raise AssertionError("non-positive transformed squared frequency")
        nu = np.sqrt(nu2)
        cs = np.cos(nu*h); sn = np.sin(nu*h)
        p, q, r, s = cs, sn/nu, -nu*sn, cs
        a, b, c, d = p*a+q*c, p*b+q*d, r*a+s*c, r*b+s*d
    tr = a+d
    mu_y = np.zeros(points)
    hyper = np.abs(tr) > 2.0
    radius = 0.5*(np.abs(tr[hyper])+np.sqrt(tr[hyper]**2-4.0))
    mu_y[hyper] = np.log(radius)/period[hyper]
    mu_q = mu_y-gamma
    det_error = float(np.max(np.abs(a*d-b*c-1.0)))
    return float(np.max(mu_q)), det_error


def main() -> None:
    for gamma, order, amplitudes in CASES:
        for points, steps in RESOLUTIONS:
            values = []
            for eps in amplitudes:
                mu, det = scan(eps, gamma, order, points, steps)
                if det > DET_TOL:
                    raise AssertionError(f"determinant error {det}")
                values.append(mu)
                classes = ",".join(
                    "I" if mu > cutoff else "S"
                    for cutoff in THRESHOLDS
                )
                print(f"SAMPLE gamma={gamma:.3f}; order={order}; "
                      f"eps={eps:.10f}; points={points}; steps={steps}; "
                      f"mu_max={mu:.12e}; classes(cutoffs 1e-7,1e-6,1e-5)={classes}; "
                      f"det_error={det:.3e}")
            print(f"SPREAD gamma={gamma:.3f}; order={order}; "
                  f"points={points}; steps={steps}; "
                  f"mu_range={max(values)-min(values):.12e}")
    print("OK: cutoff/resolution sensitivity samples completed.")
    print("LIMIT: three amplitudes per case do not prove monotonicity or locate a continuous boundary.")


if __name__ == "__main__":
    main()
