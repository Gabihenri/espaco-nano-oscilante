#!/usr/bin/env python3
"""Ensemble isotrópico: teste estatístico da anisotropia residual ~ N^{-1/2}.

Modelo-proxy: cada modo contribui com n_i n_j para o tensor espacial
normalizado. Não integra as equações de Einstein nem representa, por si,
uma solução de campo escalar em FLRW.
"""
from __future__ import annotations

import numpy as np

SEED = 20261216
REPLICATES = 3000
SIZES = np.array([3, 6, 12, 24, 48, 96, 192, 384], dtype=int)
BATCH = 100


def anisotropy_ratio(directions: np.ndarray) -> np.ndarray:
    """||sum(n n - I/3)||_F / N, uma razão adimensional."""
    batch, count, _ = directions.shape
    tensor = np.einsum("bni,bnj->bij", directions, directions)
    tensor -= np.eye(3)[None, :, :] * (count / 3.0)
    return np.linalg.norm(tensor, axis=(1, 2)) / count


def isotropic_ensemble(rng: np.random.Generator, count: int, reps: int) -> np.ndarray:
    chunks = []
    for start in range(0, reps, BATCH):
        size = min(BATCH, reps - start)
        gaussian = rng.normal(size=(size, count, 3))
        directions = gaussian / np.linalg.norm(gaussian, axis=2, keepdims=True)
        chunks.append(anisotropy_ratio(directions))
    return np.concatenate(chunks)


def biased_ensemble(rng: np.random.Generator, count: int, reps: int) -> np.ndarray:
    """Controle anisotrópico: distribuição angular com dispersão z duas vezes maior."""
    chunks = []
    for start in range(0, reps, BATCH):
        size = min(BATCH, reps - start)
        gaussian = rng.normal(size=(size, count, 3)) * np.array([1.0, 1.0, 2.0])
        directions = gaussian / np.linalg.norm(gaussian, axis=2, keepdims=True)
        chunks.append(anisotropy_ratio(directions))
    return np.concatenate(chunks)


def main() -> None:
    rng = np.random.default_rng(SEED)
    rms_values = []
    print(f"seed={SEED}; replicates={REPLICATES}; observable=||Pi||_F/trace(T)")
    print("N, rms_simulado, rms_teorico, erro_relativo")
    for count in SIZES:
        values = isotropic_ensemble(rng, int(count), REPLICATES)
        rms = float(np.sqrt(np.mean(values**2)))
        theory = float(np.sqrt(2.0 / (3.0 * count)))
        rms_values.append(rms)
        relative_error = abs(rms / theory - 1.0)
        print(f"{count}, {rms:.9f}, {theory:.9f}, {relative_error:.6%}")
        if relative_error > 0.03:
            raise AssertionError(f"desvio acima de 3% em N={count}")

    slope = float(np.polyfit(np.log(SIZES), np.log(rms_values), 1)[0])
    print(f"expoente_loglog={slope:.8f}")
    if not (-0.52 < slope < -0.48):
        raise AssertionError(f"expoente fora da faixa de controle: {slope}")

    low = biased_ensemble(rng, 96, REPLICATES)
    high = biased_ensemble(rng, 384, REPLICATES)
    low_rms = float(np.sqrt(np.mean(low**2)))
    high_rms = float(np.sqrt(np.mean(high**2)))
    print(f"controle_anisotropico: N=96 rms={low_rms:.9f}; N=384 rms={high_rms:.9f}")
    if low_rms < 0.18 or high_rms < 0.18:
        raise AssertionError("o controle anisotrópico não exibiu resíduo finito")
    if abs(low_rms - high_rms) > 0.04:
        raise AssertionError("o controle anisotrópico não apresentou platô compatível")

    print("OK: lei N^(-1/2) reproduzida no ensemble isotrópico; controle anisotrópico com piso finito.")


if __name__ == "__main__":
    main()
