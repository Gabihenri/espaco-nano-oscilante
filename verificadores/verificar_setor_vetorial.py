#!/usr/bin/env python3
"""Verificação algébrica da eliminação do shift no setor vetorial.

Dependência: sympy
Executar: python verificar_setor_vetorial.py
"""
import sympy as sp

G, q, k, M2 = sp.symbols("G q k M2", positive=True, real=True)
pi_dot, S = sp.symbols("pi_dot S", real=True)

# M_Pl² = 1/(8πG).
M2_expr = 1 / (8 * sp.pi * G)

# L(k) = 1/2 [q²(pi'-S)² + (M_Pl²/2)k² S² - q²k² pi²].
L_shift = sp.Rational(1, 2) * (
    q**2 * (pi_dot - S)**2 + M2_expr * k**2 * S**2 / 2
)
S_solution = sp.solve(sp.diff(L_shift, S), S)[0]
S_expected = q**2 * pi_dot / (q**2 + M2_expr * k**2 / 2)
assert sp.simplify(S_solution - S_expected) == 0

K_eff = sp.factor(
    sp.diff(sp.diff(L_shift.subs(S, S_solution), pi_dot), pi_dot)
)
K_expected = q**2 * k**2 / (k**2 + 16 * sp.pi * G * q**2)
assert sp.simplify(K_eff - K_expected) == 0

omega2 = sp.factor(q**2 * k**2 / K_eff)
assert sp.simplify(omega2 - (k**2 + 16 * sp.pi * G * q**2)) == 0

print("OK: shift eliminado; K_V > 0 para q != 0, k != 0.")
print("Dispersão conforme: omega_V² = k² + 16πGq².")
