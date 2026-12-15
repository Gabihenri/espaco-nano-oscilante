"""Etapa 72 — entradas TT ordenadas para saídas TL; reproduz os seis elementos."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z
c=sp.symbols("c",real=True); s=sp.sqrt(1-c**2)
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
 return sp.simplify(-(va.T*PL*vb)[0]/(O**2-cL2*Q2)-(va.T*PT*vb)[0]/(O**2-cT2*Q2))
def amp(L):
 out=V4(L)
 for (a,b),(d,e) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
  Q=-(L[a][0]+L[b][0]); O=-(L[a][1]+L[b][1])
  out+=prop(Q,O,[L[a],L[b]],[L[d],L[e]])
 return sp.factor(sp.trigsimp(sp.simplify(out)))
def reverse(L):
 return [(-L[2][0],-L[2][1],L[2][2]),(-L[3][0],-L[3][1],L[3][2]),
         (-L[0][0],-L[0][1],L[0][2]),(-L[1][0],-L[1][1],L[1][2])]
r=2*cT/(cT+cL)
def calc(name,e1,e2,ef):
 L=[(x,cT,e1),(-x,cT,e2),(-r*n,-cT*r,ef),(r*n,-cL*r,-n)]
 assert sum((v[0] for v in L),sp.zeros(3,1))==sp.zeros(3,1)
 assert sp.simplify(sum(v[1] for v in L))==0
 direct=sp.factor(amp(L)); backward=sp.factor(amp(reverse(L)))
 assert sp.simplify(direct-backward)==0
 print(name,"=",direct)
for name,(e1,e2) in [("TT_yy",(y,y)),("TT_yz",(y,z)),("TT_zy",(z,y))]:
 for label,ef in [("TL_t",t),("TL_z",z)]:
  calc(name+"_to_"+label,e1,e2,ef)
print("PASS: six ordered amplitudes; energy, momentum and reverse-process reciprocity.")
