#!/usr/bin/env python3
"""Etapa 185: verificações algébricas da equação escalar em FLRW."""
import math
import unittest


def omega_squared(k, a, a_second, mass, xi):
    """Omega_k^2 = k^2 + a^2 m^2 + (6 xi - 1) a''/a."""
    if a <= 0:
        raise ValueError("a deve ser positivo")
    if mass < 0 or k < 0:
        raise ValueError("k e massa devem ser não negativos")
    return k*k + a*a*mass*mass + (6*xi-1)*a_second/a


class ModeActionChecks(unittest.TestCase):
    def test_minimal_coupling(self):
        k, a, add, m = 1.7, 2.3, 0.8, 0.4
        expected = k*k + a*a*m*m - add/a
        self.assertAlmostEqual(omega_squared(k,a,add,m,0), expected, places=13)

    def test_conformal_coupling(self):
        k, a, add, m = 1.7, 2.3, 0.8, 0.4
        expected = k*k + a*a*m*m
        self.assertAlmostEqual(omega_squared(k,a,add,m,1/6), expected, places=13)

    def test_massless_conformal_independent_of_scale_factor(self):
        for a, add in ((0.2, -4.0), (1.0, 0.0), (7.0, 12.0)):
            self.assertAlmostEqual(omega_squared(2.5,a,add,0,1/6), 2.5**2, places=13)

    def test_minkowski_constant_frequency(self):
        # a=1 and a''=0: no time-dependent scattering potential.
        self.assertAlmostEqual(omega_squared(3.0,1.0,0.0,2.0,0.0), 13.0)
        self.assertAlmostEqual(omega_squared(3.0,1.0,0.0,2.0,1/6), 13.0)

    def test_de_sitter_minimal_massless(self):
        # a=-1/(H eta), hence a''/a=2/eta^2; eta=-2 gives 1/2.
        eta, k = -2.0, 2.0
        ratio = 2.0/(eta*eta)
        self.assertAlmostEqual(omega_squared(k,1.0,ratio,0.0,0.0), 3.5, places=13)

    def test_de_sitter_conformal_massless(self):
        eta, k = -2.0, 2.0
        ratio = 2.0/(eta*eta)
        self.assertAlmostEqual(omega_squared(k,1.0,ratio,0.0,1/6), 4.0, places=13)

    def test_invalid_scale_factor(self):
        with self.assertRaises(ValueError):
            omega_squared(1,0,0,1,0)

    def test_invalid_momentum_or_mass(self):
        with self.assertRaises(ValueError):
            omega_squared(-1,1,0,1,0)
        with self.assertRaises(ValueError):
            omega_squared(1,1,0,-1,0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
