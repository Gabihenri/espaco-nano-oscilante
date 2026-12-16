#!/usr/bin/env python3
"""C1: covariância de fases correlacionadas no tensor de tensão escalar.

Patch local/Minkowski, campo escalar canônico real, direções e pesos fixos.
Fases: psi_a = chi + delta_a, chi uniforme e delta_a ~ N(0,sigma^2).
Logo E[sin psi_a sin psi_b] = 1/2 para a=b e
= 1/2 exp(-sigma^2) para a != b.
"""
from __future__ import annotations
import numpy as np

SEED = 20261219
N_MODES = 24
SAMPLES = 65536
SIGMAS = (2.0, 1.0, 0.5, 0.1, 0.0)
WEIGHTS = 0.82 ** np.arange(N_MODES, dtype=float)


def unit_directions(rng: np.random.Generator, n: int) -> np.ndarray:
    x = rng.normal(size=(n, 3))
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def phase_covariance(sigma: float, n: int) -> np.ndarray:
    rho = float(np.exp(-sigma*sigma))
    c = np.full((n, n), 0.5*rho, dtype=float)
    np.fill_diagonal(c, 0.5)
    return c


def analytic_gradient_tensor(directions: np.ndarray, weights: np.ndarray, sigma: float) -> np.ndarray:
    coeff = np.sqrt(weights)[:, None] * directions
    return coeff.T @ phase_covariance(sigma, len(weights)) @ coeff


def anisotropy(tensor: np.ndarray) -> float:
    tr = float(np.trace(tensor))
    if tr <= 0:
        raise AssertionError("non-positive gradient trace")
    return float(np.linalg.norm(tensor - np.eye(3)*tr/3.0) / tr)


def monte_carlo_tensor(
    rng: np.random.Generator, directions: np.ndarray, weights: np.ndarray, sigma: float
) -> np.ndarray:
    coeff = np.sqrt(weights)[:, None] * directions
    total = np.zeros((3, 3), dtype=float)
    remaining = SAMPLES
    while remaining:
        batch = min(2048, remaining)
        common = rng.uniform(0.0, 2.0*np.pi, size=(batch, 1))
        offsets = rng.normal(0.0, sigma, size=(batch, len(weights)))
        phases = common + offsets
        grad = np.sin(phases) @ coeff
        total += grad.T @ grad
        remaining -= batch
    return total / SAMPLES


def main() -> None:
    rng = np.random.default_rng(SEED)
    directions = unit_directions(rng, N_MODES)
    results = []
    for sigma in SIGMAS:
        exact = analytic_gradient_tensor(directions, WEIGHTS, sigma)
        sampled = monte_carlo_tensor(rng, directions, WEIGHTS, sigma)
        rel = float(np.linalg.norm(sampled-exact) / np.linalg.norm(exact))
        r = anisotropy(exact)
        rho = float(np.exp(-sigma*sigma))
        results.append((sigma, rho, r, rel))
        print(f"sigma={sigma:.3f}; rho={rho:.9f}; phase_averaged_anisotropy={r:.9f}; MC_tensor_rel_error={rel:.6%}")
        if rel > 0.025:
            raise AssertionError(f"finite phase ensemble failed at sigma={sigma}")
    # Full coherence has a common phase for all modes, so the averaged
    # gradient tensor is rank one and its normalized TF norm is sqrt(2/3).
    if abs(results[-1][2] - np.sqrt(2.0/3.0)) > 1e-12:
        raise AssertionError("fully coherent limit is not rank one")
    # Independent-phase limit is approached for large sigma, but sigma=2
    # has a small, nonzero residual correlation rho=exp(-4).
    if not results[0][1] < 0.02:
        raise AssertionError("weak-correlation endpoint is not sufficiently close to independence")
    print("OK: correlated-phase covariance and scalar stress tensor reproduced.")


if __name__ == "__main__":
    main()
