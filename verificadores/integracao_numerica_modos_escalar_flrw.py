#!/usr/bin/env python3
"""Integra fundo FLRW e modos Q para V(chi)=m^2 chi^2/2.

Unidades M_Pl=m=1; a(0)=1, chi(0)=1, chi_dot(0)=0.
Dependencias: numpy, scipy.
"""
import numpy as np
from scipy.integrate import solve_ivp

MPL = 1.0
MASS = 1.0
T0, TF = 0.0, 30.0
RTOL, ATOL, MAX_STEP = 1e-9, 1e-11, 1e-2
K_MODES = (0.0, 1.0, 3.0, 10.0)


def hubble(chi, chi_dot):
    radicand = (chi_dot**2 + MASS**2 * chi**2) / (6.0 * MPL**2)
    if radicand <= 0:
        raise ValueError("H^2 nao positivo: ramo FLRW em expansao deixou de ser regular.")
    return np.sqrt(radicand)


def background_rhs(t, y):
    a, chi, chi_dot = y
    H = hubble(chi, chi_dot)
    return (a * H, chi_dot, -3.0 * H * chi_dot - MASS**2 * chi)


def background_quantities(t, solution):
    a, chi, chi_dot = solution.sol(t)
    H = hubble(chi, chi_dot)
    H_dot = -chi_dot**2 / (2.0 * MPL**2)
    chi_ddot = -3.0 * H * chi_dot - MASS**2 * chi
    derivative_term = (
        3.0 * chi_dot**2
        + 2.0 * chi_dot * chi_ddot / H
        - chi_dot**2 * H_dot / H**2
    )
    M_Q_sq = MASS**2 - derivative_term / MPL**2
    return a, chi, chi_dot, H, M_Q_sq


def integrate_mode(k, background):
    def mode_rhs(t, y):
        Q, Q_dot = y
        a, _, _, H, M_Q_sq = background_quantities(t, background)
        omega_sq = k**2 / a**2 + M_Q_sq
        return (Q_dot, -3.0 * H * Q_dot - omega_sq * Q)

    return solve_ivp(
        mode_rhs, (T0, TF), (1.0, 0.0),
        rtol=RTOL, atol=ATOL, max_step=MAX_STEP, dense_output=True
    )


def main():
    background = solve_ivp(
        background_rhs, (T0, TF), (1.0, 1.0, 0.0),
        rtol=RTOL, atol=ATOL, max_step=MAX_STEP, dense_output=True
    )
    if not background.success:
        raise RuntimeError(background.message)

    grid = np.linspace(T0, TF, 3001)
    residuals = []
    mq_values = []
    for t in grid:
        a, chi, chi_dot, H, M_Q_sq = background_quantities(t, background)
        rho = 0.5 * chi_dot**2 + 0.5 * MASS**2 * chi**2
        friedmann_residual = H**2 - rho / (3.0 * MPL**2)
        residuals.append(abs(friedmann_residual))
        mq_values.append(M_Q_sq)

    max_residual = max(residuals)
    if max_residual > 1e-10:
        raise AssertionError(f"Restricao de Friedmann falhou: {max_residual}")

    mq_values = np.asarray(mq_values)
    t_min = grid[int(np.argmin(mq_values))]
    t_max = grid[int(np.argmax(mq_values))]
    print(f"PASS: integracao do fundo; max |residuo Friedmann|={max_residual:.3e}")
    print(f"min M_Q^2={mq_values.min():.6f} em t={t_min:.3f}")
    print(f"max M_Q^2={mq_values.max():.6f} em t={t_max:.3f}")

    for k in K_MODES:
        mode = integrate_mode(k, background)
        if not mode.success:
            raise RuntimeError(f"Falha no modo k={k}: {mode.message}")
        q = mode.sol(grid)[0]
        print(
            f"k={k:g}: min Q={q.min():.6f}, "
            f"max Q={q.max():.6f}, Q(Tf)={q[-1]:.6f}"
        )

    print("ESCOPO: condicoes iniciais ilustrativas; nao e espectro quantico nem prova de estabilidade global.")


if __name__ == "__main__":
    main()
