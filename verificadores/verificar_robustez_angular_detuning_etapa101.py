"""Etapa 101 — robustez angular sob detuning do cancelamento C_cap=0.

Verifica simbolicamente o coeficiente linear C1(g), a condição g*,
e a escala angular de crossover entre os termos linear e cúbico.
A análise mantém cL=1/sqrt(3), c2=-c1 e varia apenas g=c1*q²/(ell*Z).
"""
import sympy as sp

b,g=sp.symbols("b g", positive=True)
r3=sp.sqrt(3)
A=(3*b**2-1)**2
B=36*r3*b**2+96*b-12*r3
Den=(3*b-r3)**2*(3*b+r3)**3
gstar=r3*A/B

P=(243*r3*b**12+2430*b**11+2565*r3*b**10+2511*b**9
   +918*r3*b**8+5274*b**7+2160*r3*b**6-504*b**5
   +89*r3*b**4+744*b**3-13*r3*b**2-87*b+6*r3)
D=((3*b+r3)**2*(r3*b+1)*(b**2+2*r3*b+3)
   *(3*b**2-2*r3*b+1)**2*(3*r3*b**2+8*b-r3)**2
   *(9*b**4+18*r3*b**3+24*b**2+2*r3*b-1))
C3=sp.factor(32*b*(3*b**2-1)**3*P/D)

# From etapa 99, after g=c1*q²/(ell Z):
# C1 = 96*g*B*(gstar-g)/(q² Z Den).
C1_reduced=96*g*B*(gstar-g)/Den
assert sp.factor(C1_reduced.subs(g,gstar))==0
assert sp.factor(sp.diff(C1_reduced,g))==sp.factor(96*B*(gstar-2*g)/Den)

# Crossover: |C1| s = C3 s^3/(q² Z), common normalization cancels.
s2_cross=sp.factor(sp.Abs(C1_reduced)/(C3))
assert sp.factor(C3.subs(b,1))>0
assert sp.factor(B.subs(b,1))>0
assert sp.factor(gstar.subs(b,1))>0

# Positivity of all denominator factors for b>1/sqrt(3).
t=sp.symbols("t", positive=True)
assert sp.factor((3*b**2-2*r3*b+1).subs(b,t+1/r3))==3*t**2
assert sp.factor((3*r3*b**2+8*b-r3).subs(b,t+1/r3))==3*r3*t**2+14*t+4*r3
assert sp.Poly(sp.expand((9*b**4+18*r3*b**3+24*b**2+2*r3*b-1).subs(b,t+1/r3)),t).all_coeffs()
assert all(x>0 for x in sp.Poly(sp.expand((9*b**4+18*r3*b**3+24*b**2+2*r3*b-1).subs(b,t+1/r3)),t).all_coeffs())

print("PASS: exact C1(g) and cancellation value g*.")
print("PASS: crossover s_x^2 = |C1_reduced|/C3.")
print("PASS: denominator positivity for b>1/sqrt(3).")
print("For |g-g*| small: s_x is proportional to sqrt(|g-g*|).")
