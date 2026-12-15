#!/usr/bin/env python3
"""Etapa 187: reconstrução efetiva de fonte e condições de energia no pulso FLRW."""
import math
import unittest

EPS = 0.2
A0 = 1.0
TAU = 1.0
KAPPA = 1.0  # normalização positiva; apenas os sinais são relevantes


def geometry(x, eps=EPS, a0=A0, tau=TAU, kappa=KAPPA):
    t = math.tanh(x)
    f = 1.0 - t*t
    fx = -2.0*f*t
    fxx = 4.0*f - 6.0*f*f
    A = 1.0 + eps*f
    if A <= 0:
        raise ValueError("fator de escala não positivo")
    H = eps/(a0*tau) * fx/(A*A)
    Hdot = eps/(a0*a0*tau*tau) * (fxx*A - 2.0*eps*fx*fx)/(A**4)
    rho = 3.0*H*H/kappa
    pressure = -(2.0*Hdot + 3.0*H*H)/kappa
    return {
        "a": a0*A, "H": H, "Hdot": Hdot, "rho": rho, "p": pressure,
        "nec": rho+pressure, "sec": rho+3.0*pressure,
    }


def nec_boundary(eps=EPS):
    # Solve eps*y^2 + 3*y - (1+eps) = 0 for its positive root.
    if eps <= 0:
        raise ValueError("esta fórmula de fronteira foi definida para eps > 0")
    y = (-3.0 + math.sqrt(9.0 + 4.0*eps*(1.0+eps)))/(2.0*eps)
    return math.atanh(math.sqrt(y))


def conservation_residual(x, h=1e-5):
    # tau=1 here: d/dt = (1/a) d/deta = (1/a) d/dx.
    plus = geometry(x+h)
    minus = geometry(x-h)
    center = geometry(x)
    drho_dx = (plus["rho"]-minus["rho"])/(2.0*h)
    return drho_dx/center["a"] + 3.0*center["H"]*center["nec"]


class EffectiveSourceTests(unittest.TestCase):
    def test_boundary_and_signs(self):
        xb = nec_boundary()
        self.assertAlmostEqual(xb, 0.7321734458, places=9)
        for x in (0.0, 0.2, -0.5):
            self.assertGreater(geometry(x)["nec"], 0.0)
        for x in (1.0, -1.0, 2.0, -2.0):
            g = geometry(x)
            self.assertLess(g["nec"], 0.0)  # NEC violation
            self.assertLess(g["sec"], 0.0)  # SEC violation
            self.assertGreaterEqual(g["rho"], 0.0)

    def test_weak_energy_condition_violation(self):
        for x in (1.0, -1.0, 2.0, -2.0):
            g = geometry(x)
            self.assertFalse(g["rho"] >= 0.0 and g["nec"] >= 0.0)

    def test_center_and_asymptotic_limits(self):
        c = geometry(0.0)
        self.assertAlmostEqual(c["H"], 0.0, places=14)
        self.assertAlmostEqual(c["rho"], 0.0, places=14)
        self.assertGreater(c["p"], 0.0)
        for x in (-12.0, 12.0):
            g = geometry(x)
            self.assertLess(abs(g["H"]), 1e-9)
            self.assertLess(abs(g["Hdot"]), 1e-8)
            self.assertLess(abs(g["rho"]), 1e-15)
            self.assertLess(abs(g["p"]), 1e-8)

    def test_conservation_on_grid(self):
        residuals = [abs(conservation_residual(i/10)) for i in range(-40, 41)]
        self.assertLess(max(residuals), 1e-8)

    def test_positive_scale(self):
        for x in (-10,-2,-1,0,1,2,10):
            self.assertGreater(geometry(x)["a"], 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
