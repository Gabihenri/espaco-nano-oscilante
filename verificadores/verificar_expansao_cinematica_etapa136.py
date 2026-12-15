"""Etapa 136 — verifica séries cinemáticas exatas em z=sqrt(epsilon).

Requer sympy. Todas as comparações são simbólicas; não avalia os vértices.
"""
import sympy as sp

z = sp.symbols("z", positive=True)
t = -1-z**2
a, b = 1/sp.sqrt(3), sp.Rational(4, 5)
P, Q = sp.Integer(1), sp.Rational(7, 10)

x = -(t+2)/(7*t+6)
y = sp.sqrt(1-x**2)
S = (426-143*t-80*sp.sqrt(3)*sp.sqrt(-51*t**2-160*t-84))/(230*(7*t+6))
R = (17-10*S)/(8*sp.sqrt(3))
den = sp.simplify(a*R-b*(Q-S-x))
Sdot = sp.simplify(b*S*y/den)

expected_x = 1-8*z**2+56*z**4
expected_y = 4*z-22*z**3+sp.Rational(299,2)*z**5
S_star = (400*sp.sqrt(3)-569)/230
S2 = sp.Rational(384,23)-sp.Rational(1168,115)*sp.sqrt(3)
S4 = -sp.Rational(2688,23)+sp.Rational(195936,2875)*sp.sqrt(3)
expected_S = S_star+S2*z**2+S4*z**4
expected_den = 2*sp.sqrt(3)/3-sp.Rational(292,75)*sp.sqrt(3)*z**2
Sd1 = sp.Rational(192,23)-sp.Rational(2276,575)*sp.sqrt(3)
Sd3 = -sp.Rational(1056,23)+sp.Rational(364654,14375)*sp.sqrt(3)
expected_Sdot = Sd1*z+Sd3*z**3

def assert_series_zero(expr, order):
    remainder = sp.series(expr, z, 0, order).removeO()
    assert sp.simplify(remainder) == 0, sp.simplify(remainder)

assert_series_zero(x-expected_x, 6)
assert_series_zero(y-expected_y, 6)
assert_series_zero(S-expected_S, 6)
assert_series_zero(den-expected_den, 4)
assert_series_zero(Sdot-expected_Sdot, 5)
assert sp.simplify(Sd1-sp.Rational(8,5)*sp.sqrt(3)*S_star) == 0

print("PASS: x, y, S0, denominator and S0' series verified symbolically.")
print("S_star =", S_star)
print("S0 epsilon coefficient =", S2)
print("S0 epsilon^2 coefficient =", S4)
print("S0' z coefficient =", Sd1)
print("S0' z^3 coefficient =", Sd3)
print("NOTE: vertex expansions and N_L' leading coefficient remain open.")
