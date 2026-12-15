"""Etapa 68 — canal TT antissimétrico e simetrização de Bose."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave,vertex3,vertex4,q,L4,c1,c2,Z
c=sp.symbols("c",real=True); s=sp.sqrt(1-c**2)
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
def rev(L): return [neg(L[2]),neg(L[3]),neg(L[0]),neg(L[1])]
def pair(e1,e2): return [(x,cT,e1),(-x,cT,e2)]
def outpair(e1,e2): return [(-n,-cT,e1),(n,-cT,e2)]
Ain=pair(y,z); Bin=pair(z,y); Aout=outpair(t,z); Bout=outpair(z,t)
Laa=Ain+Aout; Lab=Ain+Bout; Lba=Bin+Aout; Lbb=Bin+Bout
for L in (Laa,Lab,Lba,Lbb): check(L)
Maa=sp.factor(amp(Laa)); Mab=sp.factor(amp(Lab))
Mba=sp.factor(amp(Lba)); Mbb=sp.factor(amp(Lbb))
M=sp.Matrix([[Maa,Mab],[Mba,Mbb]])
assert sp.simplify(M-M.T)==sp.zeros(2)
Mantis=sp.factor((Maa-Mab-Mba+Mbb)/2)
Msym=sp.factor((Maa+Mab+Mba+Mbb)/2)
mix=sp.factor((Maa-Mab+Mba-Mbb)/2)
assert mix==0
Mr=sp.Matrix([[amp(rev(Laa)),amp(rev(Lab))],
              [amp(rev(Lba)),amp(rev(Lbb))]])
Mantis_r=sp.factor((Mr[0,0]-Mr[0,1]-Mr[1,0]+Mr[1,1])/2)
assert sp.simplify(Mantis-Mantis_r)==0
assert sp.simplify(Mantis+Msym-(Maa+Mbb))==0
print("ordered TT matrix =",M)
print("antisymmetric eigenchannel =",Mantis)
print("symmetric eigenchannel =",Msym)
print("mixing =",mix)
print("reverse residual =",sp.factor(Mantis-Mantis_r))
print("PASS: CM conservation, Bose exchange matrix symmetry, eigenchannel decoupling, reverse reciprocity.")
