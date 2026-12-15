"""Verificação exata do canal longitudinal com parâmetros consistentes."""
import sympy as sp

b = sp.symbols("b", positive=True)
f = -sp.Rational(9,20)
Z = -2*f
c1, c2 = sp.Rational(1,2), sp.Integer(1)
Lambda4 = sp.Integer(100) # Lambda_EFT^4 / b
C = sp.simplify((c1+c2)/(Lambda4*b))
q = sp.sqrt(b)

assert c1/Lambda4 == sp.Rational(1,200)
assert c2/Lambda4 == sp.Rational(1,100)
g3 = sp.simplify(4*C*q/Z**sp.Rational(3,2))
g4 = sp.simplify(C/Z**2)
Lambda3 = sp.simplify(1/sp.sqrt(g3))
Lambda4scale = sp.simplify(g4**(-sp.Rational(1,4)))

assert sp.simplify(g3 - sp.sqrt(10)/(45*sp.sqrt(b))) == 0
assert sp.simplify(g4 - sp.Rational(1,54)/b) == 0
assert sp.simplify(Lambda3/b**sp.Rational(1,4) -
                   3*2**sp.Rational(3,4)*5**sp.Rational(1,4)/2) == 0
assert sp.simplify(Lambda4scale/b**sp.Rational(1,4) -
                   54**sp.Rational(1,4)) == 0

print("Z =", Z)
print("g3 =", g3)
print("g4 =", g4)
print("Lambda3/b^(1/4) =", sp.N(Lambda3/b**sp.Rational(1,4)))
print("Lambda4/b^(1/4) =", sp.N(Lambda4scale/b**sp.Rational(1,4)))
