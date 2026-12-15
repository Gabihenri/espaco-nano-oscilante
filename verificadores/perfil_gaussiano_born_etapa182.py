#!/usr/bin/env python3
"""Etapa 182: teste da construção inversa gaussiana na aproximação de Born."""
import math
import unittest
import numpy as np
from scipy.integrate import quad


def pulse_amplitude(b, kc):
    if b < 0 or kc <= 0:
        raise ValueError("b deve ser não negativo e kc positivo")
    sigma = 1.0 / (math.sqrt(2.0) * kc)
    amplitude = b / (math.sqrt(2.0 * math.pi) * sigma**3)
    return amplitude, sigma


def beta_born_analytic(k, b, kc):
    if k < 0 or kc <= 0:
        raise ValueError("k deve ser não negativo e kc positivo")
    return b * math.exp(-(k / kc)**2)


def beta_born_quadrature(k, b, kc):
    amplitude, sigma = pulse_amplitude(b, kc)
    # U(eta)=A eta exp[-eta^2/(2 sigma^2)] is odd.
    # The Fourier integral is purely imaginary; integrate its sine part.
    integral_sine, _ = quad(
        lambda eta: amplitude * eta
        * math.exp(-eta**2 / (2.0 * sigma**2))
        * math.sin(2.0 * k * eta),
        0.0, math.inf, epsabs=1e-12, epsrel=1e-11, limit=300
    )
    # i/(2k) times the full Fourier integral; the k=0 value is the limit.
    if k == 0:
        return b
    return integral_sine / k


class TestGaussianBornProfile(unittest.TestCase):
    def test_fourier_profile_matches_gaussian(self):
        b, kc = 0.07, 2.3
        for k in (0.0, 0.1, 0.5, 1.0, 2.3, 4.0, 7.0):
            numeric = beta_born_quadrature(k, b, kc)
            exact = beta_born_analytic(k, b, kc)
            self.assertTrue(math.isclose(numeric, exact,
                                         rel_tol=2e-9, abs_tol=2e-11),
                            msg=f"k={k}: {numeric} != {exact}")

    def test_temporal_width_inverse_scales_with_kc(self):
        _, sigma1 = pulse_amplitude(0.1, 1.0)
        _, sigma2 = pulse_amplitude(0.1, 4.0)
        self.assertTrue(math.isclose(sigma1 / sigma2, 4.0,
                                     rel_tol=1e-14))

    def test_pulse_has_correct_dimensions(self):
        # In natural units [eta]=mass^-1, [U]=mass^2, hence [A]=mass^3.
        # The dimensionless b fixes A proportional to kc^3.
        a1, _ = pulse_amplitude(0.1, 1.0)
        a2, _ = pulse_amplitude(0.1, 2.0)
        self.assertTrue(math.isclose(a2 / a1, 8.0, rel_tol=1e-14))

    def test_invalid_scales_are_rejected(self):
        with self.assertRaises(ValueError):
            pulse_amplitude(0.1, 0.0)
        with self.assertRaises(ValueError):
            beta_born_analytic(-1.0, 0.1, 1.0)


if __name__ == "__main__":
    unittest.main()
