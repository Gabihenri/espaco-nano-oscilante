#!/usr/bin/env python3
"""Etapa 192: integração RK4 dos modos escalares e tensoriais, sem dependências externas."""
import math
import unittest

HC, H0, T, KAPPA = 0.3, 0.2, 1.0, 1.0
TI, TF = -8.0, 8.0
MODES = (0.1, 0.3, 1.0, 3.0)


def tanh(x):
    return math.tanh(x)


def hubble(t):
    return HC - H0 * tanh(t / T)


def scale_factor(t):
    x = t / T
    return math.exp(HC * t - H0 * T * math.log(math.cosh(x)))


def hdot(t):
    z = tanh(t / T)
    return -(H0 / T) * (1.0 - z * z)


def phidot_sq(t):
    z = tanh(t / T)
    return 2.0 * H0 / (KAPPA * T) * (1.0 - z * z)


def potential_curvature(t):
    z = tanh(t / T)
    return (-6.0 * H0 * T * z*z + 3.0 * H0 * T
            + 3.0 * HC * T * z - 2.0 * z*z + 1.0) / (T*T)


def scalar_mass_sq(t):
    z = tanh(t / T)
    h = hubble(t)
    p2 = phidot_sq(t)
    derivative_ratio = (1.0-z*z)/T * (2.0*H0/(KAPPA*T)) * (
        (-2.0*z*h + H0*(1.0-z*z))/(h*h))
    return potential_curvature(t) - KAPPA * (3.0*p2 + derivative_ratio)


def rhs(t, y, k, tensor=False):
    q, qdot = y
    mass = 0.0 if tensor else scalar_mass_sq(t)
    omega2 = (k / scale_factor(t))**2 + mass
    return qdot, -3.0*hubble(t)*qdot - omega2*q


def add(y, terms):
    return y[0] + terms[0], y[1] + terms[1]


def scale(y, factor):
    return factor*y[0], factor*y[1]


def rk4_mode(k, tensor=False, dt=1e-3):
    steps = round((TF-TI)/dt)
    step = (TF-TI)/steps
    omega_i = k / scale_factor(TI)
    # Positive-frequency WKB data for Q and h at a sub-horizon initial time.
    y = (1.0+0.0j, complex(-hubble(TI), -omega_i))
    max_amp = abs(y[0])
    t_at_max = TI
    for n in range(steps):
        t = TI + n*step
        f = lambda tt, yy: rhs(tt, yy, k, tensor)
        k1 = f(t, y)
        k2 = f(t+step/2, add(y, scale(k1, step/2)))
        k3 = f(t+step/2, add(y, scale(k2, step/2)))
        k4 = f(t+step, add(y, scale(k3, step)))
        y = add(y, scale(add(add(k1, scale(k2, 2.0)),
                             add(scale(k3, 2.0), k4)), step/6.0))
        amp = abs(y[0])
        if amp > max_amp:
            max_amp, t_at_max = amp, t+step
    return abs(y[0]), max_amp, t_at_max


class ModeEvolutionTests(unittest.TestCase):
    def test_background_and_asymptotic_exponents(self):
        self.assertGreater(hubble(TF), 0.0)
        self.assertAlmostEqual(scalar_mass_sq(40.0), -0.7, delta=1e-10)
        hp = HC-H0
        mp2 = -0.7
        roots = ((-3*hp + math.sqrt(9*hp*hp-4*mp2))/2,
                 (-3*hp - math.sqrt(9*hp*hp-4*mp2))/2)
        self.assertAlmostEqual(roots[0], 0.7, places=12)
        self.assertAlmostEqual(roots[1], -1.0, places=12)

    def test_scalar_transfer_factors(self):
        expected = {0.1:31.74346, 0.3:9.43078, 1.0:0.657089, 3.0:0.0098206}
        for k, value in expected.items():
            final, peak, _ = rk4_mode(k, tensor=False, dt=1e-3)
            self.assertAlmostEqual(final, value, delta=3e-4)
            self.assertGreaterEqual(peak, final)

    def test_tensor_transfer_factors(self):
        expected = {0.1:0.0942594, 0.3:0.00960156,
                    1.0:0.00803983, 3.0:0.00825710}
        for k, value in expected.items():
            final, peak, _ = rk4_mode(k, tensor=True, dt=1e-3)
            self.assertAlmostEqual(final, value, delta=3e-5)
            self.assertLessEqual(peak, 1.00001)

    def test_low_k_scalar_amplification_and_high_k_damping(self):
        low, low_peak, _ = rk4_mode(0.1, tensor=False, dt=1e-3)
        high, high_peak, _ = rk4_mode(3.0, tensor=False, dt=1e-3)
        self.assertGreater(low, 1.0)
        self.assertGreater(low_peak, 10.0)
        self.assertLess(high, 1.0)
        self.assertLessEqual(high_peak, 1.00001)

    def test_step_halving_convergence(self):
        for tensor in (False, True):
            for k in (0.1, 0.3):
                coarse = rk4_mode(k, tensor=tensor, dt=1e-3)[0]
                fine = rk4_mode(k, tensor=tensor, dt=5e-4)[0]
                self.assertLess(abs(coarse-fine)/max(abs(fine), 1e-12), 2e-6)


if __name__ == "__main__":
    print("k | scalar final | scalar peak | tensor final")
    for k in MODES:
        sf, sp, st = rk4_mode(k, tensor=False)
        tf, _, _ = rk4_mode(k, tensor=True)
        print(f"{k:g} | {sf:.8g} | {sp:.8g} | {tf:.8g}")
    unittest.main(verbosity=2)
