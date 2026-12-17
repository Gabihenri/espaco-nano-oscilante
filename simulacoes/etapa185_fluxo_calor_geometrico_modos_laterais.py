#!/usr/bin/env python3
"""Spectral benchmark for geometric heat flow in a 3D conformal metric.

The conformal factor depends only on x, while the scalar is homogeneous in y,z.
Thus D_gamma^2 u = exp(-2 phi) (u_xx + phi_x u_x), with weighted measure
exp(3 phi) dx (per unit transverse coordinate area).
"""
from __future__ import annotations

import argparse
import json

import numpy as np
from scipy.sparse.linalg import expm_multiply


def fourier_derivative_matrix(n: int, length: float) -> np.ndarray:
    modes = np.fft.fftfreq(n, d=1.0 / n)
    transformed = np.fft.fft(np.eye(n), axis=0)
    derivative = np.fft.ifft(
        (1j * 2 * np.pi / length * modes)[:, None] * transformed, axis=0
    )
    return derivative.real


def run_case(n: int, eps: float, q: int, k: int, s: float) -> dict:
    length = 2 * np.pi
    x = np.arange(n) * length / n
    dx = length / n
    derivative = fourier_derivative_matrix(n, length)
    phi = eps * np.cos(k * x)
    weight = np.exp(3 * phi)

    # Conservative weak form: W A = -D^T K D, with
    # W=diag(exp(3 phi)), K=diag(exp(phi)).
    # It discretizes exp(-3 phi) d_x(exp(phi) d_x u).
    operator = (
        np.diag(np.exp(-3 * phi))
        @ (-derivative.T @ np.diag(np.exp(phi)) @ derivative)
    )
    initial = np.exp(1j * q * x)
    numerical = expm_multiply(s * operator, initial)

    # First-order Duhamel prediction for phi=eps*cos(kx).
    perturbative = np.exp(-s * q * q) * initial
    for sign in (+1, -1):
        p = q + sign * k
        coefficient = q * q - sign * q * k / 2
        denominator = p * p - q * q
        quotient = (
            (np.exp(-s * q * q) - np.exp(-s * p * p)) / denominator
            if denominator != 0
            else s * np.exp(-s * q * q)
        )
        perturbative += (
            eps * coefficient * quotient * np.exp(1j * p * x)
        )

    norm = lambda z: np.sqrt(dx * np.sum(np.abs(z) ** 2))
    relative_error = float(norm(numerical - perturbative) / norm(numerical))
    weighted_mass_drift = float(
        abs(dx * np.sum(weight * (numerical - initial)))
    )
    weighted_matrix = np.diag(weight)
    self_adjoint_defect = float(
        np.linalg.norm(weighted_matrix @ operator - operator.T @ weighted_matrix)
        / np.linalg.norm(weighted_matrix @ operator)
    )
    coefficients = np.fft.fft(numerical) / n
    sidebands = {
        str(p): [
            float(coefficients[p % n].real),
            float(coefficients[p % n].imag),
        ]
        for p in (q - k, q, q + k)
    }
    return {
        "N": n,
        "epsilon": eps,
        "q": q,
        "k": k,
        "s": s,
        "relative_first_order_error": relative_error,
        "weighted_mass_drift": weighted_mass_drift,
        "weighted_self_adjoint_defect": self_adjoint_defect,
        "fourier_coefficients_q_minus_k_q_q_plus_k": sidebands,
    }



def run_second_order_case(n: int, eps: float, q: int, k: int, s: float) -> dict:
    """Compare exact evolution with the second-order Duhamel expansion.

    For phi=eps*f, f=cos(kx), expand A(eps)=A0+eps*A1+eps**2*A2+O(eps**3).
    The block-triangular generator evolves u0, u1 and u2 simultaneously:
      u0' = A0 u0
      u1' = A0 u1 + A1 u0
      u2' = A0 u2 + A1 u1 + A2 u0
    so u(eps) ~= u0 + eps*u1 + eps**2*u2.
    """
    length = 2 * np.pi
    x = np.arange(n) * length / n
    derivative = fourier_derivative_matrix(n, length)
    f = np.cos(k * x)
    F = np.diag(f)
    F2 = np.diag(f * f)

    A0 = -(derivative.T @ derivative)
    B1 = -(derivative.T @ F @ derivative)
    B2 = -0.5 * (derivative.T @ F2 @ derivative)
    A1 = B1 - 3.0 * F @ A0
    A2 = B2 - 3.0 * F @ B1 + 4.5 * F2 @ A0

    zero = np.zeros_like(A0)
    generator = np.block([
        [A0, zero, zero],
        [A1, A0, zero],
        [A2, A1, A0],
    ])
    initial = np.exp(1j * q * x)
    stacked_initial = np.concatenate(
        [initial, np.zeros(n, dtype=complex), np.zeros(n, dtype=complex)]
    )
    stacked = expm_multiply(s * generator, stacked_initial)
    u0, u1, u2 = np.split(stacked, 3)
    second_order = u0 + eps * u1 + eps**2 * u2

    phi = eps * f
    exact_operator = (
        np.diag(np.exp(-3.0 * phi))
        @ (-derivative.T @ np.diag(np.exp(phi)) @ derivative)
    )
    exact = expm_multiply(s * exact_operator, initial)
    norm = lambda z: float(np.linalg.norm(z))
    return {
        "N": n,
        "epsilon": eps,
        "q": q,
        "k": k,
        "s": s,
        "relative_second_order_error": norm(exact - second_order) / norm(exact),
        "relative_first_order_error_from_same_expansion": (
            norm(exact - (u0 + eps * u1)) / norm(exact)
        ),
    }


def operator_expansion_remainder(n: int, eps: float, k: int) -> dict:
    """Measure the cubic remainder in the discrete operator expansion.

    Returns the Frobenius-relative norm of
    A(eps)-A0-eps*A1-eps**2*A2. This isolates the operator Taylor
    truncation from the subsequent semigroup/Krylov evolution.
    """
    length = 2 * np.pi
    x = np.arange(n) * length / n
    derivative = fourier_derivative_matrix(n, length)
    f = np.cos(k * x)
    F = np.diag(f)
    F2 = np.diag(f * f)
    A0 = -(derivative.T @ derivative)
    B1 = -(derivative.T @ F @ derivative)
    B2 = -0.5 * (derivative.T @ F2 @ derivative)
    A1 = B1 - 3.0 * F @ A0
    A2 = B2 - 3.0 * F @ B1 + 4.5 * F2 @ A0
    phi = eps * f
    exact = np.diag(np.exp(-3.0 * phi)) @ (
        -derivative.T @ np.diag(np.exp(phi)) @ derivative
    )
    remainder = exact - A0 - eps * A1 - eps**2 * A2
    return {
        "N": n,
        "epsilon": eps,
        "k": k,
        "relative_operator_remainder_frobenius": float(
            np.linalg.norm(remainder, ord="fro")
            / np.linalg.norm(exact, ord="fro")
        ),
    }



def run_energy_decay_case(
    n: int, eps: float, q: int, k: int, times: tuple[float, ...]
) -> dict:
    """Evaluate weighted L2 norm and weighted mass along the heat semigroup."""
    length = 2 * np.pi
    x = np.arange(n) * length / n
    dx = length / n
    derivative = fourier_derivative_matrix(n, length)
    phi = eps * np.cos(k * x)
    weight = np.exp(3.0 * phi)
    stiffness = np.diag(np.exp(phi))
    operator = np.diag(1.0 / weight) @ (
        -derivative.T @ stiffness @ derivative
    )
    initial = np.exp(1j * q * x)
    norms = []
    masses = []
    for s in times:
        evolved = expm_multiply(s * operator, initial)
        norms.append(float(np.sqrt(dx * np.sum(weight * np.abs(evolved) ** 2))))
        mass = dx * np.sum(weight * evolved)
        masses.append([float(mass.real), float(mass.imag)])
    return {
        "N": n,
        "epsilon": eps,
        "q": q,
        "k": k,
        "times": list(times),
        "weighted_l2_norms": norms,
        "weighted_masses": masses,
    }



def weighted_spectral_gap(n: int, eps: float, k: int) -> dict:
    """Return the first positive eigenvalue for an odd-point Fourier grid.

    Even-point real Fourier differentiation sets the Nyquist derivative to
    zero, adding a spurious null mode. Odd n avoids that extra kernel.
    """
    if n < 3 or n % 2 == 0:
        raise ValueError("weighted spectral gap requires an odd grid size n >= 3")
    length = 2 * np.pi
    x = np.arange(n) * length / n
    derivative = fourier_derivative_matrix(n, length)
    phi = eps * np.cos(k * x)
    weight = np.exp(3.0 * phi)
    stiffness = np.exp(phi)
    inv_sqrt_w = np.diag(weight ** -0.5)
    stiffness_matrix = np.diag(stiffness)
    symmetric_form = (
        inv_sqrt_w @ derivative.T @ stiffness_matrix @ derivative @ inv_sqrt_w
    )
    symmetric_form = 0.5 * (symmetric_form + symmetric_form.T)
    eigenvalues = np.linalg.eigvalsh(symmetric_form)
    zero_tolerance = max(1e-11, eigenvalues[-1] * 1e-12)
    zero_modes = int(np.count_nonzero(np.abs(eigenvalues) <= zero_tolerance))
    positive = eigenvalues[eigenvalues > zero_tolerance]
    if zero_modes != 1 or positive.size == 0:
        raise RuntimeError(
            f"expected exactly one constant null mode, found {zero_modes}"
        )
    return {
        "N": n,
        "nullity": zero_modes,
        "epsilon": eps,
        "k": k,
        "zero_eigenvalue_estimate": float(eigenvalues[0]),
        "weighted_spectral_gap": float(positive[0]),
        "largest_eigenvalue": float(eigenvalues[-1]),
    }


def weighted_poincare_quotient(
    vector: np.ndarray, n: int, eps: float, k: int
) -> float:
    """Compute the quotient on a valid odd-point Fourier grid."""
    if n < 3 or n % 2 == 0:
        raise ValueError("weighted Poincare quotient requires odd n >= 3")
    if vector.shape != (n,):
        raise ValueError("vector must have shape (n,)")
    length = 2 * np.pi
    x = np.arange(n) * length / n
    dx = length / n
    derivative = fourier_derivative_matrix(n, length)
    phi = eps * np.cos(k * x)
    weight = np.exp(3.0 * phi)
    stiffness = np.exp(phi)
    weighted_mean = np.sum(weight * vector) / np.sum(weight)
    centered = vector - weighted_mean
    numerator = dx * np.sum(stiffness * np.abs(derivative @ centered) ** 2)
    denominator = dx * np.sum(weight * np.abs(centered) ** 2)
    return float(numerator / denominator)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=128)
    parser.add_argument("--q", type=int, default=3)
    parser.add_argument("--k", type=int, default=2)
    parser.add_argument("--s", type=float, default=0.03)
    parser.add_argument(
        "--epsilons", type=float, nargs="+", default=[0.04, 0.02, 0.01]
    )
    args = parser.parse_args()
    results = [
        run_case(args.n, eps, args.q, args.k, args.s)
        for eps in args.epsilons
    ]
    ratios = [
        results[i]["relative_first_order_error"]
        / results[i + 1]["relative_first_order_error"]
        for i in range(len(results) - 1)
    ]
    print(
        json.dumps(
            {
                "model": (
                    "3D conformal metric with x-dependent conformal factor; "
                    "scalar homogeneous in transverse directions"
                ),
                "results": results,
                "successive_error_ratios_when_epsilon_halved": ratios,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
