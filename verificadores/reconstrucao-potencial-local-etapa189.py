#!/usr/bin/env python3
"""Etapa 189: reconstrução paramétrica local de V(phi), apenas stdlib."""
import math
import unittest

EPS = 0.2
A0 = TAU = KAPPA = 1.0
N = 20000


def geometry(x):
    t = math.tanh(x)
    f = 1.0 - t*t
    fx = -2.0*f*t
    fxx = 4.0*f - 6.0*f*f
    A = 1.0 + EPS*f
    H = EPS/(A0*TAU) * fx/(A*A)
    Hdot = EPS/(A0*A0*TAU*TAU) * (fxx*A - 2.0*EPS*fx*fx)/(A**4)
    V = (Hdot + 3.0*H*H)/KAPPA
    return A0*A, H, Hdot, V


def boundary():
    y = (-3.0 + math.sqrt(9.0 + 4.0*EPS*(1.0+EPS)))/(2.0*EPS)
    return math.atanh(math.sqrt(y))


def dphi_dx(x):
    a, _, hdot, _ = geometry(x)
    return TAU*a*math.sqrt(max(0.0, -2.0*hdot/KAPPA))


def simpson_integral_to(x, n=4000):
    # Simpson integration from 0 to x; n is even.
    if n % 2:
        raise ValueError("n precisa ser par")
    h = x/n
    total = dphi_dx(0.0) + dphi_dx(x)
    total += 4.0*sum(dphi_dx(i*h) for i in range(1,n,2))
    total += 2.0*sum(dphi_dx(i*h) for i in range(2,n,2))
    return total*h/3.0


def derivative_v_x(x, h=1e-6):
    return (geometry(x+h)[3]-geometry(x-h)[3])/(2*h)


class LocalPotentialTests(unittest.TestCase):
    def test_boundary_and_domain(self):
        xb = boundary()
        self.assertAlmostEqual(xb, 0.7321734457568836, places=14)
        self.assertLess(geometry(0.0)[2], 0.0)
        self.assertGreater(geometry(xb+0.01)[2], 0.0)

    def test_phi_monotone_in_open_interval(self):
        xb = boundary()
        for i in range(-99,100):
            x = xb*i/100.0
            self.assertGreater(dphi_dx(x), 0.0)

    def test_reference_values_and_symmetry(self):
        xb = boundary()
        phistar = simpson_integral_to(xb)
        self.assertAlmostEqual(phistar, 0.4325529, delta=2e-6)
        v0 = geometry(0.0)[3]
        vb = geometry(xb)[3]
        self.assertAlmostEqual(v0, -0.23148148148148148, places=12)
        self.assertAlmostEqual(vb, 0.04395356767987282, places=10)
        for x in (0.1,0.3,0.6):
            self.assertAlmostEqual(geometry(x)[3], geometry(-x)[3], places=13)
            self.assertAlmostEqual(simpson_integral_to(x),
                                   -simpson_integral_to(-x), places=10)

    def test_boundary_phi_derivative_vanishes(self):
        xb = boundary()
        self.assertLess(dphi_dx(xb), 1e-7)
        self.assertLess(dphi_dx(-xb), 1e-7)

    def test_v_derivative_nonzero_at_boundary(self):
        xb = boundary()
        slope = derivative_v_x(xb)
        self.assertAlmostEqual(abs(slope), 0.37026645, delta=2e-5)
        self.assertGreater(abs(slope), 0.3)

    def test_vphi_slope_grows_toward_boundary(self):
        xb = boundary()
        ratios = []
        for delta in (1e-2, 3e-3, 1e-3):
            x = xb-delta
            ratios.append(abs(derivative_v_x(x)/dphi_dx(x)))
        self.assertGreater(ratios[1], ratios[0])
        self.assertGreater(ratios[2], ratios[1])

    def test_invalid_simpson_steps(self):
        with self.assertRaises(ValueError):
            simpson_integral_to(0.2, n=11)


if __name__ == "__main__":
    unittest.main(verbosity=2)
