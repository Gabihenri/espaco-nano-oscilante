#!/usr/bin/env python3
"""Refinamento local e teste de sensibilidade da janela C1, gamma=0.03."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

GAMMA = 0.03
EPSILONS = np.linspace(0.7120757568125, 0.7120758544625, 5)
OMEGAS = np.linspace(0.63808, 0.63817, 81)
BASELINE = [
    (0.638115389800969, 0.638134318831466),
    (0.638111829283012, 0.638137874957092),
    (0.638109050825033, 0.638140649023263),
    (0.638106692045996, 0.638143003410226),
    (0.638104605816973, 0.638145085247279),
]
DET_TOL = 2e-10


def monodromy(eps, omega, rtol=2.3e-13, atol=2.3e-14, subdivisions=4000):
    period = 2 * np.pi / omega

    def rhs(t, y):
        matrix = y.reshape(2, 2)
        system = np.array([[0.0, 1.0],
                           [-(1.0 + eps * np.cos(omega * t)), -2.0 * GAMMA]])
        return (system @ matrix).reshape(4)

    solution = solve_ivp(
        rhs, (0.0, period), np.eye(2).reshape(4), method="DOP853",
        rtol=rtol, atol=atol, max_step=period / subdivisions
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    matrix = solution.y[:, -1].reshape(2, 2)
    liouville_error = abs(np.linalg.det(matrix) - np.exp(-2 * GAMMA * period))
    if liouville_error > DET_TOL:
        raise AssertionError(f"Liouville error {liouville_error:.3e}")
    radius = float(np.max(np.abs(np.linalg.eigvals(matrix))))
    return float(np.log(radius) / period), float(liouville_error)


def components(mask):
    return int(np.sum(mask & ~np.r_[False, mask[:-1]]))


def boundary(eps, left, right, rtol, atol, subdivisions):
    return brentq(
        lambda w: monodromy(eps, w, rtol, atol, subdivisions)[0],
        left, right, xtol=1e-14, rtol=1e-14
    )


def main():
    widths = []
    max_delta = 0.0
    max_det = 0.0
    for index, eps in enumerate(EPSILONS):
        growth = []
        determinants = []
        for omega in OMEGAS:
            mu, det_error = monodromy(float(eps), float(omega))
            growth.append(mu)
            determinants.append(det_error)
        growth = np.asarray(growth)
        unstable = growth > 0
        if components(unstable) != 1 or unstable[0] or unstable[-1]:
            raise AssertionError(
                f"eps={eps:.13f}: expected one interior component; "
                f"got {components(unstable)}"
            )
        indices = np.flatnonzero(unstable)
        first, last = int(indices[0]), int(indices[-1])
        left = boundary(float(eps), float(OMEGAS[first - 1]),
                        float(OMEGAS[first]), 2.3e-13, 2.3e-14, 4000)
        right = boundary(float(eps), float(OMEGAS[last]),
                         float(OMEGAS[last + 1]), 2.3e-13, 2.3e-14, 4000)
        # Independently recompute each neutral boundary with tighter integration.
        left_tight = boundary(float(eps), float(OMEGAS[first - 1]),
                              float(OMEGAS[first]), 5e-14, 5e-15, 8000)
        right_tight = boundary(float(eps), float(OMEGAS[last]),
                               float(OMEGAS[last + 1]), 5e-14, 5e-15, 8000)
        delta = max(abs(left - left_tight), abs(right - right_tight))
        max_delta = max(max_delta, delta)
        max_det = max(max_det, max(determinants))
        if delta > 2e-9:
            raise AssertionError(f"tolerance sensitivity too large: {delta:.3e}")
        if abs(left - BASELINE[index][0]) > 2e-8 or abs(right - BASELINE[index][1]) > 2e-8:
            raise AssertionError("local refined boundary disagrees with prior coarse scan")
        width = right - left
        widths.append(width)
        print(
            f"ROW eps={eps:.13f}; unstable_grid_points={len(indices)}; "
            f"left={left:.15f}; right={right:.15f}; width={width:.12e}; "
            f"tight_delta={delta:.3e}; max_det={max(determinants):.3e}"
        )
    if any(b <= a for a, b in zip(widths, widths[1:])):
        raise AssertionError("window width is not increasing across sampled amplitudes")
    print(
        f"SUMMARY local_omega=[{OMEGAS[0]:.8f},{OMEGAS[-1]:.8f}], "
        f"grid={len(OMEGAS)}, amplitudes={len(EPSILONS)}, "
        f"max_tolerance_shift={max_delta:.3e}, max_Liouville_error={max_det:.3e}"
    )
    print("OK: local boundary refinement and integration-tolerance sensitivity passed.")
    print("LIMIT: this is a local numerical robustness test, not a global Floquet classification.")


if __name__ == "__main__":
    main()
