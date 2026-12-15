"""Reproduces the scalar reduced-action benchmark in stage 41.

All numbers are exact rationals. The dimensionless variable is r=p_phys**2/b,
with M_Pl=1, b=1, Lambda=0, x=c1*b/Lambda_EFT**4=1/100, y=0.
"""
import sympy as sp

r = sp.symbols("r", positive=True)
M = sp.Integer(1)
b = sp.Integer(1)
f = -sp.Rational(11, 25)
H2 = sp.Rational(47, 100)
H = sp.sqrt(H2)
F0 = -sp.Rational(141, 100)
c1b2_over_cutoff4 = sp.Rational(1, 100)
c2b2_over_cutoff4 = sp.Integer(0)

# Coefficient of u**2 in the material action for a longitudinal mode.
C_E = -F0 / 2 + b*f + 4*(c1b2_over_cutoff4+c2b2_over_cutoff4)
D = r - 3*b*f

K = sp.factor(-M**2*b*f/D)
B = sp.factor(2*b**2*f**2/(H*D))

# Background identities: b_dot=-2 H b, H_dot=b f/M_Pl**2,
# f_dot=-2 H(f+1/2), and D_dot=-3 b f_dot in physical-momentum form.
log_B_dot = (
    -2*H
    - 4*H*(f+sp.Rational(1, 2))/f
    - b*f/(M**2*H)
    - 6*H*b*(f+sp.Rational(1, 2))/D
)
B_dot = sp.factor(B*log_B_dot)
V = sp.factor(C_E - b**3*f**3/(H**2*M**2*D))
G = sp.factor(V-B_dot/2)

expected_G = (7625*r**2 + 27170*r + 24321)/(40*(25*r+33)**2)
assert sp.simplify(G-expected_G) == 0
assert sp.factor(K) == sp.Rational(11, 1)/(25*r+33)
assert sp.factor(G).is_positive is not False

print("C_E =", C_E)
print("K(r) =", K)
print("G(r) =", G)
print("G(r) numerator coefficients =", sp.Poly(sp.together(G).as_numer_denom()[0], r).all_coeffs())
print("G(0) =", sp.simplify(G.subs(r, 0)))
print("lim G(r), r->infinity =", sp.limit(G, r, sp.oo))
print("lim K(r)*r, r->infinity =", sp.limit(K*r, r, sp.oo))
print("lim (G/K)/r, r->infinity =", sp.limit((G/K)/r, r, sp.oo))
print("G positive for r>=0: numerator and denominator have positive coefficients.")
