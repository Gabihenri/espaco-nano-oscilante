"""Verificação racional do power counting consistente da etapa 44."""
import sympy as sp

f = -sp.Rational(9, 20)
Z = -2*f
Lambda4_over_b = sp.Integer(100)
c1, c2 = sp.Rational(1,2), sp.Integer(1)
assert c1/Lambda4_over_b == sp.Rational(1,200)
assert c2/Lambda4_over_b == sp.Rational(1,100)

# Envelopes conservadores: 2(|c1|+|c2|) para L3 e L4.
g3_coeff = sp.simplify(2*(abs(c1)+abs(c2))/(Lambda4_over_b*Z**sp.Rational(3,2)))
g4_coeff = sp.simplify(2*(abs(c1)+abs(c2))/(Lambda4_over_b*Z**2))
Lambda3 = sp.simplify(g3_coeff**(-sp.Rational(1,2)))
Lambda4 = sp.simplify(g4_coeff**(-sp.Rational(1,4)))

assert f == -sp.Rational(9,20)
assert Lambda3**2 == sp.Rational(100,3)*Z**sp.Rational(3,2)
assert Lambda4**4 == sp.Rational(100,3)*Z**2

eps = sp.Rational(1,10**6)
H_over_Lpc = sp.sqrt(sp.Rational(19,40))*eps/Lambda4
p_over_H = 1/sp.sqrt(H_over_Lpc)
p_over_Lpc = sp.sqrt(H_over_Lpc)
r = sp.simplify(sp.Rational(19,40)/H_over_Lpc)

print("Z =", Z)
print("Lambda3/b^(1/4) =", sp.N(Lambda3,12))
print("Lambda4/b^(1/4) =", sp.N(Lambda4,12))
print("H/Lambda_pc =", sp.N(H_over_Lpc,12))
print("p/H =", sp.N(p_over_H,12))
print("p/Lambda_pc =", sp.N(p_over_Lpc,12))
print("r =", sp.N(r,12))
