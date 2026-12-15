"""Verificação exata do canal longitudinal da etapa 45."""
import sympy as sp

b = sp.symbols("b", positive=True)
f = -sp.Rational(9, 20)
Z = -2*f
C = sp.Rational(1, 50)/b
q = sp.sqrt(b)

g3 = sp.simplify(4*C*q/Z**sp.Rational(3, 2))
g4 = sp.simplify(C/Z**2)
Lambda3 = sp.simplify(1/sp.sqrt(g3))
Lambda4 = sp.simplify(g4**(-sp.Rational(1, 4)))

assert sp.simplify(g3 - 4*sp.sqrt(10)/(135*sp.sqrt(b))) == 0
assert sp.simplify(g4 - sp.Rational(2,81)/b) == 0
assert sp.simplify(Lambda3/b**sp.Rational(1,4) -
                   (3*sp.sqrt(3)*40**sp.Rational(1,4)/4)) == 0
assert sp.simplify(Lambda4/b**sp.Rational(1,4) -
                   (3*2**sp.Rational(3,4)/2)) == 0

print("Z =", Z)
print("g3 =", g3, "≈", sp.N(g3.subs(b,1)))
print("g4 =", g4, "≈", sp.N(g4.subs(b,1)))
print("Lambda3/b^(1/4) =", sp.N(Lambda3/b**sp.Rational(1,4)))
print("Lambda4/b^(1/4) =", sp.N(Lambda4/b**sp.Rational(1,4)))
