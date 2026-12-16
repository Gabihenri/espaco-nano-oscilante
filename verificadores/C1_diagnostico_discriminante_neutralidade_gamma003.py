#!/usr/bin/env python3
"""Diagnóstico por ponto do discriminante e da neutralidade dos multiplicadores C1."""
import numpy as np
from scipy.integrate import solve_ivp

GAMMA = 0.03
EPSILONS = np.array([
    0.7120757568125, 0.7120757812250, 0.7120758056375,
    0.7120758300500, 0.7120758544625,
])
OMEGAS = np.linspace(0.63808, 0.63817, 81)
RTOL, ATOL = 2.3e-13, 2.3e-14
SUBDIVISIONS = 2500
LIOUVILLE_TOL = 2e-10


def monodromy(eps, omega):
    period = 2.0 * np.pi / omega
    def rhs(t, y):
        x = y.reshape(2, 2)
        a = np.array([[0.0, 1.0],
                      [-(1.0 + eps * np.cos(omega * t)), -2.0 * GAMMA]])
        return (a @ x).reshape(4)
    sol = solve_ivp(rhs, (0.0, period), np.eye(2).reshape(4),
                    method="DOP853", rtol=RTOL, atol=ATOL,
                    max_step=period / SUBDIVISIONS)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:, -1].reshape(2, 2), period


def brackets(x, y):
    # Registra zeros exatos como raízes isoladas e mudanças de sinal como brackets.
    out = []
    for i in range(len(x) - 1):
        if y[i] == 0.0:
            out.append((x[i], x[i]))
        elif y[i] * y[i + 1] < 0.0:
            out.append((x[i], x[i + 1]))
    if y[-1] == 0.0:
        out.append((x[-1], x[-1]))
    return out


def main():
    all_crossings = 0
    global_min_discriminant = float("inf")
    global_max_discriminant = -float("inf")
    global_max_growth = -float("inf")
    global_min_growth = float("inf")
    global_max_liouville = 0.0

    for eps in EPSILONS:
        discriminants, growth, dominant_moduli, subdominant_moduli = [], [], [], []
        det_errors = []
        for omega in OMEGAS:
            matrix, period = monodromy(float(eps), float(omega))
            det = float(np.linalg.det(matrix))
            expected = float(np.exp(-2.0 * GAMMA * period))
            det_errors.append(abs(det - expected))
            vals = np.linalg.eigvals(matrix)
            vals = sorted(vals, key=lambda z: abs(z), reverse=True)
            radius = abs(vals[0])
            discriminants.append(float(np.trace(matrix)**2 - 4.0 * det))
            growth.append(float(np.log(radius) / period))
            dominant_moduli.append(float(abs(vals[0])))
            subdominant_moduli.append(float(abs(vals[1])))

        d = np.asarray(discriminants)
        g = np.asarray(growth)
        dm, sm = np.asarray(dominant_moduli), np.asarray(subdominant_moduli)
        if max(det_errors) > LIOUVILLE_TOL:
            raise AssertionError(f"Liouville failed: {max(det_errors):.3e}")
        roots = brackets(OMEGAS, g)
        all_crossings += len(roots)
        global_min_discriminant = min(global_min_discriminant, float(d.min()))
        global_max_discriminant = max(global_max_discriminant, float(d.max()))
        global_max_growth = max(global_max_growth, float(g.max()))
        global_min_growth = min(global_min_growth, float(g.min()))
        global_max_liouville = max(global_max_liouville, max(det_errors))
        print(
            f"ROW eps={eps:.13f}; D_min={d.min():.9e}; D_max={d.max():.9e}; "
            f"complex_points={int(np.count_nonzero(d < -1e-12))}; "
            f"growth_min={g.min():.9e}; growth_max={g.max():.9e}; "
            f"dominant_modulus_min={dm.min():.12e}; dominant_modulus_max={dm.max():.12e}; "
            f"subdominant_modulus_min={sm.min():.12e}; "
            f"neutral_brackets={len(roots)}; brackets={roots}; "
            f"max_Liouville={max(det_errors):.3e}"
        )

    print(
        f"SUMMARY neutral_brackets={all_crossings}; "
        f"D_global_min={global_min_discriminant:.9e}; "
        f"D_global_max={global_max_discriminant:.9e}; "
        f"growth_global_min={global_min_growth:.9e}; "
        f"growth_global_max={global_max_growth:.9e}; "
        f"max_Liouville={global_max_liouville:.3e}"
    )
    print("LIMIT: sign-change brackets on a finite frequency grid; no claim about unobserved roots or global stability topology.")


if __name__ == "__main__":
    main()
