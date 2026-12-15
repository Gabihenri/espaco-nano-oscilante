"""Etapa 84 — transições LL para TL/LT, expressão angular exata."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave,vertex3,vertex4,q,L4,c1,c2,Z
c=sp.symbols("c",real=True); s=sp.sqrt(1-c**2)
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
 return sp.simplify(-(va.T*PL*vb)[0]/(O**2-cL2*Q2)
                    -(va.T*PT*vb)[0]/(O**2-cT2*Q2))
def amp(L):
 out=V4(L)
 for (a,b),(d,e) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
  Q=-(L[a][0]+L[b][0]); O=-(L[a][1]+L[b][1])
  out+=prop(Q,O,[L[a],L[b]],[L[d],L[e]])
 return sp.factor(sp.trigsimp(sp.simplify(out)))
def neg(v): return (-v[0],-v[1],v[2])
def reverse(L): return [neg(L[2]),neg(L[3]),neg(L[0]),neg(L[1])]
r=sp.simplify(2*cL/(cT+cL))
LL=[(x,cL,x),(-x,cL,-x)]
def out_TL(e): return [(-r*n,-cT*r,e),(r*n,-cL*r,-n)]
def out_LT(e): return [(-r*n,-cL*r,-n),(r*n,-cT*r,e)]
def check(L):
 assert sum((v[0] for v in L),sp.zeros(3,1))==sp.zeros(3,1)
 assert sp.simplify(sum(v[1] for v in L))==0
results={}
for label,L in [
 ("LL_to_TL_t",LL+out_TL(t)),("LL_to_LT_t",LL+out_LT(t)),
 ("LL_to_TL_z",LL+out_TL(z)),("LL_to_LT_z",LL+out_LT(z))]:
 check(L)
 val=sp.factor(amp(L)); rev=sp.factor(amp(reverse(L)))
 assert sp.simplify(val-rev)==0
 results[label]=val
assert sp.simplify(results["LL_to_TL_t"]-results["LL_to_LT_t"])==0
assert results["LL_to_TL_z"]==0 and results["LL_to_LT_z"]==0
print("LL -> TL_t =",results["LL_to_TL_t"])
print("LL -> LT_t =",results["LL_to_LT_t"])
print("LL -> TL_z =",results["LL_to_TL_z"])
print("LL -> LT_z =",results["LL_to_LT_z"])
print("r/k =",r)
print("PASS: CM energy/momentum, reverse reciprocity, equality of in-plane TL/LT, and out-of-plane zeros.")
