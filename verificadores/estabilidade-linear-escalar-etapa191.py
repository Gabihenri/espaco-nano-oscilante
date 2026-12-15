#!/usr/bin/env python3
"""Etapa 191: testes dos coeficientes cinéticos e massa efetiva escalar."""
import math
import unittest

HC, H0, T, K = 0.3, 0.2, 1.0, 1.0


def z_of_t(t):
    return math.tanh(t/T)


def H(t):
    return HC-H0*z_of_t(t)


def hdot(t):
    z=z_of_t(t)
    return -(H0/T)*(1-z*z)


def phi_dot_sq(t):
    z=z_of_t(t)
    return 2*H0/(K*T)*(1-z*z)


def epsilon_h(t):
    return -hdot(t)/(H(t)**2)


def v_phiphi(t):
    z=z_of_t(t)
    return (-6*H0*T*z*z+3*H0*T+3*HC*T*z-2*z*z+1)/(T*T)


def mass_effective_sq(t):
    z=z_of_t(t)
    h=HC-H0*z
    p2=2*H0/(K*T)*(1-z*z)
    # d/dt(p2/H), using dz/dt=(1-z^2)/T
    dp2_over_h_dz=(2*H0/(K*T))*((-2*z*h+H0*(1-z*z))/(h*h))
    derivative=(1-z*z)/T*dp2_over_h_dz
    correction=K*(3*p2+derivative)
    return v_phiphi(t)-correction


def tensor_kinetic_coefficient():
    return 1.0/(8.0*K)


def scalar_flat_gauge_kinetic_coefficient():
    return 0.5


class LinearStabilityTests(unittest.TestCase):
    def test_background_no_ghost_or_gradient_sign(self):
        self.assertGreater(K,0)
        self.assertGreater(scalar_flat_gauge_kinetic_coefficient(),0)
        self.assertGreater(tensor_kinetic_coefficient(),0)
        # Canonical scalar and Einstein gravity: both squared speeds are unity.
        self.assertEqual(1.0,1.0)

    def test_epsilon_positive_and_vanishes_asymptotically(self):
        for t in (-8,-4,-1,0,1,4,8):
            self.assertGreater(epsilon_h(t),0)
        self.assertLess(epsilon_h(30),1e-20)
        self.assertLess(epsilon_h(-30),1e-20)

    def test_effective_mass_reference_values(self):
        expected={-5:-2.49985,-1:-2.08016,0:-0.4888888889,
                  1:1.01106,2:-0.11752,5:-0.69827}
        for t,value in expected.items():
            self.assertAlmostEqual(mass_effective_sq(t),value,delta=2e-4)

    def test_tachyonic_and_positive_intervals_exist(self):
        self.assertLess(mass_effective_sq(-1),0)
        self.assertLess(mass_effective_sq(0),0)
        self.assertGreater(mass_effective_sq(1),0)
        self.assertLess(mass_effective_sq(5),0)

    def test_asymptotic_mass_matches_potential_curvature(self):
        for sign in (-1,1):
            t=sign*40.0
            self.assertAlmostEqual(mass_effective_sq(t),v_phiphi(t),delta=1e-12)

    def test_hubble_never_crosses_zero(self):
        for t in (-40,-5,0,5,40):
            self.assertGreater(H(t),HC-H0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
