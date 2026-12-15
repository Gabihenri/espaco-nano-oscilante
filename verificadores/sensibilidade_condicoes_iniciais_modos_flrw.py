#!/usr/bin/env python3
"""Sensitivity to classical initial data for scalar perturbation modes.

Units: M_Pl=m=1. Initial phase-space norm is
sqrt(Q(0)^2 + (Qdot(0)/m)^2); here m=1.
Requires NumPy and SciPy.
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
GAIN_TOL = 2e-6


def hubble(chi, pi):
    h2 = (pi*pi + chi*chi) / 6.0
    if h2 <= 0.0:
        raise ValueError("H^2 must remain positive on the expanding branch")
    return float(np.sqrt(h2))


def integrate_case(chi0, k, rtol, atol, max_step):
    def background_rhs(_t, y):
        a, chi, pi = y
        H = hubble(chi, pi)
        return (a*H, pi, -3.0*H*pi-chi)

    bg = solve_ivp(background_rhs, (T0, TF), (1.0, chi0, 0.0),
                    rtol=rtol, atol=atol, max_step=max_step, dense_output=True)
    if not bg.success:
        raise RuntimeError(bg.message)

    def coefficients(t):
        a, chi, pi = bg.sol(t)
        H = hubble(chi, pi)
        pi_dot = -3.0*H*pi-chi
        H_dot = -pi*pi/2.0
        derivative = 3.0*pi*pi + 2.0*pi*pi_dot/H - pi*pi*H_dot/(H*H)
        mq2 = 1.0-derivative
        rho = 0.5*pi*pi+0.5*chi*chi
        residual = H*H-rho/3.0
        return float(a), H, float(mq2), float(residual)

    # Columns of the fundamental matrix:
    # (Q0, Qdot0/m)=(1,0) and (0,1). Since m=1, Qdot0=1 in column 2.
    def mode_rhs(t, y):
        a, H, mq2, _ = coefficients(t)
        omega2 = k*k/(a*a)+mq2
        q1, p1, q2, p2 = y
        return (p1, -3.0*H*p1-omega2*q1,
                p2, -3.0*H*p2-omega2*q2)

    modes = solve_ivp(mode_rhs, (T0, TF), (1.0, 0.0, 0.0, 1.0),
                      rtol=rtol, atol=atol, max_step=max_step, dense_output=True)
    if not modes.success:
        raise RuntimeError(modes.message)

    grid = np.linspace(T0, TF, SAMPLES)
    values = [coefficients(float(t)) for t in grid]
    friedmann_residual = max(abs(v[3]) for v in values)
    if friedmann_residual > 1e-10:
        raise AssertionError(f"Friedmann residual {friedmann_residual:.3e}")

    q1, p1, q2, p2 = modes.sol(grid)
    # For any initial vector of Euclidean norm one in (Q0,Qdot0/m),
    # the largest possible |Q(t)| equals the Euclidean norm of this row.
    row_gain = np.sqrt(q1*q1+q2*q2)
    index = int(np.argmax(row_gain))
    return {
        "q1_max": float(np.max(np.abs(q1))),
        "q2_max": float(np.max(np.abs(q2))),
        "gain_max": float(row_gain[index]),
        "gain_time": float(grid[index]),
        "q1_final": float(q1[-1]),
        "q2_final": float(q2[-1]),
        "friedmann_residual": friedmann_residual,
    }


def main():
    print("M_Pl=m=1; t=[0,30]; initial norm sqrt(Q0^2+(Qdot0/m)^2)=1")
    for chi0 in CHI0_VALUES:
        print(f"\nchi0={chi0:g}")
        results = {}
        for name, rtol, atol, max_step in CONFIGS:
            results[name] = {
                k: integrate_case(chi0, k, rtol, atol, max_step)
                for k in K_MODES
            }
        for k in K_MODES:
            refined = results["refined"][k]
            coarse = results["coarse"][k]
            delta = abs(refined["gain_max"]-coarse["gain_max"])
            print(f"  k={k:g}: max|Q| for (1,0)="
                  f"{refined['q1_max']:.9f}; for (0,1)="
                  f"{refined['q2_max']:.9f}; arbitrary unit phase-space data="
                  f"{refined['gain_max']:.9f} at t={refined['gain_time']:.4f}; "
                  f"coarse-refined delta={delta:.3e}")
            if delta > GAIN_TOL:
                raise AssertionError("Initial-data gain failed convergence")
        max_residual = max(
            results["refined"][k]["friedmann_residual"] for k in K_MODES
        )
        print(f"  max Friedmann residual={max_residual:.3e}")

    print("\nPASS: initial-data gain converges within configured tolerance.")
    print("The phase-space norm is a declared classical convention, not a quantum vacuum or observable spectrum.")


if __name__ == "__main__":
    main()
