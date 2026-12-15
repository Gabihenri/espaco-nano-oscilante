"""Etapa 91 — coeficiente generico da singularidade longitudinal.

Deriva os limites dos dois vertices com o gerador da etapa 54, fatoriza
C_gen e verifica que ele nao zera na janela local de aceleracao/sub-luminalidade
(x,y). A janela nao equivale a estabilidade gravitacional completa.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, q, L4, c1, c2, Z

c = sp.symbols("c", real=True)
s = sp.sqrt(1-c**2)
cT, cL = sp.symbols("cT cL", positive=True)
r = 2*cL/(cT+cL)
xhat = sp.Matrix([1,0,0])
n = sp.Matrix([c,s,0])
t = sp.Matrix([-s,c,0])

def V(data):
    return vertex3([Wave(k,w,e) for k,w,e in data])

left_legs = [
    (xhat,cL,xhat),
    (-r*n,-cT*r,t),
]
Q = sp.simplify(-(left_legs[0][0]+left_legs[1][0]))
Omega = sp.simplify(-(left_legs[0][1]+left_legs[1][1]))
Q2 = sp.factor(Q.dot(Q))
eQ = sp.simplify(Q/sp.sqrt(Q2))
Vleft = V(left_legs+[(Q,Omega,eQ)])

right_legs = [
    (-xhat,cL,-xhat),
    (r*n,-cL*r,-n),
    (-Q,-Omega,eQ),
]
Vright = V(right_legs)
Dlong = sp.factor(Omega**2-cL**2*Q2)

# In the physical branch cT>cL>0, the endpoint sqrt(Q^2) is cT-cL.
aL = sp.simplify(sp.limit(Vleft/s,c,1,dir="-").subs(
    sp.Abs(cL-cT),cT-cL))
aR = sp.simplify(sp.limit(Vright,c,1,dir="-").subs(
    sp.Abs(cL-cT),cT-cL))
d = sp.simplify(sp.limit(Dlong/(1-c),c,1,dir="-"))

aL_expected = -16*sp.I*cL*cT*q*(2*c1*cL**2+2*c1-c2*cL**2+3*c2)/(
    L4*Z**sp.Rational(3,2)*(cL+cT)**2)
aR_expected = -48*sp.I*cL*q*(c1+c2)*(cL-1)*(cL+1)*(cL-cT)/(
    L4*Z**sp.Rational(3,2)*(cL+cT)**2)
d_expected = -4*cL**3/(cL+cT)
assert sp.simplify(aL-aL_expected)==0
assert sp.simplify(aR-aR_expected)==0
assert sp.simplify(d-d_expected)==0

Cgen = sp.factor(-2*aL*aR/d)
Cexpected = -384*cT*q**2*(c1+c2)*(cL**2-1)*(cL-cT)*(
    2*c1*(cL**2+1)+c2*(3-cL**2)
)/(L4**2*Z**3*cL*(cL+cT)**3)
assert sp.simplify(Cgen-Cexpected)==0

# Reproduce the published benchmark coefficient exactly.
benchmark = {
    cT:sp.sqrt(sp.Rational(43,45)),
    cL:sp.sqrt(sp.Rational(13,15)),
    c1:sp.Rational(1,2), c2:1, q:1,
    L4:100, Z:sp.Rational(9,10)
}
Cbenchmark = sp.simplify(Cgen.subs(benchmark))
Cstage90 = sp.Rational(56416,135)-sp.Rational(53728,5265)*sp.sqrt(1677)
assert sp.simplify(Cbenchmark-Cstage90)==0

# Sign certificate in the previously derived local window:
# y>=0, -y/3 < x < 1/20-3y/5, 0<=y<3/16.
x,y = sp.symbols("x y", real=True)
den = 12*x+4*y-1
N = 32*x**2+(24*y-2)*x-y
N_lower = sp.factor(N.subs(x,-y/3))
N_upper = sp.factor(N.subs(x,sp.Rational(1,20)-sp.Rational(3,5)*y))
den_upper = sp.factor(den.subs(x,sp.Rational(1,20)-sp.Rational(3,5)*y))
assert N_lower == -y*(40*y+3)/9
assert N_upper == -(8*y+1)*(18*y+1)/50
assert den_upper == -sp.Rational(2,5)-sp.Rational(16,5)*y
# N is convex in x (N_xx=64), so its maximum on the interval
# is attained at an endpoint; both endpoint values are strictly negative.
assert sp.diff(N,x,2)==64
# cL^2 and cT^2 as functions of x,y, with x=c1*b/Lambda^4,
# y=c2*b/Lambda^4 and f=-1/2+6x+2y.
cL2 = sp.factor((20*x+12*y-1)/den)
cT2 = sp.factor((12*x+8*y-1)/den)
assert sp.factor(cT2-cL2) == -4*(2*x+y)/den
assert sp.factor(cL2-1) == 8*(x+y)/den
Bdim = sp.factor(2*x*(cL2+1)+y*(3-cL2))
assert sp.factor(Bdim-2*N/den)==0

print("aL =",aL_expected)
print("aR =",aR_expected)
print("d =",d_expected)
print("C_gen =",Cgen)
print("benchmark C =",Cbenchmark, "≈",sp.N(Cbenchmark,14))
print("Window certificate: cL^2>0, cT^2>0, cT>cL, cL<1,")
print("c1+c2>0 and 2*c1*(cL^2+1)+c2*(3-cL^2)>0.")
print("PASS: generic factorization, benchmark regression, and sign certificate.")
print("Caution: this window is not a proof of full gravitational stability.")
