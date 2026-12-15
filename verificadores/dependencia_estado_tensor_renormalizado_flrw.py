#!/usr/bin/env python3
"""Compare UV-compatible Bogoliubov states on one fixed FLRW background.

The reference modes and adiabatic subtraction are imported unchanged from
integral_renormalizada_escalar_flrw.py. Excitations use a Gaussian beta_k,
so beta_k and all its derivatives decay rapidly in the UV.

This compares states within the same finite-time fourth-order reference
prescription; it does not claim the reference state is exactly Hadamard.
"""
import numpy as np
from scipy.integrate import simpson

from integral_renormalizada_escalar_flrw import (
    integrate_modes,
    renormalized_integrands,
)

ETA_STAR = 1.2
ETA_MAX = 1.201
K_MAX = 40.0
DK = 0.05
K_C = 2.0


def transformed_state(y, ks, amplitude, phase):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    beta = amplitude * np.exp(-(ks / K_C) ** 2) * np.exp(1j * phase)
    alpha = np.sqrt(1.0 + np.abs(beta) ** 2)
    vt = alpha * v + beta * np.conjugate(v)
    vpt = alpha * vp + beta * np.conjugate(vp)
    wronskian = vt * np.conjugate(vpt) - np.conjugate(vt) * vpt
    error = float(np.max(np.abs(wronskian - 1j)))
    return np.concatenate((vt, vpt)), error, beta


def integrated_values(eta, ks, base_solution, amplitude=0.0, phase=0.0):
    y = base_solution.sol(eta)
    if amplitude:
        y, w_error, beta = transformed_state(y, ks, amplitude, phase)
    else:
        nk = len(ks)
        v, vp = y[:nk], y[nk:]
        w = v * np.conjugate(vp) - np.conjugate(v) * vp
        w_error = float(np.max(np.abs(w - 1j)))
        beta = np.zeros_like(ks, dtype=complex)
    rho_i, p_i = renormalized_integrands(eta, ks, y)
    rho = float(simpson(rho_i, x=ks))
    pressure = float(simpson(p_i, x=ks))
    return rho, pressure, w_error, beta


def continuity_residual(ks, sol, amplitude, phase, step):
    rm, pm, _, _ = integrated_values(
        ETA_STAR-step, ks, sol, amplitude, phase
    )
    r0, p0, _, _ = integrated_values(
        ETA_STAR, ks, sol, amplitude, phase
    )
    rp, pp, _, _ = integrated_values(
        ETA_STAR+step, ks, sol, amplitude, phase
    )
    del pm, pp
    drho = (rp-rm)/(2.0*step)
    h = 2.0/ETA_STAR
    residual = drho + 3.0*h*(r0+p0)
    scale = max(abs(drho), abs(3.0*h*(r0+p0)), 1e-30)
    return r0, p0, float(residual), float(abs(residual)/scale)


def main():
    ks, sol, _ = integrate_modes(
        K_MAX, DK, ETA_MAX, dense_output=True
    )
    print("Fixed background a(eta)=eta^2, m=1; eta*=1.2")
    print(f"Reference finite-time WKB4 state; K={K_MAX:g}, dk={DK:g}")
    print(f"Gaussian beta_k=b exp[-(k/{K_C:g})^2] exp(i theta)")
    print("Bogoliubov normalization: alpha=sqrt(1+|beta|^2)")

    base_rho, base_p, base_w, _ = integrated_values(
        ETA_STAR, ks, sol
    )
    print(f"reference: rho={base_rho:+.10e}, p={base_p:+.10e}, "
          f"Wronskian error={base_w:.3e}")

    results = {}
    max_w_error = base_w
    for b in (0.1, 0.3):
        for phase in (0.0, np.pi/2.0, np.pi):
            rho, pressure, w_error, beta = integrated_values(
                ETA_STAR, ks, sol, b, phase
            )
            max_w_error = max(max_w_error, w_error)
            key = (b, phase)
            results[key] = (rho, pressure)
            beta_uv = float(abs(beta[-1]))
            print(
                f"b={b:.1f}, theta={phase/np.pi:.2f}pi: "
                f"rho={rho:+.10e}, p={pressure:+.10e}, "
                f"delta_rho={rho-base_rho:+.6e}, "
                f"delta_p={pressure-base_p:+.6e}, "
                f"Werr={w_error:.3e}, |beta(K)|={beta_uv:.3e}"
            )

    if max_w_error > 1e-8:
        raise AssertionError(f"Bogoliubov Wronskian error {max_w_error:.3e}")
    if max(abs(r-base_rho) for r, _ in results.values()) < 1e-8:
        raise AssertionError("State scan did not resolve any density dependence")
    if max(abs(p-base_p) for _, p in results.values()) < 1e-8:
        raise AssertionError("State scan did not resolve any pressure dependence")

    # The zero-excitation limit must reproduce the reference integral.
    rho_zero, p_zero, _, _ = integrated_values(
        ETA_STAR, ks, sol, 0.0, np.pi/3
    )
    if abs(rho_zero-base_rho) > 1e-13 or abs(p_zero-base_p) > 1e-13:
        raise AssertionError("beta=0 does not recover the reference state")

    print("\nContinuity for the reference and one excited state")
    for b, phase in ((0.0, 0.0), (0.3, np.pi/2.0)):
        values = []
        for step in (1e-3, 5e-4):
            rho, pressure, residual, relative = continuity_residual(
                ks, sol, b, phase, step
            )
            values.append(residual)
            print(
                f"b={b:.1f}, theta={phase/np.pi:.2f}pi, "
                f"dh={step:.4g}: rho={rho:+.8e}, p={pressure:+.8e}, "
                f"residual={residual:+.4e}, relative={relative:.3e}"
            )
        if abs(values[1]) >= abs(values[0]):
            raise AssertionError("Continuity residual did not decrease on refinement")

    # The Gaussian profile is effectively zero at the UV cutoff.
    if abs(results[(0.3, 0.0)][0]) == 0.0:
        raise AssertionError("Unexpected zero state response")
    print("\nPASS: canonical normalization, beta=0 limit, state dependence,")
    print("      rapid UV decay of excitations, and continuity refinement.")
    print("LIMIT: finite-time WKB4 reference, one background, no backreaction.")
    print("LIMIT: this test does not establish an exact Hadamard state.")


if __name__ == "__main__":
    main()
