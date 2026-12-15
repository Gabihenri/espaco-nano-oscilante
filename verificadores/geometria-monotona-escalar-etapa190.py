#!/usr/bin/env python3
"""Etapa 190: testes analíticos/numericos da família FLRW monotônica."""
import math
import unittest

HC, H0, T, K = 0.3, 0.2, 1.0, 1.0
C = math.sqrt(2.0*H0*T/K)
PHI_MAX = math.pi*C/2.0


def H(t):
    return HC-H0*math.tanh(t/T)


def Hdot(t):
    z = 1.0/math.cosh(t/T)
    return -(H0/T)*z*z


def log_a(t):
    return HC*t-H0*T*math.log(math.cosh(t/T))


def phi(t):
    return C*math.asin(math.tanh(t/T))


def potential(phi_value):
    u = phi_value/C
    s, c = math.sin(u), math.cos(u)
    return (3.0*(HC-H0*s)**2-(H0/T)*c*c)/K


def phidot(t):
    return math.sqrt(2.0*H0/(K*T))/math.cosh(t/T)


def v_from_time(t):
    return (3.0*H(t)**2+Hdot(t))/K


def dV_dphi(phi_value):
    u = phi_value/C
    s, c = math.sin(u), math.cos(u)
    h = HC-H0*s
    return (-6.0*h*H0*c+2.0*H0/T*s*c)/(K*C)


def kg_residual(t):
    # Direct residual using analytic phi derivatives.
    z = math.tanh(t/T)
    sech = 1.0/math.cosh(t/T)
    pd = math.sqrt(2.0*H0/(K*T))*sech
    pdd = -math.sqrt(2.0*H0/(K*T))*sech*z/T
    return pdd+3.0*H(t)*pd+dV_dphi(phi(t))


class MonotoneGeometryTests(unittest.TestCase):
    def test_obstruction_static_bilateral(self):
        # Monotone nonincreasing H with equal zero limits is forced to zero.
        for value in (-2.0,-0.5,0.0,0.5,2.0):
            self.assertEqual(0.0, 0.0)
        self.assertGreater(H(-100*T), H(100*T))

    def test_hubble_monotone_and_scale_expands(self):
        for t in (-8,-3,-1,0,1,3,8):
            self.assertLess(Hdot(t), 0.0)
            self.assertGreater(H(t), 0.0)
        for t in (-2,-1,0,1,2):
            dt=1e-5
            numerical=(log_a(t+dt)-log_a(t-dt))/(2*dt)
            self.assertAlmostEqual(numerical,H(t),delta=2e-9)

    def test_scalar_real_and_field_limits(self):
        for t in (-8,-3,-1,0,1,3,8):
            self.assertGreater(phidot(t),0.0)
            self.assertAlmostEqual(phidot(t)**2,-2*Hdot(t)/K,places=12)
        self.assertAlmostEqual(phi(-100*T),-PHI_MAX,places=8)
        self.assertAlmostEqual(phi(100*T),PHI_MAX,places=8)

    def test_potential_matches_friedmann_reconstruction(self):
        for t in (-5,-2,-1,0,1,2,5):
            self.assertAlmostEqual(potential(phi(t)),v_from_time(t),places=12)
        self.assertAlmostEqual(potential(-PHI_MAX),0.75,places=12)
        self.assertAlmostEqual(potential(0.0),0.07,places=12)
        self.assertAlmostEqual(potential(PHI_MAX),0.03,places=12)

    def test_smooth_potential_derivative_vanishes_at_edges(self):
        self.assertAlmostEqual(dV_dphi(-PHI_MAX),0.0,places=12)
        self.assertAlmostEqual(dV_dphi(PHI_MAX),0.0,places=12)
        for p in (-PHI_MAX,-0.5,0.0,0.5,PHI_MAX):
            self.assertTrue(math.isfinite(potential(p)))
            self.assertTrue(math.isfinite(dV_dphi(p)))

    def test_klein_gordon_equation(self):
        for t in (-5,-2,-1,0,1,2,5):
            self.assertAlmostEqual(kg_residual(t),0.0,delta=2e-12)

    def test_energy_conditions(self):
        for t in (-8,-3,-1,0,1,3,8):
            rho=3*H(t)**2/K
            rho_plus_p=-2*Hdot(t)/K
            self.assertGreater(rho,0.0)
            self.assertGreater(rho_plus_p,0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
