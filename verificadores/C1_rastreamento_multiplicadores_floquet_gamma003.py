#!/usr/bin/env python3
"""Rastreamento contínuo dos dois multiplicadores de Floquet em C1, gamma=0.03.

A associação entre pontos vizinhos minimiza o custo total das duas permutações.
Perto de autovalores coincidentes a associação pode ser intrinsecamente ambígua;
o verificador mede e reporta essa ambiguidade em vez de a ocultar.
"""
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
PRODUCT_REL_TOL = 2e-9
AMBIGUITY_REL_TOL = 1e-5


def monodromy(eps, omega):
    period = 2.0 * np.pi / omega

    def rhs(t, y):
        x = y.reshape(2, 2)
        a = np.array([
            [0.0, 1.0],
            [-(1.0 + eps * np.cos(omega * t)), -2.0 * GAMMA],
        ])
        return (a @ x).reshape(4)

    sol = solve_ivp(
        rhs, (0.0, period), np.eye(2).reshape(4),
        method="DOP853", rtol=RTOL, atol=ATOL,
        max_step=period / SUBDIVISIONS,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    matrix = sol.y[:, -1].reshape(2, 2)
    return matrix, period


def ordered_initial(values):
    # Convenção determinística: parte imaginária decrescente e depois real.
    return np.array(sorted(values, key=lambda z: (-z.imag, z.real)), dtype=complex)


def track_pair(previous, current):
    direct = abs(previous[0] - current[0]) + abs(previous[1] - current[1])
    swapped = abs(previous[0] - current[1]) + abs(previous[1] - current[0])
    scale = max(1.0, direct, swapped)
    ambiguity = abs(direct - swapped) / scale
    if swapped < direct:
        return current[::-1], ambiguity, "swap"
    return current, ambiguity, "direct"


def main():
    global_max_det = 0.0
    global_max_product_rel = 0.0
    global_min_assignment_margin = float("inf")
    total_ambiguous = 0
    total_real_to_complex = 0
    total_complex_to_real = 0

    for eps in EPSILONS:
        tracked = []
        discriminants = []
        det_errors = []
        product_errors = []
        determinants = []
        ambiguities = []
        swaps = 0

        for omega in OMEGAS:
            matrix, period = monodromy(float(eps), float(omega))
            determinant = float(np.linalg.det(matrix))
            expected_det = float(np.exp(-2.0 * GAMMA * period))
            det_error = abs(determinant - expected_det)
            if det_error > LIOUVILLE_TOL:
                raise AssertionError(f"Liouville failed: {det_error:.3e}")

            raw = np.linalg.eigvals(matrix)
            product_error = abs(raw[0] * raw[1] - determinant) / max(1.0, abs(determinant))
            if product_error > PRODUCT_REL_TOL:
                raise AssertionError(f"Eigenvalue product failed: {product_error:.3e}")

            if not tracked:
                pair = ordered_initial(raw)
                ambiguity = 1.0
            else:
                pair, ambiguity, choice = track_pair(tracked[-1], raw)
                swaps += int(choice == "swap")

            tracked.append(pair)
            discriminants.append(float(np.trace(matrix) ** 2 - 4.0 * determinant))
            det_errors.append(det_error)
            product_errors.append(product_error)
            determinants.append(determinant)
            ambiguities.append(ambiguity)

        tracked = np.asarray(tracked)
        discriminants = np.asarray(discriminants)
        det_errors = np.asarray(det_errors)
        product_errors = np.asarray(product_errors)
        determinants = np.asarray(determinants)
        ambiguities = np.asarray(ambiguities)

        # The tracked pair must preserve the characteristic polynomial's determinant.
        tracked_product_error = float(np.max(np.abs(
            tracked[:, 0] * tracked[:, 1] - determinants
        ) / np.maximum(1.0, np.abs(determinants))))
        if tracked_product_error > PRODUCT_REL_TOL:
            raise AssertionError(f"Tracked product inconsistency: {tracked_product_error:.3e}")

        # Count transitions between real-spectrum and complex-conjugate regimes.
        complex_mask = discriminants < -1e-12
        real_mask = discriminants > 1e-12
        transitions = int(np.count_nonzero(complex_mask[1:] != complex_mask[:-1]))
        total_real_to_complex += int(np.count_nonzero(real_mask[:-1] & complex_mask[1:]))
        total_complex_to_real += int(np.count_nonzero(complex_mask[:-1] & real_mask[1:]))

        # A small assignment margin flags a near-degeneracy where labels are not robust.
        ambiguous = int(np.count_nonzero(ambiguities[1:] < AMBIGUITY_REL_TOL))
        total_ambiguous += ambiguous
        global_max_det = max(global_max_det, float(np.max(det_errors)))
        global_max_product_rel = max(global_max_product_rel, float(np.max(product_errors)))
        if len(ambiguities) > 1:
            global_min_assignment_margin = min(
                global_min_assignment_margin, float(np.min(ambiguities[1:]))
            )

        min_gap = float(np.min(np.abs(tracked[:, 0] - tracked[:, 1])))
        max_modulus_gap = float(np.max(np.abs(np.abs(tracked[:, 0]) - np.abs(tracked[:, 1]))))
        print(
            f"ROW eps={eps:.13f}; swaps={swaps}; ambiguous_steps={ambiguous}; "
            f"discriminant_transitions={transitions}; min_eigenvalue_gap={min_gap:.6e}; "
            f"max_modulus_gap={max_modulus_gap:.6e}; "
            f"max_Liouville={np.max(det_errors):.3e}; "
            f"max_product_rel={np.max(product_errors):.3e}; "
f"tracked_product_rel={tracked_product_error:.3e}; "
            f"lambda1_start={tracked[0,0].real:.9e}{tracked[0,0].imag:+.3e}i; "
            f"lambda1_end={tracked[-1,0].real:.9e}{tracked[-1,0].imag:+.3e}i; "
            f"lambda2_start={tracked[0,1].real:.9e}{tracked[0,1].imag:+.3e}i; "
            f"lambda2_end={tracked[-1,1].real:.9e}{tracked[-1,1].imag:+.3e}i"
        )

    print(
        f"SUMMARY amplitudes={len(EPSILONS)}; omega_points={len(OMEGAS)}; "
        f"total_ambiguous_steps={total_ambiguous}; "
        f"real_to_complex={total_real_to_complex}; complex_to_real={total_complex_to_real}; "
        f"max_Liouville={global_max_det:.3e}; "
        f"max_eigenvalue_product_rel={global_max_product_rel:.3e}; "
        f"min_assignment_margin={global_min_assignment_margin:.3e}"
    )
    print("OK: both multipliers tracked with determinant and product controls; validated script revision.")
    print("LIMIT: local finite grid; near-degenerate labels may be ambiguous; no global branch classification.")


if __name__ == "__main__":
    main()
