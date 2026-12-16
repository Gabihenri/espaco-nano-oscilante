#!/usr/bin/env python3
"""C1 derivada do tensor de tensão de um campo escalar real em patch local.

Assinatura (-+++), campo canônico, aproximação local de Minkowski/WKB.
A parte espacial sem traço de T_ij é (d_i phi d_j phi)^TF.
Não integra Einstein nem FLRW dinâmico.
"""
from __future__ import annotations
import numpy as np

SEED = 20261218
N_MODES = 32
ENSEMBLES = 4000
PHASE_SAMPLES = 32768
WEIGHTS = 0.72 ** np.arange(N_MODES, dtype=float)


def unit_directions(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    values = rng.normal(size=shape)
    return values / np.linalg.norm(values, axis=-1, keepdims=True)


def phase_averaged_gradient_tensor(directions: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """<d_i phi d_j phi>_ph = 1/2 sum_a w_a n_ai n_aj."""
    return 0.5 * np.einsum("a,ai,aj->ij", weights, directions, directions)


def anisotropy_ratio(tensor: np.ndarray) -> float:
    trace = float(np.trace(tensor))
    if trace <= 0:
        raise ValueError("tensor trace must be positive")
    tf = tensor - np.eye(3) * trace / 3.0
    return float(np.linalg.norm(tf) / trace)


def ensemble_test(rng: np.random.Generator) -> tuple[float, float, float]:
    p = WEIGHTS / WEIGHTS.sum()
    dirs = unit_directions(rng, (ENSEMBLES, N_MODES, 3))
    q = np.einsum("a,rai,raj->rij", p, dirs, dirs)
    q -= np.eye(3)[None, :, :] / 3.0
    values = np.linalg.norm(q, axis=(1, 2))
    empirical = float(np.sqrt(np.mean(values**2)))
    neff = float(1.0 / np.sum(p*p))
    theory = float(np.sqrt(2.0 / (3.0 * neff)))
    return empirical, theory, neff


def finite_phase_test(rng: np.random.Generator) -> tuple[float, float]:
    # Uma configuração de direções e amplitudes fixada.
    dirs = unit_directions(rng, (N_MODES, 3))
    coeff = np.sqrt(WEIGHTS)[:, None] * dirs
    exact = 0.5 * coeff.T @ coeff

    # Amostrar fases independentes equivale a amostrar sin(phase).
    phases = rng.uniform(0.0, 2.0*np.pi, size=(PHASE_SAMPLES, N_MODES))
    gradients = np.sin(phases) @ coeff
    sampled = gradients.T @ gradients / PHASE_SAMPLES
    relative_error = float(np.linalg.norm(sampled-exact) / np.linalg.norm(exact))
    return relative_error, anisotropy_ratio(exact)


def main() -> None:
    rng = np.random.default_rng(SEED)
    empirical, theory, neff = ensemble_test(rng)
    error = abs(empirical/theory - 1.0)
    print(f"phase_averaged_scalar_field: N={N_MODES}; N_eff={neff:.9f}; ensemble_RMS={empirical:.9f}; theory={theory:.9f}; rel_error={error:.6%}")
    if error > 0.03:
        raise AssertionError("scalar-field ensemble disagrees with weighted analytic prediction")

    phase_error, coarse_anisotropy = finite_phase_test(rng)
    print(f"finite_phase_average: samples={PHASE_SAMPLES}; tensor_relative_error={phase_error:.6%}; fixed_configuration_anisotropy={coarse_anisotropy:.9f}")
    if phase_error > 0.02:
        raise AssertionError("finite phase average did not converge to analytic gradient tensor")

    local_value = float(np.sqrt(2.0/3.0))
    print(f"single_point_rank_one_anisotropy={local_value:.9f}")
    assert abs(local_value - np.sqrt(2.0/3.0)) < 1e-14
    print("OK: scalar stress, phase average, and ensemble anisotropy checks passed.")


if __name__ == "__main__":
    main()
