#!/usr/bin/env python3
"""Refina por bisseção as dez fronteiras neutras C1 previamente detectadas."""
import numpy as np
from scipy.integrate import solve_ivp

GAMMA = 0.03
CASES = [
    (0.7120757568125, (0.638114875, 0.638116000), (0.638134000, 0.638135125)),
    (0.7120757812250, (0.638111500, 0.638112625), (0.638137375, 0.638138500)),
    (0.7120758056375, (0.638108125, 0.638109250), (0.638139625, 0.638140750)),
    (0.7120758300500, (0.638105875, 0.638107000), (0.638143000, 0.638144125)),
    (0.7120758544625, (0.638103625, 0.638104750), (0.638144125, 0.638145250)),
]
CONFIGS = {
    "base": (2.3e-13, 2.3e-14, 2500),
    "strict": (5.75e-14, 5.75e-15, 5000),
}
ITERATIONS = 24
LIOUVILLE_TOL = 2e-10


def diagnostics(eps, omega, config):
    rtol, atol, subdivisions = config
    period = 2.0 * np.pi / omega

    def rhs(t, y):
        x = y.reshape(2, 2)
        a = np.array([[0.0, 1.0],
                      [-(1.0 + eps * np.cos(omega * t)), -2.0 * GAMMA]])
        return (a @ x).reshape(4)

    sol = solve_ivp(rhs, (0.0, period), np.eye(2).reshape(4),
                    method="DOP853", rtol=rtol, atol=atol,
                    max_step=period / subdivisions)
    if not sol.success:
        raise RuntimeError(sol.message)
    matrix = sol.y[:, -1].reshape(2, 2)
    det = float(np.linalg.det(matrix))
    expected = float(np.exp(-2.0 * GAMMA * period))
    liouville = abs(det - expected)
    disc = float(np.trace(matrix)**2 - 4.0 * det)
    if disc <= 0.0:
        raise AssertionError(f"Discriminante não positivo: {disc:.6e}")
    vals = np.linalg.eigvals(matrix)
    if np.max(np.abs(np.imag(vals))) > 2e-10:
        raise AssertionError(f"Multiplicadores não reais: {vals}")
    vals = sorted((float(np.real(v)) for v in vals), key=abs, reverse=True)
    dominant = vals[0]
    growth = float(np.log(abs(dominant)) / period)
    return growth, dominant, vals[1], disc, liouville


def bisect(eps, bracket, config):
    left, right = bracket
    gl = diagnostics(eps, left, config)[0]
    gr = diagnostics(eps, right, config)[0]
    if gl == 0.0:
        return left
    if gr == 0.0:
        return right
    if gl * gr >= 0.0:
        raise AssertionError(
            f"Bracket sem mudança estrita de sinal: eps={eps}, "
            f"[{left:.12f},{right:.12f}], mu=({gl:.4e},{gr:.4e})"
        )
    for _ in range(ITERATIONS):
        mid = 0.5 * (left + right)
        gm = diagnostics(eps, mid, config)[0]
        if gm == 0.0:
            return mid
        if gl * gm < 0.0:
            right, gr = mid, gm
        else:
            left, gl = mid, gm
    return 0.5 * (left + right)


def main():
    max_liouville = 0.0
    max_root_shift = 0.0
    for eps, left_bracket, right_bracket in CASES:
        for label, bracket in (("LEFT", left_bracket), ("RIGHT", right_bracket)):
            base_root = bisect(eps, bracket, CONFIGS["base"])
            strict_root = bisect(eps, bracket, CONFIGS["strict"])
            mu, dominant, subdominant, disc, liouville = diagnostics(
                eps, strict_root, CONFIGS["strict"]
            )
            max_liouville = max(max_liouville, liouville)
            shift = abs(strict_root - base_root)
            max_root_shift = max(max_root_shift, shift)
            if liouville > LIOUVILLE_TOL:
                raise AssertionError(f"Liouville falhou: {liouville:.3e}")
            if abs(mu) > 2e-11:
                raise AssertionError(f"Resíduo neutro excessivo: {mu:.3e}")
            if abs(abs(dominant) - 1.0) > 2e-10:
                raise AssertionError(f"|lambda_dom| != 1: {dominant}")
            if abs(dominant + 1.0) > 2e-8:
                raise AssertionError(f"Ramo neutro não é lambda=-1: {dominant}")
            print(
                f"ROOT eps={eps:.13f}; side={label}; "
                f"bracket=[{bracket[0]:.12f},{bracket[1]:.12f}]; "
                f"omega_base={base_root:.15f}; omega_strict={strict_root:.15f}; "
                f"shift={shift:.3e}; mu_strict={mu:.3e}; "
                f"lambda_dom={dominant:.12e}; lambda_sub={subdominant:.12e}; "
                f"D={disc:.9e}; Liouville={liouville:.3e}"
            )
    print(
        f"SUMMARY roots={2 * len(CASES)}; iterations_per_root={ITERATIONS}; "
        f"max_root_shift={max_root_shift:.3e}; "
        f"max_Liouville={max_liouville:.3e}"
    )
    print(
        "LIMIT: bisection refines only the ten previously observed sign-change "
        "brackets; it does not exclude additional roots, tangencies, or "
        "unresolved components outside these brackets."
    )


if __name__ == "__main__":
    main()
