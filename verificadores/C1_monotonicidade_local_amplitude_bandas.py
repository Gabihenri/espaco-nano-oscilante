#!/usr/bin/env python3
"""Local amplitude monotonicity and resolution audit for damped Mathieu bands."""
from __future__ import annotations
import numpy as np

CASES = (
    (0.01, 3, 0.4974182129),
    (0.03, 3, 0.7120788574),
)
OFFSETS = np.linspace(-1.5e-4, 1.5e-4, 13)
RESOLUTIONS = ((3201, 1024), (6401, 2048))
CUTOFFS = (1e-7, 1e-6, 1e-5)
WINDOW = 0.16
DET_TOL = 5e-10


def max_growth(eps: float, gamma: float, order: int,
               points: int, steps: int) -> tuple[float, float, float]:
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
    idx = int(np.argmax(mu_q))
    return float(mu_q[idx]), float(freqs[idx]), det_error


def main() -> None:
    for gamma, order, center_eps in CASES:
        eps_grid = center_eps + OFFSETS
        print(f"CASE gamma={gamma:.3f}; order={order}; "
              f"epsilon_range=[{eps_grid[0]:.10f},{eps_grid[-1]:.10f}]")
        series = {}
        for points, steps in RESOLUTIONS:
            values = []
            for eps in eps_grid:
                mu, peak, det = max_growth(float(eps), gamma, order, points, steps)
                if det > DET_TOL:
                    raise AssertionError(f"determinant tolerance failed: {det}")
                values.append(mu)
                print(f"SAMPLE gamma={gamma:.3f}; eps={eps:.10f}; "
                      f"points={points}; steps={steps}; mu_max={mu:.12e}; "
                      f"peak={peak:.9f}; det_error={det:.3e}")
            diffs = np.diff(values)
            monotone = bool(np.all(diffs >= -1e-10))
            print(f"MONOTONIC gamma={gamma:.3f}; points={points}; steps={steps}; "
                  f"nondecreasing={monotone}; min_increment={np.min(diffs):.12e}; "
                  f"max_increment={np.max(diffs):.12e}")
            series[(points,steps)] = np.asarray(values)
        coarse = series[RESOLUTIONS[0]]
        fine = series[RESOLUTIONS[1]]
        delta = np.abs(fine-coarse)
        print(f"RESOLUTION gamma={gamma:.3f}; max_abs_difference={np.max(delta):.12e}; "
              f"mean_abs_difference={np.mean(delta):.12e}")
        for cutoff in CUTOFFS:
            crossings = {}
            for res, vals in series.items():
                idx = np.flatnonzero(vals > cutoff)
                crossings[res] = None if len(idx)==0 else float(eps_grid[idx[0]])
            print(f"CUTOFF gamma={gamma:.3f}; cutoff={cutoff:.1e}; "
                  f"first_sample_above_coarse={crossings[RESOLUTIONS[0]]}; "
                  f"first_sample_above_fine={crossings[RESOLUTIONS[1]]}")
    print("OK: local amplitude monotonicity/resolution audit completed.")
    print("LIMIT: finite frequency windows and discrete amplitude samples; no continuous boundary is certified.")


if __name__ == "__main__":
    main()
