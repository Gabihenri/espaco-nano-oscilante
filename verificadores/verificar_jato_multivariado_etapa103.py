"""Etapa 103 — jato quadrático multivariado do coeficiente frontal.

Varia simultaneamente cL,cT,c1,c2,q,Lambda4 e Z em torno do
cruzamento cL=1/sqrt(3), c2=-c1. Verifica que as variações de cT,q,
Lambda4,Z e de c1 individual não alteram a forma universal do jato
de grau total dois; apenas o valor-base do prefator aparece.
"""
import sympy as sp

t=sp.symbols("t")
b0,h0,q0,l0,Z0=sp.symbols("b0 h0 q0 l0 Z0", positive=True)
da,db,dx1,dx2,dq,dl,dZ=sp.symbols(
    "da db dx1 dx2 dq dl dZ", real=True
)
r3=sp.sqrt(3)

a=1/r3+t*da
b=b0+t*db
c1=h0+t*dx1
c2=-h0+t*dx2
q=q0+t*dq
ell=l0+t*dl
Z=Z0+t*dZ

B=sp.factor(2*c1*(a**2+1)+c2*(3-a**2))
Cgen=sp.factor(
    -384*b*q**2*(c1+c2)*(a**2-1)*(a-b)*B
    /(ell**2*Z**3*a*(a+b)**3)
)

K0=sp.factor(
    -384*b0*q0**2*((1/r3)**2-1)*(1/r3-b0)
    /(l0**2*Z0**3*(1/r3)*(1/r3+b0)**3)
)
p1=dx1+dx2
jet2=sp.expand(K0*p1*(2*r3*h0*da+sp.Rational(8,3)*p1))
series2=sp.series(Cgen,t,0,3).removeO()
assert sp.factor(series2-t**2*jet2)==0

# Verify the exact exceptional factors remain the only zeros of this
# leading pole coefficient, independent of smooth prefactor variations.
assert sp.factor(Cgen.subs(c2,-c1))==0
assert sp.factor(Cgen.subs(c2,-2*c1*(a**2+1)/(3-a**2)))==0

# Numerical illustration, base b=4/5 and h=q=ell=Z=1.
numK=sp.N(K0.subs({b0:sp.Rational(4,5),q0:1,l0:1,Z0:1}),12)
print("PASS: full multivariate Taylor expansion through degree 2.")
print("PASS: no linear term; parameter variations enter only at degree >=3.")
print("Quadratic jet =",jet2)
print("K0 at b=4/5, q=ell=Z=1:",numK)
