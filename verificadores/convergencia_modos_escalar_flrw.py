#!/usr/bin/env python3
"""Convergence study for scalar FLRW background and Q_k modes.

Units: M_Pl=m=1. Requires numpy and scipy.
"""
import numpy as np
from scipy.integrate import solve_ivp

T0, TF = 0.0, 30.0
CHI0_VALUES = (0.5, 1.0, 2.0, 3.0)
K_MODES = (0.0, 1.0, 3.0, 10.0)
SAMPLES = 12001
CONFIGS = (
    ("coarse", 1e-7, 1e-9, 0.04),
    ("nominal", 1e-9, 1e-11, 0.01),
    ("refined", 1e-11, 1e-13, 0.005),
)
MQ_TOL = Q_TOL = 2e-6


def hubble(chi, pi):
    h2 = (pi*pi + chi*chi)/6.0
    if h2 <= 0.0:
        raise ValueError("H^2 must remain positive on the expanding branch")
    return float(np.sqrt(h2))


def run_case(chi0, rtol, atol, max_step):
    def bg_rhs(_t, y):
        a, chi, pi = y
        H = hubble(chi, pi)
        return (a*H, pi, -3.0*H*pi-chi)

    bg = solve_ivp(bg_rhs, (T0, TF), (1.0, chi0, 0.0),
                   rtol=rtol, atol=atol, max_step=max_step, dense_output=True)
    if not bg.success:
        raise RuntimeError(bg.message)

    def quantities(t):
        a, chi, pi = bg.sol(t)
        H = hubble(chi, pi)
        pi_dot = -3.0*H*pi-chi
        H_dot = -pi*pi/2.0
        dterm = 3.0*pi*pi + 2.0*pi*pi_dot/H - pi*pi*H_dot/(H*H)
        mq2 = 1.0-dterm
        rho = 0.5*pi*pi+0.5*chi*chi
        return float(a), H, float(mq2), float(H*H-rho/3.0)

    grid = np.linspace(T0, TF, SAMPLES)
    bg_values = [quantities(float(t)) for t in grid]
    mq = np.array([v[2] for v in bg_values])
    friedmann_residual = max(abs(v[3]) for v in bg_values)
    if friedmann_residual > 1e-10:
        raise AssertionError(f"Friedmann residual {friedmann_residual:.3e}")

    # Integrate all four modes in one vector system to reduce solver overhead.
    initial = np.zeros(2*len(K_MODES))
    initial[::2] = 1.0

    def modes_rhs(t, y):
        a, H, mq2, _ = quantities(t)
        out = np.empty_like(y)
        for index, k in enumerate(K_MODES):
            q, qdot = y[2*index:2*index+2]
            out[2*index] = qdot
            out[2*index+1] = -3.0*H*qdot-(k*k/(a*a)+mq2)*q
        return out

    modes = solve_ivp(modes_rhs, (T0, TF), initial, rtol=rtol, atol=atol,
                      max_step=max_step, dense_output=True)
    if not modes.success:
        raise RuntimeError(modes.message)
    qgrid = modes.sol(grid)
    amplification = {
        k: (float(np.max(np.abs(qgrid[2*i]))), float(qgrid[2*i, -1]))
        for i, k in enumerate(K_MODES)
    }
    return {
        "mq_min": float(mq.min()),
        "t_mq_min": float(grid[mq.argmin()]),
        "mq_max": float(mq.max()),
        "t_mq_max": float(grid[mq.argmax()]),
        "friedmann_residual": friedmann_residual,
        "modes": amplification,
    }


def main():
    print("M_Pl=m=1; t=[0,30]; a0=1; chi_dot0=0; Qk0=1; Qdotk0=0")
    for chi0 in CHI0_VALUES:
        results = {}
        print(f"\nchi0={chi0:g}")
        for name, rtol, atol, max_step in CONFIGS:
            result = run_case(chi0, rtol, atol, max_step)
            results[name] = result
            print(f"  {name:7s}: min(MQ2)={result['mq_min']:.12f} "
                  f"at t={result['t_mq_min']:.5f}; "
                  f"max|Q|=" + ", ".join(
                      f"k={k:g}:{result['modes'][k][0]:.12f}" for k in K_MODES))
        coarse, refined = results["coarse"], results["refined"]
        d_mq = abs(coarse["mq_min"]-refined["mq_min"])
        d_q = max(abs(coarse["modes"][k][0]-refined["modes"][k][0])
                  for k in K_MODES)
        print(f"  coarse-refined: delta min(MQ2)={d_mq:.3e}; "
              f"max delta max|Q|={d_q:.3e}")
        if d_mq > MQ_TOL or d_q > Q_TOL:
            raise AssertionError("Convergence threshold exceeded")
    print("\nPASS: coarse/refined differences stay below configured tolerances.")
    print("Finite numerical evidence only; not a proof of global or physical stability.")


if __name__ == "__main__":
    main()
