#!/usr/bin/env python3
"""Convergence of state-to-state stress-tensor differences.

The same adiabatic subtraction is used for both states. It therefore cancels
pointwise in the difference of renormalized integrands. We test momentum
cutoff and Simpson-grid convergence without interpreting absolute scheme-
dependent vacuum values as observables.
"""
import numpy as np
from scipy.integrate import simpson

from integral_renormalizada_escalar_flrw import (
    integrate_modes,
    renormalized_integrands,
)

ETA_STAR = 1.2
K_C = 2.0
STATES = (
    (0.1, 0.0),
    (0.1, np.pi / 2.0),
    (0.1, np.pi),
    (0.3, 0.0),
    (0.3, np.pi / 2.0),
    (0.3, np.pi),
)


def state_vector(y, ks, amplitude, phase):
    nk = len(ks)
    if amplitude == 0.0:
        return y
    v, vp = y[:nk], y[nk:]
    beta = amplitude * np.exp(-(ks / K_C) ** 2) * np.exp(1j * phase)
    alpha = np.sqrt(1.0 + np.abs(beta) ** 2)
    vt = alpha * v + beta * np.conjugate(v)
    vpt = alpha * vp + beta * np.conjugate(vp)
    return np.concatenate((vt, vpt))


def state_differences(ks, y, eta=ETA_STAR):
    y0 = y
    rho0, p0 = renormalized_integrands(eta, ks, y0)
    results = {}
    max_w = 0.0
    nk = len(ks)
    for b, phase in STATES:
        ys = state_vector(y0, ks, b, phase)
        v, vp = ys[:nk], ys[nk:]
        wronskian = v * np.conjugate(vp) - np.conjugate(v) * vp
        max_w = max(max_w, float(np.max(np.abs(wronskian - 1j))))
        r, p = renormalized_integrands(eta, ks, ys)
        # Common adiabatic counterterms cancel exactly in these differences.
        dr = simpson(r - rho0, x=ks)
        dp = simpson(p - p0, x=ks)
        results[(b, phase)] = (float(dr), float(dp))
    return results, max_w


def main():
    print("State-difference convergence: a(eta)=eta^2, m=1, eta*=1.2")
    print("beta_k=b exp[-(k/2)^2] exp(i theta); same subtraction in both states")

    # Mesh refinement at a common cutoff.
    mesh_results = {}
    for dk in (0.1, 0.05, 0.025):
        ks, sol, _ = integrate_modes(20.0, dk, ETA_STAR, dense_output=False)
        values, werr = state_differences(ks, sol.y[:, -1])
        mesh_results[dk] = values
        print(f"\nMESH K=20, dk={dk:g}, Wronskian error={werr:.3e}")
        for (b, phase), (dr, dp) in values.items():
            print(f"b={b:.1f}, theta={phase/np.pi:.2f}pi: "
                  f"delta_rho={dr:+.10e}, delta_p={dp:+.10e}")
        if werr > 1e-8:
            raise AssertionError(f"Wronskian error at dk={dk}: {werr:.3e}")

    coarse, nominal, fine = (mesh_results[x] for x in (0.1, 0.05, 0.025))
    max_mesh_rel = 0.0
    for key in STATES:
        for index, label in ((0, "rho"), (1, "p")):
            ref = fine[key][index]
            denom = max(abs(ref), 1e-12)
            e_nom = abs(nominal[key][index] - ref) / denom
            e_coarse = abs(coarse[key][index] - ref) / denom
            max_mesh_rel = max(max_mesh_rel, e_nom)
            print(f"MESH ERROR {key} {label}: "
                  f"coarse={e_coarse:.3e}, nominal={e_nom:.3e}")
    if max_mesh_rel > 2e-3:
        raise AssertionError(f"Mesh refinement did not converge: {max_mesh_rel:.3e}")

    # Cutoff scan from a single, finest reference grid. All cutoffs align
    # exactly with the dk=0.05 lattice.
    ks, sol, _ = integrate_modes(40.0, 0.05, ETA_STAR, dense_output=False)
    y = sol.y[:, -1]
    nk = len(ks)
    y0rho, y0p = renormalized_integrands(ETA_STAR, ks, y)
    print("\nCUTOFF SCAN K=12,16,20,24,32,40 with dk=0.05")
    cutoff_results = {}
    for cutoff in (12, 16, 20, 24, 32, 40):
        n = int(round(cutoff / 0.05))
        kpart = ks[:n + 1]
        vals = {}
        for b, phase in STATES:
            ys = state_vector(y, ks, b, phase)
            rs, ps = renormalized_integrands(ETA_STAR, ks, ys)
            dr = simpson((rs - y0rho)[:n + 1], x=kpart)
            dp = simpson((ps - y0p)[:n + 1], x=kpart)
            vals[(b, phase)] = (float(dr), float(dp))
        cutoff_results[cutoff] = vals
        print(f"K={cutoff:2d}: " + "; ".join(
            f"b={b:.1f},th={ph/np.pi:.2f}pi:"
            f"({vals[(b,ph)][0]:+.6e},{vals[(b,ph)][1]:+.6e})"
            for b, ph in STATES
        ))

    ref = cutoff_results[40]
    max_cutoff_rel = 0.0
    for cutoff in (12, 16, 20, 24, 32):
        for key in STATES:
            for index, label in ((0, "rho"), (1, "p")):
                value, reference = cutoff_results[cutoff][key][index], ref[key][index]
                rel = abs(value - reference) / max(abs(reference), 1e-12)
                max_cutoff_rel = max(max_cutoff_rel, rel)
        max_rel_at_cutoff = max(
            abs(cutoff_results[cutoff][key][i] - ref[key][i])
            / max(abs(ref[key][i]), 1e-12)
            for key in STATES for i in (0, 1)
        )
        print(f"MAX RELATIVE CUTOFF DIFFERENCE K={cutoff}: "
              f"{max_rel_at_cutoff:.3e}")

    # Gaussian excitations are already negligible at K=12.
    beta12 = 0.3 * np.exp(-(12.0 / K_C) ** 2)
    if beta12 > 1e-15:
        raise AssertionError(f"UV excitation tail at K=12 is not negligible: {beta12:.3e}")
    if max_cutoff_rel > 2e-6:
        raise AssertionError(f"Cutoff convergence failed: {max_cutoff_rel:.3e}")

    print(f"\nPASS: mesh convergence (max nominal error {max_mesh_rel:.3e}),")
    print(f"      cutoff convergence (max K<40 difference {max_cutoff_rel:.3e}),")
    print(f"      Gaussian UV tail |beta(12)|={beta12:.3e}.")
    print("LIMIT: convergence of state differences only; not a full Hadamard")
    print("       proof, not an absolute scheme-independent vacuum energy,")
    print("       and not semiclassical backreaction.")


if __name__ == "__main__":
    main()
