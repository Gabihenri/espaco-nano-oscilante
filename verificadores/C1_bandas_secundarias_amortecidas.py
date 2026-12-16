#!/usr/bin/env python3
"""Damped secondary Mathieu tongues via q=e^{-gamma t}y transformation."""
from __future__ import annotations
import numpy as np

EPSILONS = (0.20, 0.30)
GAMMAS = (0.01, 0.03, 0.05)
ORDERS = (2, 3, 4)
POINTS = 1601
STEPS = 1024
THRESHOLD = 1e-6
DET_TOL = 5e-10


def floquet_y(omega: float, eps: float, gamma: float,
              steps: int) -> tuple[float, float]:
    # y'' + [1-gamma^2 + eps*cos(Omega*t)] y = 0
    w02 = 1.0-gamma*gamma
    period = 2*np.pi/omega
    h = period/steps
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    for j in range(steps):
        nu2 = w02 + eps*np.cos(omega*(j+0.5)*h)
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
    return mu_y-gamma, float(a*d-b*c)


def main() -> None:
    for eps in EPSILONS:
        for gamma in GAMMAS:
            w_eff = float(np.sqrt(1-gamma*gamma))
            for n in ORDERS:
                center = 2*w_eff/n
                half = {2: 0.08, 3: 0.035, 4: 0.02}[n]
                freqs = np.linspace(center-half, center+half, POINTS)
                mus = np.empty(POINTS)
                det_error = 0.0
                for i, omega in enumerate(freqs):
                    mus[i], det = floquet_y(float(omega), eps, gamma, STEPS)
                    det_error = max(det_error, abs(det-1.0))
                active = np.flatnonzero(mus > THRESHOLD)
                peak = int(np.argmax(mus))
                if det_error > DET_TOL:
                    raise AssertionError("transformed monodromy determinant failed")
                if active.size:
                    width = float(freqs[active[-1]]-freqs[active[0]])
                    lo, hi = float(freqs[active[0]]), float(freqs[active[-1]])
                else:
                    width, lo, hi = 0.0, None, None
                print(
                    f"epsilon={eps:.2f}; gamma={gamma:.2f}; order={n}; "
                    f"center={center:.9f}; peak={freqs[peak]:.9f}; "
                    f"max_mu_q={mus[peak]:.10e}; active={active.size}; "
                    f"band=({lo},{hi}); sampled_width={width:.10e}; "
                    f"det_error={det_error:.3e}"
                )
    print("OK: damped secondary scans and transformed determinant checks passed.")
    print("NOTE: finite windows and threshold do not establish global stability boundaries.")


if __name__ == "__main__":
    main()
