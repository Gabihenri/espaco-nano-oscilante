#!/usr/bin/env python3
"""Etapa 181: consistência da nondimensionalização do setor Hadamard.

Testa relações de escala sob c = hbar = 1. Não escolhe uma massa física
nem valida a identificação do escalar de teste com o setor nano-oscilante.
"""
import math
import unittest


def physical_wavenumber(k_bar, mass_ref):
    if mass_ref <= 0:
        raise ValueError("massa de referência deve ser positiva")
    return k_bar * mass_ref


def physical_conformal_time(eta_bar, mass_ref):
    if mass_ref <= 0:
        raise ValueError("massa de referência deve ser positiva")
    return eta_bar / mass_ref


def physical_wavelength(k_bar, scale_factor, mass_ref):
    if k_bar <= 0 or scale_factor <= 0 or mass_ref <= 0:
        raise ValueError("k_bar, fator de escala e massa devem ser positivos")
    return 2.0 * math.pi * scale_factor / (k_bar * mass_ref)


def physical_energy_density(rho_bar, mass_ref):
    if mass_ref <= 0:
        raise ValueError("massa de referência deve ser positiva")
    return rho_bar * mass_ref**4


class TestHadamardDimensions(unittest.TestCase):
    def test_dimensionless_mode_equation_scales_with_mass_squared(self):
        mass_ref, k_bar, a, eta_bar = 3.7, 2.1, 1.4, 1.2
        k = physical_wavenumber(k_bar, mass_ref)
        eta = physical_conformal_time(eta_bar, mass_ref)
        self.assertAlmostEqual(k / mass_ref, k_bar)
        self.assertAlmostEqual(mass_ref * eta, eta_bar)
        # Each frequency-squared term carries the same mass^2 factor.
        terms = (k**2, mass_ref**2 * a**2)
        self.assertTrue(all(math.isclose(x / mass_ref**2, y)
                            for x, y in zip(terms, (k_bar**2, a**2))))

    def test_physical_wavelength_has_inverse_mass_scaling(self):
        k_bar, a = 2.5, 1.7
        low = physical_wavelength(k_bar, a, 2.0)
        high = physical_wavelength(k_bar, a, 5.0)
        self.assertTrue(math.isclose(low / high, 5.0 / 2.0,
                                     rel_tol=1e-14))

    def test_energy_density_has_fourth_power_scaling(self):
        rho_bar = 0.125
        self.assertTrue(math.isclose(
            physical_energy_density(rho_bar, 4.0) /
            physical_energy_density(rho_bar, 2.0),
            16.0, rel_tol=1e-14
        ))

    def test_wronskian_scaling_is_mass_independent(self):
        # v = m^(-1/2) v_bar and d/deta = m d/deta_bar.
        mass_ref, vbar, vpbar = 7.0, 0.3 + 0.2j, -0.4 + 0.8j
        v = vbar / math.sqrt(mass_ref)
        derivative = math.sqrt(mass_ref) * vpbar
        wr = v * derivative.conjugate() - v.conjugate() * derivative
        wr_bar = vbar * vpbar.conjugate() - vbar.conjugate() * vpbar
        self.assertTrue(math.isclose(abs(wr - wr_bar), 0.0,
                                     abs_tol=1e-14))

    def test_rejects_nonpositive_reference_mass(self):
        with self.assertRaises(ValueError):
            physical_wavenumber(1.0, 0.0)
        with self.assertRaises(ValueError):
            physical_conformal_time(1.0, -1.0)
        with self.assertRaises(ValueError):
            physical_energy_density(1.0, 0.0)


if __name__ == "__main__":
    unittest.main()
