"""Reproduz o power counting da etapa 44 com racionais exatos.

O cálculo é uma estimativa de envelopes de operadores, não uma prova de unitariedade.
"""
import sympy as sp

f = -sp.Rational(9, 20)
Z = -2*f
Lambda4_over_b = sp.Integer(100)  # y=b/Lambda_EFT^4=1/100
q_over_sqrtb = sp.Integer(1)

# Envelope: |c1|+|c2|=2.
g3_coeff = sp.Rational(4, 1) / (Lambda4_over_b * Z**sp.Rational(3, 2))
g4_coeff = sp.Rational(2, 1) / (Lambda4_over_b * Z**2)

# Lambda_3 / b^(1/4) and Lambda_4 / b^(1/4).
Lambda3 = sp.simplify((1/g3_coeff)**sp.Rational(1, 2))
Lambda4 = sp.simplify((1/g4_coeff)**sp.Rational(1, 4))

assert sp.simplify(Lambda3**2 - sp.Rational(100,4)*Z**sp.Rational(3,2)) == 0
assert sp.simplify(Lambda4**4 - sp.Rational(100,2)*Z**2) == 0

eps = sp.Rational(1, 10**6)  # b^(1/4)/M_Pl
H_over_Lpc = sp.sqrt(sp.Rational(19,40))*eps/Lambda4
p_over_H = 1/sp.sqrt(H_over_Lpc)
p_over_Lpc = sp.sqrt(H_over_Lpc)
r = sp.simplify(sp.Rational(19,40)**sp.Rational(1,2) * Lambda4 / eps)

print("Z=-2f =", Z)
print("Lambda3/b^(1/4) =", Lambda3, float(Lambda3))
print("Lambda4/b^(1/4) =", Lambda4, float(Lambda4))
print("H/Lambda_pc =", H_over_Lpc, float(H_over_Lpc))
print("p/H =", float(p_over_H))
print("p/Lambda_pc =", float(p_over_Lpc))
print("r =", r, float(r))
