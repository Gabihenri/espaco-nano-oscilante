#!/usr/bin/env python3
"""Etapa 188: incompatibilidade entre pulso FLRW e escalar canônico."""
import math
import unittest

EPS = 0.2
KAPPA = 1.0


def geometry(x, eps=EPS, a0=1.0, tau=1.0, kappa=KAPPA):
    t = math.tanh(x)
    f = 1.0 - t*t
    fx = -2.0*f*t
    fxx = 4.0*f - 6.0*f*f
    A = 1.0 + eps*f
    if eps <= -1.0 or A <= 0.0 or a0 <= 0.0 or tau <= 0.0 or kappa <= 0.0:
        raise ValueError("parâmetros fora do domínio físico adotado")
    H = eps/(a0*tau) * fx/(A*A)
    Hdot = eps/(a0*a0*tau*tau) * (fxx*A - 2.0*eps*fx*fx)/(A**4)
    rho = 3.0*H*H/kappa
    pressure = -(2.0*Hdot + 3.0*H*H)/kappa
    return H, Hdot, rho, pressure


def canonical_reconstruction(x, potential=0.0):
    H, Hdot, rho, pressure = geometry(x)
    kinetic_squared = -2.0*Hdot/KAPPA
    # If a canonical scalar existed, V=(rho-p)/2 and rho+p=phidot^2.
    V_required = (rho-pressure)/2.0
    return kinetic_squared, V_required, rho, pressure


def boundary(eps=EPS):
    if eps <= 0.0:
        raise ValueError("a expressão fechada desta etapa requer eps positivo")
    y = (-3.0 + math.sqrt(9.0 + 4.0*eps*(1.0+eps)))/(2.0*eps)
    return math.atanh(math.sqrt(y))


class CanonicalScalarTests(unittest.TestCase):
    def test_boundary(self):
        self.assertAlmostEqual(boundary(), 0.7321734457568836, places=14)

    def test_required_kinetic_nonnegative_only_in_central_interval(self):
        xb = boundary()
        for x in (0.0, 0.2, -0.5, xb-1e-4, -xb+1e-4):
            kinetic2, _, _, _ = canonical_reconstruction(x)
            self.assertGreaterEqual(kinetic2, -1e-12)
        for x in (xb+1e-4, -xb-1e-4, 1.0, -1.0, 2.0, -2.0):
            kinetic2, _, _, _ = canonical_reconstruction(x)
            self.assertLess(kinetic2, 0.0)

    def test_boundary_kinetic_vanishes(self):
        xb = boundary()
        for x in (-xb, xb):
            kinetic2, _, _, _ = canonical_reconstruction(x)
            self.assertAlmostEqual(kinetic2, 0.0, places=12)

    def test_potential_cannot_change_nec(self):
        # For any V, (1/2 phidot^2+V)+(1/2 phidot^2-V)=phidot^2.
        for V in (-1e6, -3.2, 0.0, 7.1, 1e6):
            phidot2 = 0.37
            rho = 0.5*phidot2 + V
            pressure = 0.5*phidot2 - V
            self.assertAlmostEqual(rho+pressure, phidot2, places=12)

    def test_geometry_reconstruction_identity(self):
        for x in (-2.0, -1.0, -0.2, 0.0, 0.4, 1.0, 2.0):
            _, Hdot, rho, pressure = geometry(x)
            self.assertAlmostEqual(rho+pressure, -2.0*Hdot/KAPPA, places=12)

    def test_rejects_invalid_parameters(self):
        with self.assertRaises(ValueError):
            geometry(0.0, eps=-1.0)
        with self.assertRaises(ValueError):
            geometry(0.0, a0=0.0)
        with self.assertRaises(ValueError):
            geometry(0.0, tau=0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
