#!/usr/bin/env python3
"""Verificação simbólica do fechamento linear do modo axial.

Dependência: sympy
Executar: python verificar_modo_axial_linear.py

Verifica que o resíduo da equação espacial de traço se anula quando se
impõem a Klein–Gordon do modo e as duas equações de Friedmann do background.
"""
import sympy as sp

G, q, k, Lambda, a, H, X, X1 = sp.symbols(
    "G q k Lambda a H X X1", nonzero=True, real=True
)

# Restrição Hamiltoniana + restrição de momento.
F = (
    4 * sp.pi * G * q * k * X
    - 12 * sp.pi * G * H * q * X1 / k
) / (k**2 + 12 * sp.pi * G * q**2)

# Equação espacial sem traço.
P = F - 16 * sp.pi * G * q * X / k

# Klein–Gordon: X'' = -2 H X' -(k²+16πGq²)X.
X2 = -2 * H * X1 - (k**2 + 16 * sp.pi * G * q**2) * X
Hp = Lambda * a**2 / 3

# Derivadas totais: X'=X1, X''=X2, H'=Hp, a'=Ha.
F1 = (
    sp.diff(F, X) * X1
    + sp.diff(F, X1) * X2
    + sp.diff(F, H) * Hp
)
P1 = (
    sp.diff(P, X) * X1
    + sp.diff(P, X1) * X2
    + sp.diff(P, H) * Hp
)
F2 = (
    sp.diff(F1, X) * X1
    + sp.diff(F1, X1) * X2
    + sp.diff(F1, H) * Hp
    + sp.diff(F1, a) * H * a
)

# δp_k = (q k X/3 - q² F)/a².
trace_residual = sp.factor(
    F2
    + H * (P1 + 2 * F1)
    + (2 * Hp + H**2) * P
    + sp.Rational(1, 3) * k**2 * (F - P)
    - 4 * sp.pi * G * (q * k * X / 3 - q**2 * F)
)

# Impõe H² = Lambda a²/3 + 4πGq² por redução polinomial em H.
background_polynomial = sp.Poly(
    H**2 - (Lambda * a**2 / 3 + 4 * sp.pi * G * q**2), H
)
residual_polynomial = sp.Poly(sp.together(trace_residual), H)
remainder = sp.factor(
    sp.rem(residual_polynomial, background_polynomial).as_expr()
)

assert remainder == 0, f"Resíduo não nulo: {remainder}"
print("OK: a equação espacial de traço fecha identicamente.")
print("Hipóteses: k != 0; q real; background FLRW satisfaz Friedmann.")
