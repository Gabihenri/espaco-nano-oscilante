"""Etapa 87 — limite colinear LL -> TL_t a partir dos vertices cartesianos."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

c=sp.symbols("c", real=True)
s=sp.sqrt(1-c**2)
R=sp.sqrt(1677)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cT=sp.sqrt(sp.Rational(43,45))
cL=sp.sqrt(sp.Rational(13,15))
x=sp.Matrix([1,0,0])
z=sp.Matrix([0,0,1])
n=sp.Matrix([c,s,0])
t=sp.Matrix([-s,c,0])
r=sp.simplify(2*cL/(cT+cL))

def V3(L):
    return sp.simplify(vertex3([Wave(K,W,E) for K,W,E in L]).subs(subs))
def V4(L):
    return sp.simplify(vertex4([Wave(K,W,E) for K,W,E in L]).subs(subs))
def prop_parts(Q,O,A,B):
    Q2=sp.simplify(Q.dot(Q))
    va=sp.Matrix([V3(A+[(Q,O,sp.eye(3)[:,i])]) for i in range(3)])
    vb=sp.Matrix([V3(B+[(-Q,-O,sp.eye(3)[:,i])]) for i in range(3)])
    if Q2==0:
        return sp.simplify(-va.dot(vb)/O**2), sp.Integer(0), sp.Integer(0), sp.Integer(0)
    PL=Q*Q.T/Q2
    PT=sp.eye(3)-PL
    DL=sp.factor(O**2-cL**2*Q2)
    DT=sp.factor(O**2-cT**2*Q2)
    ML=sp.simplify(-(va.T*PL*vb)[0]/DL)
    MT=sp.simplify(-(va.T*PT*vb)[0]/DT)
    return sp.factor(ML+MT),ML,MT, (DL,DT)

LL=[(x,cL,x),(-x,cL,-x)]
outTL=[(-r*n,-cT*r,t),(r*n,-cL*r,-n)]
L=LL+outTL
contact=V4(L)
channels=[]
for (a,b),(d,e) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
    Q=sp.simplify(-(L[a][0]+L[b][0]))
    O=sp.simplify(-(L[a][1]+L[b][1]))
    channels.append(prop_parts(Q,O,[L[a],L[b]],[L[d],L[e]]))
M=sp.factor(sp.simplify(contact+sum(v[0] for v in channels)))
Cplus=sp.simplify(sp.limit(s*M,c,1,dir="-"))
Cminus=sp.simplify(sp.limit(s*M,c,-1,dir="+"))
assert Cplus == sp.Rational(56416,135)-sp.Rational(53728,5265)*R
assert Cminus == -Cplus

# The collinear singularity is an internal longitudinal exchange pole:
# t-channel at c=+1 and u-channel at c=-1.
DLt=channels[1][3][0]
DTt=channels[1][3][1]
DLu=channels[2][3][0]
DTu=channels[2][3][1]
assert sp.simplify(DLt/(c-1) - (13*R-507)/15)==0
assert sp.simplify(DLu/(c+1) + (13*R-507)/15)==0
DTendpoint=sp.simplify(DTt.subs(c,1))
assert DTendpoint == -sp.Rational(3358,45)+sp.Rational(82,45)*R
assert sp.simplify(DTendpoint)!=0

# Contact and s-channel are regular after multiplication by s.
assert sp.limit(s*contact,c,1,dir="-")==0
assert sp.limit(s*channels[0][0],c,1,dir="-")==0
# At c=+1 only t-channel carries the leading coefficient.
assert sp.simplify(sp.limit(s*channels[1][0],c,1,dir="-")-Cplus)==0
assert sp.limit(s*channels[2][0],c,1,dir="-")==0
# At c=-1 only u-channel carries the opposite coefficient.
assert sp.limit(s*channels[2][0],c,-1,dir="+")==Cminus
assert sp.limit(s*channels[1][0],c,-1,dir="+")==0

print("M_LL->TLt =",M)
print("sqrt(1-c^2) M at c->+1 =",Cplus, "=",sp.N(Cplus,16))
print("sqrt(1-c^2) M at c->-1 =",Cminus, "=",sp.N(Cminus,16))
print("D_L,t =",DLt)
print("D_L,u =",DLu)
print("D_T at collinear endpoints =",DTendpoint, "=",sp.N(DTendpoint,16))
print("PASS: Cartesian vertices, channel decomposition, and exact endpoint limits.")
