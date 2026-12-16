#!/usr/bin/env python3
"""C1: média temporal de interferências no tensor de gradientes escalares.

Campo em ponto espacial fixo: psi_a(t)=theta_a-omega_a*t.
A média é tomada numa janela centrada em t_c e comparada com quadratura
numérica. O modelo é local/Minkowski; não inclui expansão FLRW.
"""
from __future__ import annotations
import numpy as np

SEED = 20261220
N_MODES = 24
SAMPLES = 32768
WINDOWS = (10.0, 50.0, 250.0)
SPACINGS = (0.0, 0.01, 0.2)
CENTER = 3.7
WEIGHTS = 0.82 ** np.arange(N_MODES, dtype=float)


def directions(rng: np.random.Generator) -> np.ndarray:
    x = rng.normal(size=(N_MODES, 3))
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def sinc(x: np.ndarray) -> np.ndarray:
    return np.sinc(x / np.pi)


def temporal_covariance(omega: np.ndarray, theta: np.ndarray, window: float) -> np.ndarray:
    wi, wj = np.meshgrid(omega, omega, indexing="ij")
    ti, tj = np.meshgrid(theta, theta, indexing="ij")
    difference = wi - wj
    total = wi + wj
    return (
        0.5 * np.cos((ti - tj) - difference * CENTER) * sinc(difference * window / 2.0)
        - 0.5 * np.cos((ti + tj) - total * CENTER) * sinc(total * window / 2.0)
    )


def numerical_covariance(omega: np.ndarray, theta: np.ndarray, window: float) -> np.ndarray:
    t = CENTER + (np.arange(SAMPLES) + 0.5) * window / SAMPLES - window / 2.0
    phases = theta[None, :] - t[:, None] * omega[None, :]
    values = np.sin(phases)
    return values.T @ values / SAMPLES


def anisotropy(g: np.ndarray) -> float:
    trace = float(np.trace(g))
    if trace <= 0:
        raise AssertionError("tensor trace must be positive")
    return float(np.linalg.norm(g - np.eye(3) * trace / 3.0) / trace)


def main() -> None:
    rng = np.random.default_rng(SEED)
    n = directions(rng)
    theta = rng.uniform(0.0, 2.0*np.pi, N_MODES)
    b = np.sqrt(WEIGHTS)[:, None] * n
    rows = []
    for spacing in SPACINGS:
        omega = 1.0 + spacing * np.arange(N_MODES, dtype=float)
        for window in WINDOWS:
            c_exact = temporal_covariance(omega, theta, window)
            c_num = numerical_covariance(omega, theta, window)
            g_exact = b.T @ c_exact @ b
            g_num = b.T @ c_num @ b
            cov_error = float(np.linalg.norm(c_num-c_exact) / np.linalg.norm(c_exact))
            tensor_error = float(np.linalg.norm(g_num-g_exact) / np.linalg.norm(g_exact))
            r = anisotropy(g_exact)
            rows.append((spacing, window, r, cov_error, tensor_error))
            print(
                f"spacing={spacing:.3f}; window={window:.1f}; "
                f"anisotropy={r:.9f}; covariance_rel_error={cov_error:.6%}; "
                f"tensor_rel_error={tensor_error:.6%}"
            )
            if cov_error > 0.01 or tensor_error > 0.01:
                raise AssertionError("temporal quadrature does not reproduce analytic covariance")
    # Degenerate frequencies retain phase-difference interference at long windows;
    # non-degenerate modes lose it as the window resolves their beat frequencies.
    deg = temporal_covariance(np.ones(N_MODES), theta, WINDOWS[-1])
    split = temporal_covariance(1.0 + SPACINGS[-1]*np.arange(N_MODES), theta, WINDOWS[-1])
    off = ~np.eye(N_MODES, dtype=bool)
    deg_off = float(np.linalg.norm(deg[off]))
    split_off = float(np.linalg.norm(split[off]))
    print(f"long_window_offdiag_norm_degenerate={deg_off:.9f}")
    print(f"long_window_offdiag_norm_split={split_off:.9f}")
    if not deg_off > split_off:
        raise AssertionError("degenerate frequencies did not retain stronger cross terms")
    print("OK: finite-window temporal covariance reproduced; degeneracy retains interference.")


if __name__ == "__main__":
    main()
