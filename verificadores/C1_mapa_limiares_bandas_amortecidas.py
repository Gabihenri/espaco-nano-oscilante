#!/usr/bin/env python3
"""Coarse epsilon-threshold maps for damped secondary Mathieu tongues."""
from __future__ import annotations
import numpy as np

EPSILONS = tuple(float(x) for x in np.arange(0.05, 0.501, 0.05))
GAMMAS = (0.01, 0.02, 0.03, 0.04, 0.05)
ORDERS = (2, 3, 4)
POINTS = 801
STEPS = 512
THRESHOLD = 1e-6
DET_TOL = 5e-10
HALF_WIDTH = {2: 0.12, 3: 0.06, 4: 0.04}


def exponent_q(omega: float, eps: float, gamma: float) -> tuple[float, float]:
    w02 = 1.0-gamma*gamma
    period = 2*np.pi/omega
    h = period/STEPS
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    for j in range(STEPS):
        nu2 = w02+eps*np.cos(omega*(j+0.5)*h)
        if nu2 <= 0:
            raise AssertionError("non-positive transformed squared frequency")
        nu = float(np.sqrt(nu2))
        cs, sn = float(np.cos(nu*h)), float(np.sin(nu*h))
        p, q, r, s = cs, sn/nu, -nu*sn, cs
        a, b, c, d = p*a+q*c, p*b+q*d, r*a+s*c, r*b+s*d
    tr = a+d
    if abs(tr) <= 2:
        mu_y = 0.0
    else:
        radius = 0.5*(abs(tr)+np.sqrt(tr*tr-4))
        mu_y = float(np.log(radius)/period)
    return mu_y-gamma, abs(a*d-b*c-1.0)


def scan(eps: float, gamma: float, order: int) -> tuple[float,float,float,float]:
    center = 2*np.sqrt(1-gamma*gamma)/order
    half = HALF_WIDTH[order]
    freqs = np.linspace(center-half, center+half, POINTS)
    best_mu, best_freq, det_error = -np.inf, float(freqs[0]), 0.0
    for omega in freqs:
        mu, de = exponent_q(float(omega), eps, gamma)
        det_error = max(det_error, de)
        if mu > best_mu:
            best_mu, best_freq = mu, float(omega)
    return best_mu, best_freq, det_error, center


def main() -> None:
    for gamma in GAMMAS:
        for order in ORDERS:
            first = None
            rows = []
            for eps in EPSILONS:
                mu, peak, det, center = scan(eps, gamma, order)
                if det > DET_TOL:
                    raise AssertionError("transformed monodromy determinant failed")
                unstable = mu > THRESHOLD
                rows.append((eps, mu, peak, det))
                if unstable and first is None:
                    first = eps
                print(f"gamma={gamma:.3f}; order={order}; epsilon={eps:.3f}; "
                      f"max_mu_q={mu:.10e}; peak={peak:.9f}; "
                      f"unstable={int(unstable)}; det_error={det:.3e}")
            print(f"THRESHOLD gamma={gamma:.3f}; order={order}; "
                  f"first_epsilon_on_grid={first}; "
                  f"last_stable={max((x[0] for x in rows if x[1] <= THRESHOLD), default=None)}")
    print("OK: coarse damped threshold map completed.")
    print("CAUTION: first unstable epsilon is a grid bracket, not a continuous threshold.")


if __name__ == "__main__":
    main()
