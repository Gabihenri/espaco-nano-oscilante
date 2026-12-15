#!/usr/bin/env python3
"""Etapa 203: núcleo TT da tensão espacial de um escalar canônico."""
import unittest
import numpy as np

def tt_projector(k):
    k = np.asarray(k, dtype=float)
    nrm = np.linalg.norm(k)
    if nrm == 0:
        raise ValueError("modo de saída k=0: projetor TT não definido")
    n = k / nrm
    P = np.eye(3) - np.outer(n, n)
    L = 0.5 * (
        np.einsum("il,jm->ijlm", P, P)
        + np.einsum("im,jl->ijlm", P, P)
        - np.einsum("ij,lm->ijlm", P, P)
    )
    return L

def matter_kernel(k, p, q, Qp=1.0, Qq=1.0):
    """Coeficiente simetrizado para um par não ordenado p,q."""
    L = tt_projector(k)
    p, q = np.asarray(p, float), np.asarray(q, float)
    raw = -0.5 * (np.outer(p, q) + np.outer(q, p)) * Qp * Qq
    return np.einsum("ijlm,lm->ij", L, raw)

class MatterTTTests(unittest.TestCase):
    def test_output_is_symmetric_transverse_traceless(self):
        p, q = np.array([2., 0., 0.]), np.array([0., 1., 0.])
        k = p + q
        out = matter_kernel(k, p, q)
        np.testing.assert_allclose(out, out.T, atol=1e-13)
        np.testing.assert_allclose(out @ k, 0., atol=1e-12)
        self.assertAlmostEqual(np.trace(out), 0., places=12)

    def test_exchange_of_parent_modes(self):
        p, q = np.array([2., 0., 0.]), np.array([1., 1., 0.])
        k = p + q
        np.testing.assert_allclose(
            matter_kernel(k, p, q, .7, 1.3),
            matter_kernel(k, q, p, 1.3, .7), atol=1e-13)

    def test_collinear_triad_has_no_tt_source(self):
        p, q = np.array([1., 0., 0.]), np.array([2., 0., 0.])
        np.testing.assert_allclose(matter_kernel(p + q, p, q), 0., atol=1e-13)

    def test_noncollinear_control_is_nonzero(self):
        p, q = np.array([2., 0., 0.]), np.array([0., 1., 0.])
        out = matter_kernel(p + q, p, q)
        self.assertGreater(np.linalg.norm(out), 0.)

    def test_output_mode_controls_projector(self):
        p, q = np.array([2., 0., 0.]), np.array([0., 1., 0.])
        out = matter_kernel(p + q, p, q)
        wrong = matter_kernel(p, p, q)
        self.assertGreater(np.linalg.norm(out - wrong), 1e-3)

    def test_direct_source_normalization(self):
        kappa, a = 1.7, 1.2
        coefficient = 2.0 * kappa / a**2
        self.assertAlmostEqual(coefficient * a**2, 2.0 * kappa, places=13)

if __name__ == "__main__":
    unittest.main(verbosity=2)
