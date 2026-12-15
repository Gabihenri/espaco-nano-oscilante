#!/usr/bin/env python3
"""Time evolution and conservation of differences between FLRW quantum states.

The common adiabatic subtraction cancels between states. We therefore
integrate the exact state-minus-reference mode stress integrands directly.
Background: a(eta)=eta**2, m=1, eta in [1, 2].
"""
import numpy as np
from scipy.integrate import simpson

from integral_renormalizada_escalar_flrw import integrate_modes

K_MAX = 20.0
DK = 0.05
ETA_MIN = 1.0
ETA_MAX = 2.0
K_C = 2.0
STATES = tuple(
    (b, phase)
    for b in (0.1, 0.3)
    for phase in (0.0, np.pi / 2.0, np.pi)
)


def bogoliubov(y, ks, amplitude, phase):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    beta = amplitude * np.exp(-(ks / K_C) ** 2) * np.exp(1j * phase)
    alpha = np.sqrt(1.0 + np.abs(beta) ** 2)
    vt = alpha * v + beta * np.conjugate(v)
    vpt = alpha * vp + beta * np.conjugate(vp)
    return np.concatenate((vt, vpt))


def exact_integrands(eta, ks, y):
    nk = len(ks)
    v, vp = y[:nk], y[nk:]
    a = eta**2
    h = 2.0 / eta
    omega2 = ks**2 + a**2
    c = ks**2 / 3.0 + a**2
    covd = vp - h * v
    prefactor = ks**2 / (4.0 * np.pi**2 * a**4)
    rho = prefactor * (np.abs(covd)**2 + omega2 * np.abs(v)**2)
    pressure = prefactor * (np.abs(covd)**2 - c * np.abs(v)**2)
    return rho, pressure


def state_difference(eta, ks, y_reference, amplitude, phase):
    y_state = bogoliubov(y_reference, ks, amplitude, phase)
    rho_ref, p_ref = exact_integrands(eta, ks, y_reference)
    rho_state, p_state = exact_integrands(eta, ks, y_state)
    return (
        float(simpson(rho_state - rho_ref, x=ks)),
        float(simpson(p_state - p_ref, x=ks)),
    )


def calculate_history(n_time):
    ks, sol, _ = integrate_modes(
        K_MAX, DK, ETA_MAX, dense_output=True
    )
    etas = np.linspace(ETA_MIN, ETA_MAX, n_time)
    history = {}
    max_wronskian = 0.0
    for b, phase in STATES:
        drhos, dpressures = [], []
        for eta in etas:
            y = sol.sol(eta)
            nk = len(ks)
            v, vp = y[:nk], y[nk:]
            w = v * np.conjugate(vp) - np.conjugate(v) * vp
            max_wronskian = max(
                max_wronskian, float(np.max(np.abs(w - 1j)))
            )
            drho, dp = state_difference(eta, ks, y, b, phase)
            drhos.append(drho)
            dpressures.append(dp)
        history[(b, phase)] = (
            np.asarray(drhos), np.asarray(dpressures)
        )
    return etas, history, max_wronskian


def conservation_error(etas, history):
    hconf = 2.0 / etas
    worst = 0.0
    per_state = {}
    for key, (rho, pressure) in history.items():
        derivative = np.gradient(rho, etas, edge_order=2)
        term_a = derivative
        term_b = 3.0 * hconf * (rho + pressure)
        residual = term_a + term_b
        scale = np.maximum(
            np.maximum(np.abs(term_a), np.abs(term_b)), 1e-14
        )
        # Exclude endpoints where one-sided differentiation is less accurate.
        rel = np.abs(residual[2:-2]) / scale[2:-2]
        value = float(np.max(rel))
        per_state[key] = value
        worst = max(worst, value)
    return worst, per_state


def main():
    print("State-difference evolution on a(eta)=eta^2, m=1")
    print(f"eta=[{ETA_MIN},{ETA_MAX}], K={K_MAX}, dk={DK}, k_c={K_C}")
    print("Common adiabatic subtraction cancels; exact differences integrated.")

    etas_coarse, coarse, w1 = calculate_history(81)
    etas_fine, fine, w2 = calculate_history(161)
    if not np.array_equal(etas_coarse, etas_fine[::2]):
        raise AssertionError("Time grids are not nested as expected")

    err_coarse, _ = conservation_error(etas_coarse, coarse)
    err_fine, per_state = conservation_error(etas_fine, fine)
    print(f"Max Wronskian error: {max(w1,w2):.3e}")
    print(f"Max relative conservation residual, 81 points: {err_coarse:.3e}")
    print(f"Max relative conservation residual, 161 points: {err_fine:.3e}")
    print("Per-state fine-grid conservation residuals:")
    for (b, phase), value in per_state.items():
        print(f"  b={b:.1f}, theta={phase/np.pi:.2f}pi: {value:.3e}")

    # Check that every state difference is resolved and evolves.
    for key, (rho, pressure) in fine.items():
        if max(np.max(np.abs(rho)), np.max(np.abs(pressure))) < 1e-8:
            raise AssertionError(f"Unresolved state difference: {key}")
        if np.ptp(rho) < 1e-8 or np.ptp(pressure) < 1e-8:
            raise AssertionError(f"Expected temporal evolution not resolved: {key}")

    # Nested-grid interpolation-free comparison at shared eta values.
    max_time_refinement = 0.0
    for key in STATES:
        for idx, name in ((0, "rho"), (1, "p")):
            coarse_values = coarse[key][idx]
            fine_values = fine[key][idx][::2]
            scale = max(float(np.max(np.abs(fine_values))), 1e-12)
            rel = float(np.max(np.abs(coarse_values - fine_values)) / scale)
            max_time_refinement = max(max_time_refinement, rel)
            print(f"TIME GRID {key} {name}: relative difference={rel:.3e}")

    if max(w1, w2) > 1e-8:
        raise AssertionError("Canonical Wronskian condition failed")
    if err_fine > 2e-2:
        raise AssertionError(f"Conservation residual too large: {err_fine:.3e}")
    if err_fine >= err_coarse:
        raise AssertionError("Conservation residual did not improve on refinement")
    if max_time_refinement > 2e-3:
        raise AssertionError(f"Time-grid refinement failed: {max_time_refinement:.3e}")

    print("\nSelected temporal samples (fine grid):")
    for target in (1.0, 1.2, 1.5, 2.0):
        i = int(np.argmin(np.abs(etas_fine - target)))
        print(f"eta={etas_fine[i]:.2f}")
        for key in STATES:
            rho, pressure = fine[key]
            print(f"  b={key[0]:.1f}, theta={key[1]/np.pi:.2f}pi: "
                  f"delta_rho={rho[i]:+.8e}, delta_p={pressure[i]:+.8e}")

    print("\nPASS: time evolution, nested-grid refinement, canonical Wronskian,")
    print("      and relative conservation residual improve with refinement.")
    print("LIMIT: one prescribed FLRW background and selected Gaussian states;")
    print("       no exact Hadamard proof, absolute vacuum energy, or backreaction.")


if __name__ == "__main__":
    main()
