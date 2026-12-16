#!/usr/bin/env python3
"""Adaptive-resolution search for damped Mathieu secondary tongues."""
from __future__ import annotations
import numpy as np

GAMMAS = (0.01, 0.02, 0.03, 0.04, 0.05)
ORDERS = (3, 4)
EPSILONS = tuple(round(x, 3) for x in np.arange(0.10, 0.801, 0.05))
WINDOW = {3: 0.10, 4: 0.055}
POINTS = 3201
STEPS = 1024
THRESHOLD = 1e-6
DET_TOL = 5e-10


def scan(eps: float, gamma: float, order: int) -> tuple[float, float, float]:
    center = 2.0*np.sqrt(1.0-gamma*gamma)/order
    freqs = np.linspace(center-WINDOW[order], center+WINDOW[order], POINTS)
    period = 2.0*np.pi/freqs
    h = period/STEPS
    a = np.ones(POINTS); b = np.zeros(POINTS)
    c = np.zeros(POINTS); d = np.ones(POINTS)
    for j in range(STEPS):
        phase = freqs*(j+0.5)*h
        nu2 = 1.0-gamma*gamma+eps*np.cos(phase)
        if np.any(nu2 <= 0.0):
            raise AssertionError("non-positive transformed squared frequency")
        nu = np.sqrt(nu2)
        cs = np.cos(nu*h); sn = np.sin(nu*h)
        p, q, r, s = cs, sn/nu, -nu*sn, cs
        a, b, c, d = p*a+q*c, p*b+q*d, r*a+s*c, r*b+s*d
    tr = a+d
    mu_y = np.zeros(POINTS)
    hyper = np.abs(tr) > 2.0
    radius = 0.5*(np.abs(tr[hyper])+np.sqrt(tr[hyper]**2-4.0))
    mu_y[hyper] = np.log(radius)/period[hyper]
    mu_q = mu_y-gamma
    det_error = float(np.max(np.abs(a*d-b*c-1.0)))
    idx = int(np.argmax(mu_q))
    return float(mu_q[idx]), float(freqs[idx]), det_error


def main() -> None:
    detected = 0
    for gamma in GAMMAS:
        for order in ORDERS:
            previous = None
            for eps in EPSILONS:
                mu, peak, det = scan(eps, gamma, order)
                if det > DET_TOL:
                    raise AssertionError(f"determinant failure gamma={gamma} order={order}")
                unstable = mu > THRESHOLD
                if unstable and previous is None:
                    print(f"FIRST_DETECTED gamma={gamma:.3f}; order={order}; "
                          f"epsilon={eps:.3f}; mu={mu:.10e}; peak={peak:.9f}")
                    detected += 1
                elif unstable and previous is not None and not previous[1]:
                    print(f"TRANSITION gamma={gamma:.3f}; order={order}; "
                          f"stable_epsilon={previous[0]:.3f}; unstable_epsilon={eps:.3f}; "
                          f"mu={mu:.10e}; peak={peak:.9f}")
                previous = (eps, unstable)
            if previous is not None and not previous[1]:
                print(f"NO_DETECTION gamma={gamma:.3f}; order={order}; "
                      f"epsilon_max={EPSILONS[-1]:.3f}")
    print(f"SUMMARY first-detected cases={detected}; gamma_count={len(GAMMAS)}; "
          f"orders={ORDERS}; eps_max={EPSILONS[-1]:.3f}; "
          f"points={POINTS}; steps={STEPS}")
    print("OK: adaptive-resolution damped secondary-band scan completed.")
    print("CAUTION: finite frequency windows and epsilon grid; no-detection is not nonexistence.")


if __name__ == "__main__":
    main()
