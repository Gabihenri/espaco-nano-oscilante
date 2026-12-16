#!/usr/bin/env python3
"""Etapa 261 — auditoria temporal do cubo certificado em t=0.

A rotina reutiliza a Hessiana modal da Etapa 258. A varredura é uma
auditoria numérica em malha finita, não uma prova intervalar uniforme.
"""
import importlib.util
import itertools
import math
import unittest
from pathlib import Path

import numpy as np

MODEL = Path(__file__).with_name(
    "avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py"
)
spec = importlib.util.spec_from_file_location("nano_model", MODEL)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

R0 = 250000.0 / 30039.0
TIMES = tuple(np.linspace(-3.0, 3.0, 13))
LEVELS = (-R0, 0.0, R0)
CORNERS = tuple(itertools.product(LEVELS, repeat=4))


def affine_data_at_time(t):
    """Retorna matriz normalizada no zero e quatro coeficientes numéricos."""
    zero = m.hessian_at_independent_amplitudes(float(t), (0, 0, 0, 0))[2]
    basis = []
    for j in range(4):
        mu = [0, 0, 0, 0]
        mu[j] = 1
        one = m.hessian_at_independent_amplitudes(float(t), tuple(mu))[2]
        basis.append(one - zero)
    return zero, tuple(basis)


def normalized_matrix(data, multipliers):
    base, coeffs = data
    out = base.copy()
    for c, mu in zip(coeffs, multipliers):
        out += float(mu) * c
    return (out + out.T) / 2


def sampled_time_report():
    report = []
    for t in TIMES:
        data = affine_data_at_time(t)
        worst = (float("inf"), None)
        for mu in CORNERS:
            eigmin = float(np.linalg.eigvalsh(
                normalized_matrix(data, mu)
            )[0])
            if eigmin < worst[0]:
                worst = (eigmin, mu)
        report.append((float(t), worst[0], worst[1]))
    return report


REPORT = sampled_time_report()


class Etapa261TemporalAudit(unittest.TestCase):
    def test_background_is_regular_on_closed_window(self):
        for t in TIMES:
            bg = m.background_at(float(t))
            self.assertTrue(all(math.isfinite(float(v)) for v in bg.values()))
            self.assertGreater(bg["a"], 0)
            self.assertGreater(bg["H"], 0)
            self.assertGreater(bg["pd"], 0)

    def test_zero_amplitude_is_identity_after_normalization(self):
        for t in (-3.0, -1.5, 0.0, 1.5, 3.0):
            _, _, norm, vals = m.hessian_at_independent_amplitudes(
                t, (0, 0, 0, 0)
            )
            np.testing.assert_allclose(norm, np.eye(4), rtol=2e-10, atol=2e-10)
            np.testing.assert_allclose(vals, np.ones(4), rtol=2e-10, atol=2e-10)

    def test_affine_interpolation_at_off_grid_amplitudes(self):
        # Test the affine reconstruction independently at selected times.
        for t in (-2.25, -0.75, 0.75, 2.25):
            data = affine_data_at_time(t)
            mu = (0.37, -0.61, 0.22, -0.43)
            direct = m.hessian_at_independent_amplitudes(t, mu)[2]
            reconstructed = normalized_matrix(data, mu)
            np.testing.assert_allclose(
                direct, reconstructed, rtol=2e-9, atol=2e-9
            )

    def test_temporal_grid_is_finite_and_symmetric(self):
        self.assertEqual(len(REPORT), len(TIMES))
        for t, minimum, _ in REPORT:
            self.assertTrue(math.isfinite(minimum), msg=f"t={t}")
        self.assertTrue(all(t0 < t1 for (t0,_,_), (t1,_,_) in zip(REPORT, REPORT[1:])))

    def test_report_records_whether_stage260_cube_survives(self):
        # This test records a reproducible sampled result. It does not
        # promote the finite grid to a continuum theorem.
        self.assertTrue(any(math.isfinite(row[1]) for row in REPORT))
        print("\nEtapa 261 — menor autovalor amostrado no cubo de raio R0")
        for t, minimum, argmin in REPORT:
            print(f"t={t:+.2f}, lambda_min={minimum:+.12e}, mu={argmin}")
        global_min = min(REPORT, key=lambda row: row[1])
        print("mínimo global amostrado:", global_min)
        print("raio herdado da Etapa 260:", R0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Workflow is now present on main; subsequent push should execute CI.
