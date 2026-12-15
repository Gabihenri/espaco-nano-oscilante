"""Etapa 61: matriz angular multicanal e reciprocidade direta/reversa.
Requer gerador_vertices_eft_etapa54.py já versionado em verificadores/.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z
c=sp.symbols("c", real=True); s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
k=sp.Integer(1); p=sp.sqrt(cT2/cL2); ET=sp.sqrt(cT2); EL=sp.sqrt(cL2)*p
x=sp.Matrix([1,0,0]); y=sp.Matrix([0,1,0]); z=sp.Matrix([0,0,1])
n=sp.Matrix([c,s,0]); t=sp.Matrix([-s,c,0]); rt=sp.sqrt(2)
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
def entry(ki,ko,pi,po):
 mi=k if ki=="T" else p; mo=k if ko=="T" else p
 wi=ET if ki=="T" else EL; wo=ET if ko=="T" else EL
 return amp([(mi*x,wi,pi[0]),(-mi*x,wi,pi[1]),(-mo*n,-wo,po[0]),(mo*n,-wo,po[1])])
# Independent direct and reverse TT <-> LL channels.
C=sp.factor(entry("T","L",[z,z],[n,-n]))
Cr=sp.factor(entry("L","T",[x,-x],[z,z]))
E=sp.factor(entry("T","L",[y,y],[n,-n]))
Er=sp.factor(entry("L","T",[x,-x],[t,t]))
Mmix=(entry("T","L",[y,z],[n,-n])+entry("T","L",[z,y],[n,-n]))/rt
Mmixr=(entry("L","T",[x,-x],[t,z])+entry("L","T",[x,-x],[z,t]))/rt
A=8*(50625*c**2+136969)/sp.Integer(1279395)
B=8*(79335*c**2+253747)/sp.Integer(7053075)
D=8*(222750*c**4+476645*c**2+238607)/sp.Integer(6396975)
F=16*c*(4250475*c**2+9421109)/sp.Integer(275069925)
G=14792*(24750*c**4+74045*c**2+23447)/sp.Integer(1081088775)
M=sp.Matrix([[A,B,0,C],[B,D,0,E],[0,0,F,0],[Cr,Er,Mmixr,G]])
assert sp.simplify(C-Cr)==0 and sp.simplify(E-Er)==0
assert sp.simplify(Mmix)==0 and sp.simplify(Mmixr)==0
assert all(sp.simplify(M[i,j]-M[j,i])==0 for i in range(4) for j in range(4))
assert sp.simplify(C+8*(61865505*c**4+71243676*c**2-133586405)/(2132325*(1677*c**2-1681)))==0
assert sp.simplify(E-8*(2993021138250*c**8-3829980704745*c**6-10763907640543*c**4+21066310928993*c**2-9465468537603)/(27720225*(1677*c**2-1681)**2))==0
assert sp.simplify(M.det().subs(c,0))==0
print("TTzz -> LL =",C); print("LL -> TTzz =",Cr)
print("TTtt -> LL =",E); print("LL -> TTtt =",Er)
print("mixed -> LL =",sp.factor(Mmix)); print("LL -> mixed =",sp.factor(Mmixr))
print("PASS: all 16 matrix entries are reciprocal; direct/reverse amplitudes agree.")
print("determinant factorization =",sp.factor(M.det()))
