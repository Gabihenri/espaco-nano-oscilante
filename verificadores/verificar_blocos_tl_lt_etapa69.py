"""Etapa 69 — blocos TL/LT com cinemática CM consistente."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z
c=sp.symbols("c", real=True); s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cT2,cL2=sp.Rational(43,45),sp.Rational(13,15); cT,cL=sp.sqrt(cT2),sp.sqrt(cL2)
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
def reverse(L): return [neg(L[2]),neg(L[3]),neg(L[0]),neg(L[1])]
# Elastic TL/LT scattering: (cT+cL)k=(cT+cL)r, hence r=k.
def in_TL(e): return [(x,cT,e),(-x,cL,-x)]
def in_LT(e): return [(x,cL,x),(-x,cT,e)]
def out_TL(e): return [(-n,-cT,e),(n,-cL,-n)]
def out_LT(e): return [(-n,-cL,-n),(n,-cT,e)]
Tin=[y,z]; Tout=[t,z]
def block(infun,outfun):
 M=sp.Matrix([[sp.factor(amp(infun(ei)+outfun(ef))) for ei in Tin] for ef in Tout])
 for ei in Tin:
  for ef in Tout: check(infun(ei)+outfun(ef))
 return M
blocks={"TL_to_TL":block(in_TL,out_TL),"LT_to_LT":block(in_LT,out_LT),
        "TL_to_LT":block(in_TL,out_LT),"LT_to_TL":block(in_LT,out_TL)}
for name,(inf,outf) in {"TL_to_TL":(in_TL,out_TL),"LT_to_LT":(in_LT,out_LT),
 "TL_to_LT":(in_TL,out_LT),"LT_to_TL":(in_LT,out_TL)}.items():
 revM=sp.Matrix([[sp.factor(amp(reverse(inf(ei)+outf(ef)))) for ei in Tin] for ef in Tout])
 assert sp.simplify(blocks[name]-revM.T)==sp.zeros(2)
for M in blocks.values(): assert M[0,1]==0 and M[1,0]==0
assert sp.simplify(blocks["LT_to_LT"]+blocks["TL_to_TL"])==sp.zeros(2)
assert sp.simplify(blocks["LT_to_TL"]+blocks["TL_to_LT"])==sp.zeros(2)
print("TL -> TL =",blocks["TL_to_TL"]); print("LT -> LT =",blocks["LT_to_LT"])
print("TL -> LT =",blocks["TL_to_LT"]); print("LT -> TL =",blocks["LT_to_TL"])
print("PASS: CM conservation, four reverse checks, diagonal structure, phase sign relations.")
