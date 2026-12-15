"""Etapa 89 — virtualidade longitudinal e lei de raiz no limite colinear.

Verifica a identidade exata D_L,t(c)=d(1-c), a relação com s=sqrt(1-c^2)
e a reconstrução assintótica da amplitude da etapa 88. SymPy necessário.
"""
import sympy as sp

c = sp.symbols("c", real=True)
R = sp.sqrt(1677)
cT = sp.sqrt(sp.Rational(43,45))
cL = sp.sqrt(sp.Rational(13,15))
r = sp.simplify(2*cL/(cT+cL))

# Momento interno Q=-(k_0+k_2), com k_0=(1,0,0), k_2=-r(c,s,0).
# A norma depende apenas de c; s^2=1-c^2.
Q2 = sp.expand(1+r**2-2*r*c)
Omega = sp.simplify(-cL+cT*r)
D = sp.factor(Omega**2-cL**2*Q2)
d = sp.Rational(169,5)-sp.Rational(13,15)*R
alpha = -d
Delta = sp.factor(-D)

assert sp.simplify(D-d*(1-c)) == 0
assert sp.simplify(Delta-alpha*(1-c)) == 0
assert sp.simplify(alpha-(sp.Rational(13,15)*R-sp.Rational(169,5))) == 0
assert sp.N(alpha) > 0

s2 = 1-c**2
# Exact identity: s^2 = (1+c) Delta/alpha.
assert sp.simplify(s2-(1+c)*Delta/alpha) == 0

# Stage 88 asymptotic data.
a_left = 4*sp.I*sp.sqrt(10)*(1677-41*R)/135
a_right = 4*sp.I*sp.sqrt(10)*(819-20*R)/225
C = sp.Rational(56416,135)-sp.Rational(53728,5265)*R
# M_t ~ C/s, hence sqrt(Delta)*M_t -> C*sqrt(alpha/2).
K = sp.simplify(C*sp.sqrt(alpha/2))
assert sp.simplify(
    -2*a_left*a_right/d - C
) == 0

print("D_L,t(c) =", sp.factor(D))
print("Delta_L(c) =", sp.factor(Delta))
print("alpha =", sp.simplify(alpha), "≈", sp.N(alpha, 14))
print("s^2 = (1+c)*Delta_L/alpha: PASS")
print("lim sqrt(Delta_L)*M_t =", K)
print("numeric coefficient ≈", sp.N(K, 14))
print("PASS: exact virtuality map and inverse-square-root asymptotics.")
print("Scope: tree-level benchmark and specified collinear channel only.")
