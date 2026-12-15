"""Etapa 180: testes cinemáticos de normalização FLRW e escala comóvel.

Este teste não valida a identificação física de kc do modelo Hadamard.
"""
import math
import unittest


def physical_wavenumber(k_comoving, scale_factor):
    if scale_factor <= 0:
        raise ValueError("o fator de escala deve ser positivo")
    return k_comoving / scale_factor


def physical_wavelength(k_comoving, scale_factor):
    if k_comoving <= 0:
        raise ValueError("o número de onda deve ser positivo")
    return 2.0 * math.pi * scale_factor / k_comoving


class TestFLRWScaleNormalization(unittest.TestCase):
    def test_coordinate_rescaling_preserves_metric_spatial_factor(self):
        # x' = x/C e a' = C*a: a'^2 dx'^2 = a^2 dx^2.
        a, dx, c = 0.7, 3.2, 11.0
        lhs = (c * a) ** 2 * (dx / c) ** 2
        rhs = a ** 2 * dx ** 2
        self.assertTrue(math.isclose(lhs, rhs, rel_tol=1e-14))

    def test_coordinate_rescaling_preserves_physical_wavelength(self):
        a, k, c = 0.4, 2.5, 17.0
        original = physical_wavelength(k, a)
        transformed = physical_wavelength(c * k, c * a)
        self.assertTrue(math.isclose(original, transformed, rel_tol=1e-14))

    def test_today_normalization(self):
        k = 2.0e9  # m^-1, only in this explicitly dimensional test convention
        self.assertTrue(math.isclose(
            physical_wavelength(k, 1.0), 2.0 * math.pi / k,
            rel_tol=1e-14
        ))

    def test_physical_wavenumber_redshifts_as_inverse_scale_factor(self):
        k, a1, a2 = 3.0, 0.5, 0.25
        ratio = physical_wavenumber(k, a2) / physical_wavenumber(k, a1)
        self.assertTrue(math.isclose(ratio, a1 / a2, rel_tol=1e-14))

    def test_rejects_nonpositive_scale_or_wavenumber(self):
        with self.assertRaises(ValueError):
            physical_wavenumber(1.0, 0.0)
        with self.assertRaises(ValueError):
            physical_wavelength(0.0, 1.0)


if __name__ == "__main__":
    unittest.main()
