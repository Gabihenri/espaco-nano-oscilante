#!/usr/bin/env python3
"""Teste C1 generalizado: pesos espectrais e correlações direcionais."""
from __future__ import annotations
import numpy as np

SEED = 20261217
REPLICATES = 5000
N = 32
BATCH = 100


def directions(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    x = rng.normal(size=shape)
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def residual_rms(nvec: np.ndarray, weights: np.ndarray) -> np.ndarray:
    p = weights / np.sum(weights)
    tensor = np.einsum("a,bri,brj->bij", p, nvec, nvec) if False else None
    # nvec shape: (replicas, modes, 3)
    tensor = np.einsum("a,rai,raj->rij", p, nvec, nvec)
    tensor -= np.eye(3)[None, :, :] / 3.0
    return np.linalg.norm(tensor, axis=(1, 2))


def run_independent(rng: np.random.Generator, weights: np.ndarray) -> np.ndarray:
    out = []
    for start in range(0, REPLICATES, BATCH):
        b = min(BATCH, REPLICATES - start)
        nvec = directions(rng, (b, len(weights), 3))
        out.append(residual_rms(nvec, weights))
    return np.concatenate(out)


def run_paired_identical(rng: np.random.Generator, weights: np.ndarray) -> np.ndarray:
    assert len(weights) % 2 == 0
    out = []
    for start in range(0, REPLICATES, BATCH):
        b = min(BATCH, REPLICATES - start)
        base = directions(rng, (b, len(weights)//2, 3))
        nvec = np.repeat(base, 2, axis=1)
        out.append(residual_rms(nvec, weights))
    return np.concatenate(out)


def theory_independent(weights: np.ndarray) -> float:
    p = weights / np.sum(weights)
    return float(np.sqrt((2.0 / 3.0) * np.sum(p*p)))


def main() -> None:
    rng = np.random.default_rng(SEED)
    # Espectro hierárquico: pesos positivos, normalizados internamente.
    weights = 0.72 ** np.arange(N, dtype=float)
    values = run_independent(rng, weights)
    empirical = float(np.sqrt(np.mean(values**2)))
    predicted = theory_independent(weights)
    neff = float(np.sum(weights)**2 / np.sum(weights**2))
    err = abs(empirical / predicted - 1.0)
    print(f"independent_weighted: N={N}; N_eff={neff:.9f}; rms={empirical:.9f}; theory={predicted:.9f}; rel_error={err:.6%}")
    if err > 0.03:
        raise AssertionError("weighted independent ensemble disagrees with analytic prediction")

    # Cada par tem direções idênticas: 32 contribuições, mas apenas 16
    # direções independentes. A fórmula de covariância prevê o fator 2.
    equal = np.ones(N)
    paired = run_paired_identical(rng, equal)
    paired_emp = float(np.sqrt(np.mean(paired**2)))
    paired_theory = float(np.sqrt(2.0 / (3.0 * (N//2))))
    paired_err = abs(paired_emp / paired_theory - 1.0)
    naive = float(np.sqrt(2.0 / (3.0 * N)))
    print(f"paired_correlated: N={N}; independent_directions={N//2}; rms={paired_emp:.9f}; theory={paired_theory:.9f}; naive_independent_N={naive:.9f}; rel_error={paired_err:.6%}")
    if paired_err > 0.03:
        raise AssertionError("paired correlated ensemble disagrees with analytic prediction")
    if paired_emp < 1.3 * naive:
        raise AssertionError("correlations did not produce the predicted anisotropy increase")
    print("OK: effective mode count and pair-correlation correction reproduced.")


if __name__ == "__main__":
    main()
