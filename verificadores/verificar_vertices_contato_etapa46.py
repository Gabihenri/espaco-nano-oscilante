"""Verificador racional da etapa 46 com x=1/200, y=1/100."""
import sympy as sp

c1, c2 = sp.Rational(1,2), sp.Integer(1)
f = -sp.Rational(9,20)
Z = -2*f
Lambda4 = sp.Integer(100)  # Lambda_EFT^4 / b
x = sp.simplify(c1/Lambda4)
y = sp.simplify(c2/Lambda4)
cT2 = sp.simplify(1 + 2*c2*y/f)
cL2 = sp.simplify(1 + 4*(x+y)/f)

angular_factor = sp.simplify((1+cT2)**2 + 2*cT2**2)
contact_coeff = sp.simplify(
    8*(c1+c2)/(Lambda4*Z**2) * angular_factor
)

assert x == sp.Rational(1,200)
assert y == sp.Rational(1,100)
assert cT2 == sp.Rational(43,45)
assert cL2 == sp.Rational(13,15)
assert Z == sp.Rational(9,10)
assert contact_coeff == sp.Rational(15256,18225)

print("x,y =", x,y)
print("Z =", Z)
print("cT^2 =", cT2)
print("cL^2 =", cL2)
print("angular factor =", angular_factor)
print("V_contact / (k^4/b) =", contact_coeff)
print("decimal =", sp.N(contact_coeff,12))
