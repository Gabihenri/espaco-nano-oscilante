"""Etapa 66 — cinemática CM corrigida para canais mistos."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z
c=sp.symbols("c", real=True); s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cT2,cL2=sp.Rational(43,45),sp.Rational(13,15)
cT,cL=sp.sqrt(cT2),sp.sqrt(cL2)
x=sp.Matrix([1,0,0]); z=sp.Matrix([0,0,1])
n=sp.Matrix([c,s,0]); t=sp.Matrix([-s,c,0])
def V3(L): return sp.simplify(vertex3([Wave(K,W,E) for K,W,E in L]).subs(subs))
def V4(L): return sp.simplify(vertex4([Wave(K,W,E) for K,W,E in L]).subs(subs))
def prop(Q,O,A,B):
    Q2=sp.simplify(Q.dot(Q))
    va=sp.Matrix([V3(A+[(Q,O,sp.eye(3)[:,i])]) for i in range(3)])
    vb=sp.Matrix([V3(B+[(-Q,-O,sp.eye(3)[:,i])]) for i in range(3)])
    if Q2==0: return sp.simplify(-va.dot(vb)/O**2)
    PL=Q*Q.T/Q2; PT=sp.eye(3)-PL
    return sp.simplify(-(va.T*PL*vb)[0]/(O**2-cL2*Q2)-(va.T*PT*vb)[0]/(O**2-cT2*Q2))
def amp(L):
    out=V4(L)
    for (a,b),(d,e) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        Q=-(L[a][0]+L[b][0]); O=-(L[a][1]+L[b][1])
        out+=prop(Q,O,[L[a],L[b]],[L[d],L[e]])
    return sp.factor(sp.trigsimp(sp.simplify(out)))
def check(L):
    assert sum((v[0] for v in L),sp.zeros(3,1))==sp.zeros(3,1)
    assert sp.simplify(sum(v[1] for v in L))==0
def neg(v): return (-v[0],-v[1],v[2])
r=sp.simplify(2*cT/(cT+cL))
L=[(x,cT,z),(-x,cT,z),(-r*n,-cT*r,t),(r*n,-cL*r,-n)]
check(L); M=sp.factor(amp(L))
rev=[neg(L[2]),neg(L[3]),neg(L[0]),neg(L[1])]
Mr=sp.factor(amp(rev)); Mb=sp.factor(amp([L[1],L[0],L[2],L[3]]))
assert sp.simplify(M-Mr)==0 and sp.simplify(M-Mb)==0
Ltl=[(x,cT,z),(-x,cL,-x),(-n,-cT,z),(n,-cL,-n)]
check(Ltl); Mtl=sp.factor(amp(Ltl))
Lconv=[(x,cT,z),(-x,cL,-x),(-n,-cL,n),(n,-cT,t)]
check(Lconv); Mconv=sp.factor(amp(Lconv))
rll=sp.simplify(2*cL/(cT+cL))
Lll=[(x,cL,x),(-x,cL,-x),(-rll*n,-cT*rll,t),(rll*n,-cL*rll,-n)]
check(Lll); Mll=sp.factor(amp(Lll))
print("r_TT_to_TL =",r)
print("TT->TL =",M)
print("reverse residual =",sp.simplify(M-Mr))
print("initial TT Bose residual =",sp.simplify(M-Mb))
print("TL->TL =",Mtl)
print("TL->LT =",Mconv)
print("r_LL_to_TL =",rll)
print("LL->TL =",Mll)
print("PASS: energy and momentum conservation checked for every configuration.")
