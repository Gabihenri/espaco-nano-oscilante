#!/usr/bin/env python3
"""Verifica simbolicamente a fórmula de H na expansão da dobra C1."""
import sympy as sp

s, sigma, C, D, E, G, H = sp.symbols("s sigma C D E G H")
f = {(i, j): sp.symbols(f"f_{i}_{j}") for i in range(4) for j in range(7)}
x = sigma*C*s + D*s**2 + sigma*E*s**3 + G*s**4 + sigma*H*s**5
series = sum(v*s**(2*i)*x**j/(sp.factorial(i)*sp.factorial(j))
             for (i, j), v in f.items() if 2*i+j <= 6)
coefficient = sp.expand(series).coeff(s, 6)
numerator = (C**6*f[0,6]/720 + C**4*D*f[0,5]/24 + C**4*f[1,4]/24
 + C**3*E*f[0,4]/6 + C**2*D**2*f[0,4]/4 + C**2*D*f[1,3]/2
 + C**2*G*f[0,3]/2 + C**2*f[2,2]/4 + C*D*E*f[0,3]
 + C*E*f[1,2] + D**3*f[0,3]/6 + D**2*f[1,2]/2
 + D*G*f[0,2] + D*f[2,1]/2 + E**2*f[0,2]/2
 + G*f[1,1] + f[3,0]/6)
expected = C*H*f[0,2] + numerator

# sigma is a branch label, not a free Taylor variable: test sigma=+1 and -1.
for branch in (1, -1):
    assert sp.simplify((coefficient-expected).subs(sigma, branch)) == 0
    assert sp.simplify(
        (sp.solve(sp.Eq(expected.subs(sigma, branch), 0), H)[0]
         + numerator/(C*f[0,2]))
    ) == 0

assert sp.simplify(coefficient.subs(sigma, 1)
                   - coefficient.subs(sigma, -1)) == 0
print("PASS: coeficiente s^6 reconstruído exatamente nos dois ramos.")
print("PASS: fórmula fechada H=-N_H/(C F_02) verificada.")
print("PASS: coeficiente independente do sinal do ramo.")
print("LIMIT: identidade formal; cálculo variacional numérico e convergência não verificados.")
