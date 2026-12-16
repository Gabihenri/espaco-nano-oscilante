#!/usr/bin/env python3
"""Refine detected damped Mathieu tongue thresholds by epsilon bisection."""
from __future__ import annotations
import numpy as np

CASES = ((0.01, 2, 0.25, 0.30), (0.01, 3, 0.45, 0.50),
         (0.02, 2, 0.35, 0.40), (0.03, 2, 0.45, 0.50))
HALF_WIDTH = {2: 0.12, 3: 0.06}
THRESHOLD = 1e-6
DET_TOL = 5e-10


def scan(eps: float, gamma: float, order: int,
         points: int, steps: int) -> tuple[float, float, float]:
    center = 2.0*np.sqrt(1.0-gamma*gamma)/order
    freqs = np.linspace(center-HALF_WIDTH[order],
                        center+HALF_WIDTH[order], points)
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
    radius = 0.5*(np.abs(tr[hyper]) +
                  np.sqrt(tr[hyper]*tr[hyper]-4.0))
    mu_y[hyper] = np.log(radius)/period[hyper]
    mu_q = mu_y-gamma
    det_error = float(np.max(np.abs(a*d-b*c-1.0)))
    idx = int(np.argmax(mu_q))
    return float(mu_q[idx]), float(freqs[idx]), det_error


def main() -> None:
    for gamma, order, lo0, hi0 in CASES:
        lo, hi = lo0, hi0
        mu_lo, _, det_lo = scan(lo, gamma, order, 1601, 1024)
        mu_hi, _, det_hi = scan(hi, gamma, order, 1601, 1024)
        if not (mu_lo <= THRESHOLD < mu_hi):
            raise AssertionError(
                f"initial bracket failed: gamma={gamma}, order={order}, "
                f"mu_lo={mu_lo}, mu_hi={mu_hi}")
        if max(det_lo, det_hi) > DET_TOL:
            raise AssertionError("determinant tolerance failed at bracket")
        for iteration in range(1, 11):
            mid = 0.5*(lo+hi)
            mu, peak, det = scan(mid, gamma, order, 1601, 1024)
            if det > DET_TOL:
                raise AssertionError("determinant tolerance failed in bisection")
            if mu > THRESHOLD:
                hi = mid
            else:
                lo = mid
        print(f"REFINED gamma={gamma:.3f}; order={order}; "
              f"stable_below={lo:.10f}; unstable_at={hi:.10f}; "
              f"width={hi-lo:.3e}")
        for points, steps in ((1601, 512), (1601, 2048), (3201, 1024)):
            mu_lo, peak_lo, det1 = scan(lo, gamma, order, points, steps)
            mu_hi, peak_hi, det2 = scan(hi, gamma, order, points, steps)
            if max(det1, det2) > DET_TOL:
                raise AssertionError("convergence determinant tolerance failed")
            print(f"CHECK gamma={gamma:.3f}; order={order}; "
                  f"points={points}; steps={steps}; "
                  f"mu_stable={mu_lo:.10e}; mu_unstable={mu_hi:.10e}; "
                  f"peak_stable={peak_lo:.9f}; peak_unstable={peak_hi:.9f}; "
                  f"det_error={max(det1,det2):.3e}")
            if not (mu_lo <= THRESHOLD < mu_hi):
                print("CAUTION: bracket classification changed at this resolution")
    print("OK: damped threshold refinement completed.")
    print("CAUTION: bisection refines only the detected local brackets and finite windows.")



if __name__ == "__main__":
    main()
