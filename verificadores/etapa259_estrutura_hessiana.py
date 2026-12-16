#!/usr/bin/env python3
"""Etapa 259: estrutura polinomial da Hessiana e cota por norma de Frobenius.
Estimativas em ponto flutuante: não é certificado intervalar rigoroso.
"""
import importlib.util
from pathlib import Path
import unittest
import numpy as np

path = Path(__file__).with_name("avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py")
spec = importlib.util.spec_from_file_location("etapa258_model", path)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
zero = np.zeros(4)
identity = np.eye(4)


def matrix_at(t, mu):
    return np.asarray(base.hessian_at_independent_amplitudes(
        float(t), tuple(float(x) for x in mu))[2], dtype=float)


def coefficients(t):
    m0 = matrix_at(t, zero)
    linear = []
    for i in range(4):
        e = zero.copy()
        e[i] = 1.0
        linear.append(matrix_at(t, e) - m0)
    mixed = []
    for i in (0, 1):
        ei, eh = zero.copy(), zero.copy()
        ei[i], eh[3] = 1.0, 1.0
        mixed.append(matrix_at(t, ei+eh)-matrix_at(t, ei)-matrix_at(t, eh)+m0)
    return m0, linear, mixed


def reconstruct(mu, coeff):
    m0, linear, mixed = coeff
    out = m0.copy()
    for i in range(4):
        out += mu[i]*linear[i]
    out += mu[3]*mu[0]*mixed[0] + mu[3]*mu[1]*mixed[1]
    return (out+out.T)/2


def frob(m):
    return float(np.linalg.norm(m, ord="fro"))*(1+1e-12)+1e-14


def cube_report(t):
    m0, linear, mixed = coefficients(t)
    if not np.allclose(m0, identity, rtol=1e-10, atol=1e-10):
        raise AssertionError("O vetor nulo não recuperou a identidade.")
    c1 = sum(frob(m) for m in linear)
    c2 = sum(frob(m) for m in mixed)
    radius = (-c1+np.sqrt(c1*c1+4*c2))/(2*c2) if c2 else 1/c1
    safe = 0.99*radius
    lower = 1-c1*safe-c2*safe**2
    return {"t":float(t),"C1":c1,"C2":c2,"raio_limite":float(radius),
            "raio_interno":float(safe),"cota_inferior":float(lower)}


class Etapa259Tests(unittest.TestCase):
    def test_zero_is_identity(self):
        for t in (-2.,0.,2.):
            np.testing.assert_allclose(matrix_at(t,zero),identity,rtol=1e-10,atol=1e-10)

    def test_polynomial_reconstruction_off_grid(self):
        probes=((.7,-1.3,2.2,-.4),(-3.1,.25,-1.7,1.2),
                (4.,-2.5,.6,-3.),(.125,.875,-.375,2.25))
        for t in (-2.,0.,2.):
            coeff=coefficients(t)
            for mu in probes:
                np.testing.assert_allclose(matrix_at(t,mu),reconstruct(mu,coeff),
                                           rtol=2e-9,atol=2e-10)

    def test_conservative_cube_bound(self):
        directions=((.2,-.4,.1,.3),(-.6,.25,-.35,-.5),(.75,.5,-.2,.4))
        for t in (-2.,0.,2.):
            report=cube_report(t)
            self.assertGreater(report["raio_interno"],0.)
            self.assertGreater(report["cota_inferior"],0.)
            for direction in directions:
                mu=tuple(report["raio_interno"]*x for x in direction)
                self.assertTrue(np.all(np.linalg.eigvalsh(matrix_at(t,mu))>0.))


if __name__ == "__main__":
    for tv in (-2.,0.,2.):
        print(cube_report(tv))
    unittest.main(verbosity=2)
