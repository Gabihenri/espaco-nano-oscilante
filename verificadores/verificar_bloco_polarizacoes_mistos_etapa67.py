"""Etapa 67 — bloco misto com cinemática CM e reciprocidade."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z
c=sp.symbols("c", real=True); s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cT2,cL2=sp.Rational(43,45),sp.Rational(13,15)
cT,cL=sp.sqrt(cT2),sp.sqrt(cL2)
x=sp.Matrix([1,0,0]); y=sp.Matrix([0,1,0]); z=sp.Matrix([0,0,1])
n=sp.Matrix([c,s,0]); t=sp.Matrix([-s,c,0])
def V3(L): return sp.simplify(vertex3([Wave(K,W,E) for K,W,E in L]).subs(subs))
def V4(L): return sp.simplify(vertex4([Wave(K,W,E) for K,W,E in L]).subs(subs))
def prop(Q,O,A,B):
    Q2=sp.simplify(Q.dot(Q))
    va=sp.Matrix([V3(A+[(Q,O,sp.eye(3)[:,i])]) for i in range(3)])
    vb=sp.Matrix([V3(B+[(-Q,-O,sp.eye(3)[:,i])]) for i in range(3)])
    if Q2==0: return sp.simplify(-va.dot(vb)/O**2)
    PL=Q*Q.T/Q2; PT=sp.eye(3)-PL
    return sp.simplify(-(va.T*PL*vb)[0]/(O**2-cL2*Q2)
                       -(va.T*PT*vb)[0]/(O**2-cT2*Q2))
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
def state_TL(eT): return [(x,cT,eT),(-x,cL,-x)]
def out_TL(eT): return [(-n,-cT,eT),(n,-cL,-n)]
def state_TT(e1,e2): return [(x,cT,e1),(-x,cT,e2)]
def state_LL(): return [(x,cL,x),(-x,cL,-x)]
def out_TL_r(eT,r): return [(-r*n,-cT*r,eT),(r*n,-cL*r,-n)]
Lzz=state_TL(z)+out_TL(z); Ltt=state_TL(y)+out_TL(t); Lzt=state_TL(z)+out_TL(t)
for L in (Lzz,Ltt,Lzt): check(L)
Mzz=sp.factor(amp(Lzz)); Mtt=sp.factor(amp(Ltt)); Mzt=sp.factor(amp(Lzt))
Rzz=amp([neg(Lzz[2]),neg(Lzz[3]),neg(Lzz[0]),neg(Lzz[1])])
Rtt=amp([neg(Ltt[2]),neg(Ltt[3]),neg(Ltt[0]),neg(Ltt[1])])
assert sp.simplify(Mzz-Rzz)==0 and sp.simplify(Mtt-Rtt)==0 and Mzt==0
rTT=sp.simplify(2*cT/(cT+cL)); rLL=sp.simplify(2*cL/(cT+cL))
L_TTzz=state_TT(z,z)+out_TL_r(t,rTT)
L_TTyy=state_TT(y,y)+out_TL_r(t,rTT)
L_LL=state_LL()+out_TL_r(t,rLL)
for L in (L_TTzz,L_TTyy,L_LL): check(L)
MTTzz=sp.factor(amp(L_TTzz)); MTTyy=sp.factor(amp(L_TTyy)); MLL=sp.factor(amp(L_LL))
for L,M in ((L_TTzz,MTTzz),(L_TTyy,MTTyy),(L_LL,MLL)):
    rev=amp([neg(L[2]),neg(L[3]),neg(L[0]),neg(L[1])])
    assert sp.simplify(M-rev)==0
L_TL_LT=[(x,cT,z),(-x,cL,-x),(-n,-cL,n),(n,-cT,t)]
check(L_TL_LT); MTL_LT=sp.factor(amp(L_TL_LT))
assert MTL_LT==0
print("r_TT_to_TL =",rTT); print("r_LL_to_TL =",rLL)
print("TL_z -> TL_z =",Mzz); print("TL_t -> TL_t =",Mtt)
print("TL_z -> TL_t =",Mzt)
print("TT_zz -> TL_t =",MTTzz); print("TT_yy -> TL_t =",MTTyy)
print("LL -> TL_t =",MLL); print("TL -> LT =",MTL_LT)
print("PASS: CM energy/momentum, reverse-process reciprocity, and listed zero channels.")
