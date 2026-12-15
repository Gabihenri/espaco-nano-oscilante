"""Verificador exato da amplitude angular TT->TT (etapa 48)."""
import sympy as sp

c = sp.symbols("c", real=True)
c1, c2 = sp.Rational(1,2), sp.Integer(1)
Z = sp.Rational(9,10)
Lambda4_over_b = sp.Integer(100)
cT2, cL2 = sp.Rational(43,45), sp.Rational(13,15)

A = sp.simplify(2*c1*cT2+c2)
B = sp.simplify(2*c1+c2)

M_contact = sp.factor(
    8*(c1+c2)/(Lambda4_over_b*Z**2) *
    ((1+cT2)**2 + 2*(c**2+cT2**2))
)
M_t = sp.factor(
    16*(A-B*c)**2/(Lambda4_over_b**2*Z**3*cL2)
)
M_u = sp.factor(
    16*(A+B*c)**2/(Lambda4_over_b**2*Z**3*cL2)
)
M_exchange = sp.factor(M_t+M_u)
M_total = sp.factor(M_contact+M_exchange)

assert A == sp.Rational(88,45)
assert B == 2
assert sp.simplify(M_contact - 8*(675*c**2+1907)/18225) == 0
assert sp.simplify(M_t - 32*(45*c-44)**2/6396975) == 0
assert sp.simplify(M_u - 32*(45*c+44)**2/6396975) == 0
assert sp.simplify(M_exchange - 64*(2025*c**2+1936)/6396975) == 0
assert sp.simplify(M_total - 8*(50625*c**2+136969)/1279395) == 0

at_90 = [sp.simplify(expr.subs(c,0)) for expr in
         (M_contact,M_exchange,M_total)]
at_collinear = [sp.simplify(expr.subs(c,1)) for expr in
                (M_contact,M_exchange,M_total)]
ratio = sp.factor(M_exchange/M_contact)

assert at_90 == [
    sp.Rational(15256,18225),
    sp.Rational(123904,6396975),
    sp.Rational(1095752,1279395)
]
assert sp.simplify(at_collinear[0] - sp.Rational(1,1)) != 0

print("A =", A, "B =", B)
print("contact =", M_contact)
print("t =", M_t)
print("u =", M_u)
print("exchange =", M_exchange)
print("total =", M_total)
print("exchange/contact =", ratio)
print("90 degrees =", at_90)
print("collinear limit =", at_collinear)
print("ratio 90 degrees =", sp.N(ratio.subs(c,0),12))
print("ratio collinear limit =", sp.N(ratio.subs(c,1),12))
