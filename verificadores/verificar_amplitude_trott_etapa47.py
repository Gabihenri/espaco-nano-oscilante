"""Verificador racional da amplitude árvore TT->TT a 90 graus (etapa 47 corrigida)."""
import sympy as sp

c1, c2 = sp.Rational(1, 2), sp.Integer(1)
Z = sp.Rational(9, 10)
Lambda4_over_b = sp.Integer(100)
cT2, cL2 = sp.Rational(43,45), sp.Rational(13,15)

angular_factor = sp.simplify((1+cT2)**2 + 2*cT2**2)
M_contact = sp.simplify(8*(c1+c2)/(Lambda4_over_b*Z**2)*angular_factor)
C = sp.simplify(2*c1*cT2+c2)
M_crossed = sp.simplify(16*C**2/(Lambda4_over_b**2*Z**3*cL2))
M_exchange = sp.simplify(2*M_crossed)
M_total = sp.simplify(M_contact+M_exchange)

assert C == sp.Rational(88,45)
assert M_contact == sp.Rational(15256,18225)
assert M_crossed == sp.Rational(61952,6396975)
assert M_exchange == sp.Rational(123904,6396975)
assert M_total == sp.Rational(1095752,1279395)

print("2*c1*cT^2+c2 =", C)
print("M_contact/(k^4/b) =", M_contact, float(M_contact))
print("M_t/(k^4/b) =", M_crossed, float(M_crossed))
print("M_u/(k^4/b) =", M_crossed, float(M_crossed))
print("M_exchange/(k^4/b) =", M_exchange, float(M_exchange))
print("M_total/(k^4/b) =", M_total, float(M_total))
print("relative exchange/contact (%) =", sp.N(M_exchange/M_contact*100,12))
