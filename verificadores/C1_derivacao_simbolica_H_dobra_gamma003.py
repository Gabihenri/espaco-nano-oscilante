#!/usr/bin/env python3
"""Verifica simbolicamente a fórmula de H na expansão da dobra C1."""
import sympy as sp

s, sigma, C, D, E, G, H = sp.symbols("s sigma C D E G H")
f = {(i, j): sp.symbols(f"f_{i}_{j}") for i in range(3) for j in range(7)}
delta = s**2
x = sigma*C*s + D*s**2 + sigma*E*s**3 + G*s**4 + sigma*H*s**5
series = sum(
    derivative * delta**i * x**j / (sp.factorial(i)*sp.factorial(j))
    for (i, j), derivative in f.items() if i + j <= 7
)
coefficient = sp.expand(series).coeff(s, 6)
coefficient = sp.expand(coefficient.subs(sigma**2, 1).subs(sigma**4, 1)
                        .subs(sigma**6, 1))
numerator = (
    C**6*f[0,6]/720 + C**4*D*f[0,5]/24 + C**4*f[1,4]/24
    + C**3*E*f[0,4]/6 + C**2*D**2*f[0,4]/4
    + C**2*D*f[1,3]/2 + C**2*G*f[0,3]/2
    + C**2*f[2,2]/4 + C*D*E*f[0,3] + C*E*f[1,2]
    + D**3*f[0,3]/6 + D**2*f[1,2]/2 + D*G*f[0,2]
    + D*f[2,1]/2 + E**2*f[0,2]/2 + G*f[1,1]
)
expected = sigma * (f[0,2]*C*H + numerator)
assert sp.simplify(coefficient - expected) == 0
closed_form = -numerator/(C*f[0,2])
assert sp.simplify(sp.solve(sp.Eq(expected, 0), H)[0] - closed_form) == 0
assert sp.simplify(coefficient/sigma - (f[0,2]*C*H + numerator)) == 0
print("PASS: coeficiente de ordem s^6 reconstruído exatamente.")
print("PASS: fórmula fechada de H verificada.")
print("PASS: H é comum aos dois ramos (o termo aparece como sigma*H).")
print("LIMIT: identidade formal; cálculo variacional numérico e convergência não verificados.")
