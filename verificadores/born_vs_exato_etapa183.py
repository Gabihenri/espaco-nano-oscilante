#!/usr/bin/env python3
"""Etapa 183: compara Born com integração exata do espalhamento temporal."""
import math
import unittest
import numpy as np
from scipy.integrate import solve_ivp

S = 1.0 / math.sqrt(2.0)


def pulse_dimensionless(x, b):
    if b < 0:
        raise ValueError("b deve ser não negativo")
    return b / (math.sqrt(2.0 * math.pi) * S**3) * x * math.exp(-x*x / (2.0*S*S))


def solve_bogoliubov(q, b, extent=10.0, rtol=2e-11, atol=2e-13):
    """Solve v_xx+[q^2+U_tilde]v=0 and return alpha,beta."""
    if q <= 0 or b < 0 or extent <= 0:
        raise ValueError("q e extent devem ser positivos e b não negativo")

    def rhs(x, y):
        v, vp = y
        return [vp, -(q*q + pulse_dimensionless(x, b))*v]

    xi, xf = -extent*S, extent*S
    v0 = np.exp(-1j*q*xi) / math.sqrt(2.0*q)
    vp0 = -1j*q*v0
    sol = solve_ivp(rhs, (xi, xf), [v0, vp0], method="DOP853",
                    rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError(sol.message)
    v, vp = sol.y[:, -1]
    alpha = math.sqrt(2.0*q)/2.0 * (v + 1j*vp/q) * np.exp(1j*q*xf)
    beta = math.sqrt(2.0*q)/2.0 * (v - 1j*vp/q) * np.exp(-1j*q*xf)
    return alpha, beta


def beta_born(q, b):
    if q < 0 or b < 0:
        raise ValueError("q e b devem ser não negativos")
    return b * math.exp(-q*q)


def relative_error(q, b, extent=10.0):
    _, beta = solve_bogoliubov(q, b, extent=extent)
    born = beta_born(q, b)
    return abs(abs(beta)-born)/abs(beta), abs(beta), born


class TestBornAgainstExact(unittest.TestCase):
    def test_weak_amplitude_accuracy(self):
        qs = (0.25, 0.5, 1.0, 1.5, 2.0)
        for b, limit in ((0.01, 0.01), (0.05, 0.05)):
            errors = [relative_error(q, b)[0] for q in qs]
            self.assertLess(max(errors), limit)

    def test_canonical_wronskian(self):
        for b in (0.01, 0.05, 0.1, 0.2):
            for q in (0.25, 0.5, 1.0, 2.0, 3.0):
                alpha, beta = solve_bogoliubov(q, b)
                self.assertLess(abs(abs(alpha)**2-abs(beta)**2-1.0), 2e-8)

    def test_second_order_absolute_born_error_scaling(self):
        q = 1.0
        _, beta1 = solve_bogoliubov(q, 0.005)
        _, beta2 = solve_bogoliubov(q, 0.010)
        d1 = abs(abs(beta1)-beta_born(q, 0.005))
        d2 = abs(abs(beta2)-beta_born(q, 0.010))
        self.assertGreater(d2/d1, 3.2)
        self.assertLess(d2/d1, 4.8)

    def test_asymptotic_interval_convergence(self):
        _, beta8 = solve_bogoliubov(0.25, 0.05, extent=8.0)
        _, beta12 = solve_bogoliubov(0.25, 0.05, extent=12.0)
        self.assertLess(abs(beta8-beta12), 2e-9)

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            solve_bogoliubov(0.0, 0.1)
        with self.assertRaises(ValueError):
            solve_bogoliubov(1.0, -0.1)


if __name__ == "__main__":
    print("q    b      |beta_exact|       beta_Born          erro_rel")
    for b in (0.01, 0.05, 0.1, 0.2):
        for q in (0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0):
            err, exact, born = relative_error(q, b)
            print(f"{q:3.2f} {b:4.2f} {exact: .10e} {born: .10e} {err: .5f}")
    unittest.main(argv=["etapa183"], verbosity=2)
