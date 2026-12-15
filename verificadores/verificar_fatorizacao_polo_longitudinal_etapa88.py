"""Etapa 88 — fatorizacao do canal longitudinal t em LL -> TL_t."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, q, L4, c1, c2, Z

c=sp.symbols("c", real=True)
s=sp.sqrt(1-c**2)
R=sp.sqrt(1677)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cT=sp.sqrt(sp.Rational(43,45))
cL=sp.sqrt(sp.Rational(13,15))
r=sp.simplify(2*cL/(cT+cL))
x=sp.Matrix([1,0,0])
n=sp.Matrix([c,s,0])
t=sp.Matrix([-s,c,0])

def V3(L):
    waves=[Wave(K,W,E) for K,W,E in L]
    return sp.factor(vertex3(waves).subs(subs))

legs=[
 (x,cL,x),
 (-x,cL,-x),
 (-r*n,-cT*r,t),
 (r*n,-cL*r,-n)
]
Q=sp.simplify(-(legs[0][0]+legs[2][0]))
Omega=sp.simplify(-(legs[0][1]+legs[2][1]))
Q2=sp.factor(Q.dot(Q))
eQ=sp.simplify(Q/sp.sqrt(Q2))

# The two cubic vertices adjacent to the exchanged longitudinal mode.
Vleft=V3([legs[0],legs[2],(Q,Omega,eQ)])
Vright=V3([legs[1],legs[3],(-Q,-Omega,eQ)])
DL=sp.factor(Omega**2-cL**2*Q2)

a_left=sp.radsimp(sp.simplify(sp.limit(Vleft/s,c,1,dir="-")))
a_right=sp.radsimp(sp.simplify(sp.limit(Vright,c,1,dir="-")))
d=sp.simplify(sp.limit(DL/(1-c),c,1,dir="-"))
C=sp.simplify(-2*a_left*a_right/d)
C_expected=sp.Rational(56416,135)-sp.Rational(53728,5265)*R

assert sp.simplify(sp.limit(Vleft,c,1,dir="-"))==0
assert sp.simplify(a_left-4*sp.I*(-41*sp.sqrt(16770)+1677*sp.sqrt(10))/135)==0
assert sp.simplify(a_right-4*sp.I*(-20*sp.sqrt(16770)+819*sp.sqrt(10))/225)==0
assert sp.simplify(d-(sp.Rational(169,5)-13*R/15))==0
assert sp.simplify(C-C_expected)==0

# The exchanged longitudinal contribution is -Vleft*Vright/DL.
# Since s^2=(1-c)(1+c), the factor 2 appears in the endpoint coefficient.
assert sp.simplify(sp.limit(s*(-Vleft*Vright)/DL,c,1,dir="-")-C_expected)==0

print("Vleft/s ->",a_left)
print("Vright ->",a_right)
print("DL/(1-c) ->",d)
print("lim s*M_t ->",C)
print("PASS: exact cubic-vertex factorization of the collinear coefficient.")
