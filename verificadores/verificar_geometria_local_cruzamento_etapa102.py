"""Etapa 102 — expansão local do coeficiente singular no cruzamento excepcional.

Usa a expressão geral do coeficiente C_gen da etapa 91 e prova que,
na interseção cL=1/sqrt(3), c2=-c1, sua primeira variação é quadrática
nas perturbações d=cL-1/sqrt(3) e p=c1+c2.
"""
import sympy as sp

a,b,h,p,q,ell,Z,d=sp.symbols("a b h p q ell Z d", real=True)
r3=sp.sqrt(3)
a0=1/r3
c1=h
c2=-h+p
B=sp.factor(2*c1*(a**2+1)+c2*(3-a**2))
Cgen=sp.factor(
    -384*b*q**2*(c1+c2)*(a**2-1)*(a-b)*B
    /(ell**2*Z**3*a*(a+b)**3)
)
assert sp.factor(B-(h*(3*a**2-1)+p*(3-a**2)))==0

K0=sp.factor(
    -384*b*q**2*(a0**2-1)*(a0-b)
    /(ell**2*Z**3*a0*(a0+b)**3)
)
local2=sp.factor(K0*p*(2*r3*h*d+sp.Rational(8,3)*p))
exact_shift=sp.factor(Cgen.subs(a,a0+d))
# The difference from the quadratic jet has total degree >= 3;
# verify by expanding numerator after common denominator.
num=sp.together(exact_shift-local2).as_numer_denom()[0]
assert sp.simplify(num.subs(p,0))==0
assert sp.simplify(num.subs(d,0)).subs(p,sp.Symbol("z"))==0
# Check the degree-two Taylor coefficients by derivatives at (d,p)=(0,0).
for (i,j) in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
    deriv=sp.diff(exact_shift,d,i,p,j).subs({d:0,p:0})
    target=sp.diff(local2,d,i,p,j).subs({d:0,p:0})
    assert sp.simplify(deriv-target)==0

assert sp.simplify(Cgen.subs(c2,-c1))==0
# On B=0 the same coefficient vanishes identically.
assert sp.simplify(Cgen.subs(c2,-2*c1*(a**2+1)/(3-a**2)))==0

print("PASS: C_gen vanishes identically on either exceptional surface.")
print("PASS: all Taylor coefficients through total degree 2 match.")
print("C_gen = K0*p*(2*sqrt(3)*h*d + 8*p/3) + O(total degree 3).")
print("K0 =",K0)
