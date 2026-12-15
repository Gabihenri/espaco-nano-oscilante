"""Etapa 129 — verificação algébrica dos zeros angulares de V_L."""
import sympy as sp

c1,c2,x = sp.symbols("c1 c2 x", real=True)
a2 = sp.Rational(1,3)
H = -a2*(2*c1+c2) + x*(-2*c1+(2*a2-3)*c2)
H_expected = -((6*c1+7*c2)*x+(2*c1+c2))/3
assert sp.factor(H-H_expected) == 0

den = 6*c1+7*c2
num = 2*c1+c2
xstar = -num/den
assert sp.factor(H.subs(x,xstar)) == 0

identity = sp.expand(den**2-num**2)
assert sp.factor(identity-16*(c1+c2)*(2*c1+3*c2)) == 0

# If c1+c2 != 0, strict interior root iff the product is positive.
# Boundary x*=-1 occurs on 2*c1+3*c2=0.
assert sp.factor(xstar.subs(c2,-sp.Rational(2,3)*c1)+1) == 0

# At x=1, H(1) is proportional to c1+c2.
assert sp.factor(H.subs(x,1)+sp.Rational(8,3)*(c1+c2)) == 0

# Example roots quoted in the report.
examples = [
    (1,1,sp.Rational(-3,13)),
    (1,0,sp.Rational(-1,3)),
    (1,-sp.Rational(1,2),sp.Rational(-3,5)),
    (1,-sp.Rational(2,3),sp.Integer(-1)),
]
for u,v,expected in examples:
    got=sp.simplify(xstar.subs({c1:u,c2:v}))
    assert got == expected, (u,v,got,expected)

print("H(x) =",sp.factor(H))
print("x* =",sp.factor(xstar))
print("den^2-num^2 =",sp.factor(identity))
print("H(1) =",sp.factor(H.subs(x,1)))
print("PASS: angular root and coefficient-region identities.")
