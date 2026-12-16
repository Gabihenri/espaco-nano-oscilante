#!/usr/bin/env python3
"""Refine adaptive-scan brackets with wider frequency windows."""
from __future__ import annotations
import numpy as np

CASES = (
    (0.01, 3, 0.45, 0.50), (0.01, 4, 0.60, 0.65),
    (0.02, 3, 0.60, 0.65), (0.02, 4, 0.75, 0.80),
    (0.03, 3, 0.70, 0.75), (0.04, 3, 0.75, 0.80),
)
WINDOW = {3: 0.16, 4: 0.10}
THRESHOLD = 1e-6
DET_TOL = 5e-10


def scan(eps: float, gamma: float, order: int,
         points: int, steps: int) -> tuple[float, float, float]:
    center = 2.0*np.sqrt(1.0-gamma*gamma)/order
    freqs = np.linspace(center-WINDOW[order], center+WINDOW[order], points)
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
    det = float(np.max(np.abs(a*d-b*c-1.0)))
    idx = int(np.argmax(mu_q))
    return float(mu_q[idx]), float(freqs[idx]), det


def main() -> None:
    for gamma, order, lo0, hi0 in CASES:
        lo, hi = lo0, hi0
        mlo, plo, dlo = scan(lo, gamma, order, 6401, 2048)
        mhi, phi, dhi = scan(hi, gamma, order, 6401, 2048)
        if max(dlo, dhi) > DET_TOL:
            raise AssertionError("determinant tolerance failed")
        if not (mlo <= THRESHOLD < mhi):
            print(f"REJECT_BRACKET gamma={gamma:.3f}; order={order}; "
                  f"mu_lo={mlo:.10e}; mu_hi={mhi:.10e}; "
                  f"peak_lo={plo:.9f}; peak_hi={phi:.9f}; "
                  "wider_window_changed_classification")
            continue
        for _ in range(12):
            mid = 0.5*(lo+hi)
            mm, _, dm = scan(mid, gamma, order, 6401, 2048)
            if dm > DET_TOL:
                raise AssertionError("determinant tolerance failed in bisection")
            if mm > THRESHOLD:
                hi = mid
            else:
                lo = mid
        print(f"WIDE_REFINED gamma={gamma:.3f}; order={order}; "
              f"stable_below={lo:.10f}; unstable_at={hi:.10f}; "
              f"width={hi-lo:.3e}")
        for points, steps in ((3201,1024),(6401,2048)):
            ml, pl, dl = scan(lo,gamma,order,points,steps)
            mh, ph, dh = scan(hi,gamma,order,points,steps)
            if max(dl,dh)>DET_TOL:
                raise AssertionError("determinant tolerance failed in check")
            print(f"CHECK gamma={gamma:.3f}; order={order}; "
                  f"points={points}; steps={steps}; "
                  f"mu_stable={ml:.10e}; mu_unstable={mh:.10e}; "
                  f"peak_stable={pl:.9f}; peak_unstable={ph:.9f}; "
                  f"det_error={max(dl,dh):.3e}")
            if not (ml <= THRESHOLD < mh):
                print("CAUTION: endpoint classification changed with resolution")
    print("OK: wide-window threshold refinement completed.")
    print("CAUTION: finite windows and threshold criterion remain operational.")


if __name__ == "__main__":
    main()
