"""Verificador racional da etapa 46: velocidades e contato TT não colinear."""
import sympy as sp

c1 = c2 = sp.Integer(1)
b = sp.Integer(1)  # unidades: manter b simbólico no resultado final
f = -sp.Rational(9, 20)
Z = -2*f
Lambda4 = 100  # Lambda_EFT^4 / b
cT2 = sp.simplify(1 + 2*c2*sp.Rational(1,100)/f)
cL2 = sp.simplify(1 + 4*(c1+c2)*sp.Rational(1,100)/f)

# Para CM a 90 graus: sum_(ab)(cd) s_ab s_cd
# = k^4[(1+cT^2)^2 + 2 cT^4].
angular_factor = sp.simplify((1+cT2)**2 + 2*cT2**2)
contact_coeff = sp.simplify(
    8*(c1+c2)/(Lambda4*Z**2) * angular_factor
)

assert cT2 == sp.Rational(43,45)
assert cL2 == sp.Rational(13,15)
assert Z == sp.Rational(9,10)
assert contact_coeff == sp.Rational(61024,54675)

print("Z =", Z)
print("cT^2 =", cT2)
print("cL^2 =", cL2)
print("angular factor =", angular_factor)
print("V_contact / (k^4/b) =", contact_coeff)
print("decimal =", sp.N(contact_coeff, 12))
