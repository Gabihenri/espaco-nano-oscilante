#!/usr/bin/env python3
"""Etapa 186: modos escalares em um pulso FLRW assintoticamente estático."""
import unittest
import numpy as np
from scipy.integrate import solve_ivp


def sech2(x):
    return 1.0 / np.cosh(x)**2


def potential_delta(x, mu, xi, eps):
    f = sech2(x)
    a = 1.0 + eps*f
    fpp = 4.0*f - 6.0*f*f
    return mu*mu*(a*a-1.0) + (6.0*xi-1.0)*eps*fpp/a


def bogoliubov(q, mu, xi, eps, extent=18.0, rtol=2e-11, atol=2e-13):
    if q < 0 or mu < 0 or eps <= -1:
        raise ValueError("parâmetros fora do domínio")
    w = float(np.hypot(q, mu))
    if w == 0:
        raise ValueError("frequência assintótica nula: in/out não definidos")
    def rhs(x, y):
        return [y[1], -(w*w+potential_delta(x,mu,xi,eps))*y[0]]
    x0, xf = -extent, extent
    v0 = np.exp(-1j*w*x0)/np.sqrt(2*w)
    p0 = -1j*w*v0
    sol = solve_ivp(rhs,(x0,xf),[v0,p0],method="DOP853",rtol=rtol,atol=atol)
    if not sol.success:
        raise RuntimeError(sol.message)
    v,p = sol.y[:,-1]
    alpha = np.sqrt(2*w)*0.5*np.exp(1j*w*xf)*(v+1j*p/w)
    beta = np.sqrt(2*w)*0.5*np.exp(-1j*w*xf)*(v-1j*p/w)
    return alpha,beta


class PulseFLRWTests(unittest.TestCase):
    def test_zero_pulse_no_mixing(self):
        for xi,mu,q in [(0,1,.5),(1/6,1,1),(0,0,2)]:
            a,b=bogoliubov(q,mu,xi,0.0)
            self.assertLess(abs(b),2e-9)
            self.assertAlmostEqual(abs(a)**2-abs(b)**2,1.0,places=8)

    def test_massless_conformal_no_creation(self):
        for q in (.25,.5,1,2):
            a,b=bogoliubov(q,0,1/6,.2)
            self.assertLess(abs(b),2e-9)
            self.assertAlmostEqual(abs(a)**2-abs(b)**2,1.0,places=8)

    def test_nontrivial_minimal_and_massive_conformal(self):
        for xi,mu in [(0,1),(1/6,1),(0,0)]:
            for q in (.5,1,2):
                a,b=bogoliubov(q,mu,xi,.2)
                self.assertGreater(abs(b),1e-5)
                self.assertLess(abs(abs(a)**2-abs(b)**2-1),3e-9)

    def test_reported_reference_values(self):
        refs={(0,1,.5):.19192255,(0,1,1):.10052027,(0,1,2):.01297403,
              (1/6,1,.5):.05585819,(1/6,1,1):.02311043,(1/6,1,2):.00207850,
              (0,0,.5):.25558695,(0,0,1):.19427014,(0,0,2):.02748422}
        for (xi,mu,q),expected in refs.items():
            _,b=bogoliubov(q,mu,xi,.2)
            self.assertAlmostEqual(abs(b),expected,places=5)

    def test_zero_asymptotic_frequency_rejected(self):
        with self.assertRaises(ValueError):
            bogoliubov(0,0,1/6,.2)

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            bogoliubov(1,1,0,-1.1)
        with self.assertRaises(ValueError):
            bogoliubov(-1,1,0,.2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
