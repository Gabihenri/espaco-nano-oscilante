#!/usr/bin/env python3
"""Verifica simbolicamente a fórmula do coeficiente G na dobra C1."""
import sympy as sp

s, sigma, C, D, E, G = sp.symbols("s sigma C D E G")
# Derivadas formais no ponto crítico: F_{eps^i Omega^j}.
f = {(i, j): sp.symbols(f"f_{i}_{j}") for i in range(3) for j in range(6)}
delta = s**2
x = sigma*C*s + D*s**2 + sigma*E*s**3 + G*s**4
# Só termos capazes de contribuir até s^5.
series = 0
for (i, j), derivative in f.items():
    if i + j <= 6:
        term = derivative * delta**i * x**j / (sp.factorial(i)*sp.factorial(j))
        series += term
coefficient = sp.expand(series).coeff(s, 5)
coefficient = sp.expand(coefficient.subs(sigma**2, 1).subs(sigma**3, sigma)
                        .subs(sigma**4, 1).subs(sigma**5, sigma))
expected_numerator = (
    f[0,2]*D*E
    + f[0,3]*(C**2*E + C*D**2)/2
    + f[0,4]*C**3*D/6
    + f[0,5]*C**5/120
    + f[1,1]*E
    + f[1,2]*C*D
    + f[1,3]*C**3/6
    + f[2,1]*C/2
)
expected = sigma * (f[0,2]*C*G + expected_numerator)
difference = sp.simplify(sp.expand(coefficient - expected))
assert difference == 0, f"Falha na identidade do coeficiente s^5: {difference}"
solution = sp.solve(sp.Eq(expected, 0), G)[0]
closed_form = -expected_numerator/(f[0,2]*C)
assert sp.simplify(solution - closed_form) == 0
# Verifica independência do sinal do ramo após dividir por sigma.
assert sp.simplify(coefficient / sigma - (f[0,2]*C*G + expected_numerator)) == 0
print("PASS: coeficiente s^5 reconstruído exatamente.")
print("PASS: solução para G coincide com a fórmula fechada.")
print("PASS: G é comum aos ramos sigma=±1.")
print("LIMIT: identidade formal; nenhuma derivada numérica ou convergência foi certificada.")
