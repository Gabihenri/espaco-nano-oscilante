#!/usr/bin/env python3
"""Verificações algébricas do setor tensorial do triplo-gradiente.

Dependência: sympy
Executar: python verificar_setor_tensorial.py
"""
import sympy as sp

G, q, a, rho, H, Lambda = sp.symbols(
    "G q a rho H Lambda", positive=True, real=True
)
Mpl2 = 1 / (8 * sp.pi * G)

# Coeficiente da massa na ação, após fatorar M_Pl²/8.
matter_mass_coefficient = (q**2 / 4) / (Mpl2 / 8)
assert sp.simplify(matter_mass_coefficient - 16 * sp.pi * G * q**2) == 0

# Relação entre a massa física e a densidade do background.
rho_background = 3 * q**2 / (2 * a**2)
mT2 = 16 * sp.pi * G * q**2 / a**2
assert sp.simplify(mT2 - (32 * sp.pi * G / 3) * rho_background) == 0

# Relação com Friedmann: H² = Lambda/3 + 4πGq²/a².
friedmann_rhs = Lambda / 3 + 4 * sp.pi * G * q**2 / a**2
assert sp.simplify(mT2 - 4 * (friedmann_rhs - Lambda / 3)) == 0

print("OK: coeficiente tensorial, densidade e relação de Friedmann.")
print("m_T² = 16πG q²/a² = (32πG/3) rho = 4(H² - Lambda/3).")
