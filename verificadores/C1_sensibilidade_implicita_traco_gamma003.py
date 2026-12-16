#!/usr/bin/env python3
"""Sensibilidade implícita das fronteiras antiperiódicas via função de traço.

Diferenças centrais em três escalas; comparação com secantes dos cinco
pontos de amplitude previamente homologados. Não é uma prova global.
"""
import numpy as np
from scipy.integrate import solve_ivp

GAMMA = 0.03
CASES = [
    (0.7120757568125, 0.638115389800634, 0.638134318831805),
    (0.7120757812250, 0.638111829283100, 0.638137874957222),
    (0.7120758056375, 0.638109050824825, 0.638140649023045),
    (0.7120758300500, 0.638106692045759, 0.638143003410261),
    (0.7120758544625, 0.638104605816882, 0.638145085247088),
]
EPS_STEPS = (2.0e-8, 1.0e-8, 5.0e-9)
OMEGA_STEPS = (2.0e-7, 1.0e-7, 5.0e-8)
RTOL, ATOL, SUBDIVISIONS = 5.75e-14, 5.75e-15, 5000
MAX_SLOPE_SPREAD = 3.0e-2


def trace_function(eps, omega):
    period = 2.0 * np.pi / omega

    def rhs(t, flat):
        matrix = flat.reshape(2, 2)
        a = np.array([[0.0, 1.0],
                      [-(1.0 + eps * np.cos(omega * t)), -2.0 * GAMMA]])
        return (a @ matrix).reshape(4)

    sol = solve_ivp(rhs, (0.0, period), np.eye(2).reshape(4),
                    method="DOP853", rtol=RTOL, atol=ATOL,
                    max_step=period / SUBDIVISIONS)
    if not sol.success:
        raise RuntimeError(sol.message)
    matrix = sol.y[:, -1].reshape(2, 2)
    det_error = abs(np.linalg.det(matrix) - np.exp(-2.0 * GAMMA * period))
    if det_error > 2e-10:
        raise AssertionError(f"Liouville residual {det_error:.3e}")
    return float(np.trace(matrix) + 1.0 + np.exp(-2.0 * GAMMA * period)), det_error


def implicit_slope(eps, omega, he, hw):
    fp, lp = trace_function(eps + he, omega)
    fm, lm = trace_function(eps - he, omega)
    gp, lgp = trace_function(eps, omega + hw)
    gm, lgm = trace_function(eps, omega - hw)
    fe = (fp - fm) / (2.0 * he)
    fw = (gp - gm) / (2.0 * hw)
    if abs(fw) < 1e-10:
        raise AssertionError(f"F_omega muito pequeno: {fw:.3e}")
    return -fe / fw, fe, fw, max(lp, lm, lgp, lgm)


def main():
    rows = []
    for i, (eps, left, right) in enumerate(CASES):
        for side, omega in (("LEFT", left), ("RIGHT", right)):
            estimates = []
            for he, hw in zip(EPS_STEPS, OMEGA_STEPS):
                slope, fe, fw, liouville = implicit_slope(eps, omega, he, hw)
                estimates.append(slope)
                print(
                    f"DERIV eps={eps:.13f}; side={side}; omega={omega:.15f}; "
                    f"h_eps={he:.1e}; h_omega={hw:.1e}; "
                    f"dOmega_deps={slope:.9e}; F_eps={fe:.9e}; "
                    f"F_omega={fw:.9e}; Liouville={liouville:.3e}"
                )
            spread = max(estimates) - min(estimates)
            scale = max(1.0, abs(float(np.mean(estimates))))
            relative_spread = spread / scale
            if relative_spread > MAX_SLOPE_SPREAD:
                raise AssertionError(
                    f"Derivada não convergente: eps={eps}, side={side}, "
                    f"relative spread={relative_spread:.3e}"
                )
            rows.append((eps, side, float(np.mean(estimates)), relative_spread))

    # Secantes entre raízes vizinhas, para comparação independente e apenas
    # descritiva; a derivada implícita é avaliada nos pontos individuais.
    eps_values = np.array([c[0] for c in CASES])
    left_values = np.array([c[1] for c in CASES])
    right_values = np.array([c[2] for c in CASES])
    left_secants = np.diff(left_values) / np.diff(eps_values)
    right_secants = np.diff(right_values) / np.diff(eps_values)
    print("SECANTS LEFT " + ",".join(f"{v:.9e}" for v in left_secants))
    print("SECANTS RIGHT " + ",".join(f"{v:.9e}" for v in right_secants))
    print(
        f"SUMMARY roots={len(rows)}; stencils=3; "
        f"max_relative_stencil_spread={max(r[3] for r in rows):.3e}; "
        f"max_abs_slope={max(abs(r[2]) for r in rows):.9e}"
    )
    print(
        "LIMIT: local finite-difference estimates at ten previously identified "
        "roots; agreement with secants does not establish global boundary "
        "completeness, differentiability, or a physical law."
    )


if __name__ == "__main__":
    main()
