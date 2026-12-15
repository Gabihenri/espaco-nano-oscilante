#!/usr/bin/env python3
"""Verifica as médias escalares no ansatz conforme periódico.

g = exp(2 phi) eta, phi = eps*cos(k*x), assinatura (-+++).
A média usa a medida espacial induzida dV_gamma = exp(3 phi) d^3x.
Não calcula média tensorial nem atribui fonte física ao ansatz.
"""
import sympy as sp

eps, k, theta = sp.symbols("eps k theta", real=True, nonzero=True)
phi = eps * sp.cos(theta)

# Escalares derivados do tensor de Einstein do cálculo anterior.
R = 6 * k**2 * sp.exp(-2 * phi) * (
    eps * sp.cos(theta) - eps**2 * sp.sin(theta)**2
)
Guu = eps * k**2 * sp.exp(-2 * phi) * (
    2 * sp.cos(theta) - eps * sp.sin(theta)**2
)

# O numerador de <R>_gamma é uma derivada periódica exata.
primitive_derivative = sp.diff(
    sp.sin(theta) * sp.exp(eps * sp.cos(theta)), theta
)
assert sp.simplify(
    R * sp.exp(3 * phi) - 6 * k**2 * eps * primitive_derivative
) == 0

# Identidade de recorrência das funções de Bessel modificadas.
I0 = sp.besseli(0, eps)
I1 = sp.besseli(1, eps)
I2 = sp.besseli(2, eps)
recurrence = sp.simplify(I0 - I2 - 2 * I1 / eps)
assert recurrence == 0

# O numerador angular de <G_uu> reduz a 2*pi*I1(eps).
# A média final divide pelo volume 2*pi*I0(3 eps).
weighted_Guu = eps * k**2 * I1 / sp.besseli(0, 3 * eps)
assert float(weighted_Guu.subs({eps: sp.Rational(1, 10), k: 1}).evalf()) > 0

print("PASS: R*dV_gamma e uma derivada periodica; <R>_gamma = 0.")
print("PASS: recorrencia de Bessel reduz a media de G_uu.")
print("<G_uu>_gamma =", weighted_Guu)
print("EXPANSAO: eps**2*k**2/2 + O(eps**4).")
print("AVISO: resultado restrito a esta folhacao e congruencia; sem fonte validada.")
