raise SystemExit('INVALIDADO: TL/LT viola conservação de momento no CM. Ver modelo/correcao-cinematica-mistos-etapa66.md')

"""Etapa 65 — transições entre TT/LL e canais mistos TL/LT.
Benchmark e convenções conforme etapas 59–64. Requer o gerador da etapa 54
(gerador_vertices_eft_etapa54.py) no mesmo diretório.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z
c=sp.symbols("c",real=True); s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
k=sp.Integer(1); p=sp.sqrt(cT2/cL2); ET=sp.sqrt(cT2); EL=sp.sqrt(cL2)*p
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
def TTin(e1,e2): return [(k*x,ET,e1),(-k*x,ET,e2)]
def TTout(e1,e2): return [(-k*n,-ET,e1),(k*n,-ET,e2)]
def TLin(eT): return [(k*x,ET,eT),(-p*x,EL,-x)]
def TLout(eT): return [(-k*n,-ET,eT),(p*n,-EL,-n)]
def LTin(eT): return [(p*x,EL,x),(-k*x,ET,eT)]
def LTout(eT): return [(-p*n,-EL,-n),(k*n,-ET,eT)]
def LLin(): return [(p*x,EL,x),(-p*x,EL,-x)]
def LLout(): return [(-p*n,-EL,-n),(p*n,-EL,n)]
pairs=[
 ("TTzz","TLz",TTin(z,z),TLout(z)),("TTzz","TLt",TTin(z,z),TLout(t)),
 ("TTyy","TLz",TTin(y,y),TLout(z)),("TTyy","TLt",TTin(y,y),TLout(t)),
 ("TTzz","LTz",TTin(z,z),LTout(z)),("TTzz","LTt",TTin(z,z),LTout(t)),
 ("TTyy","LTz",TTin(y,y),LTout(z)),("TTyy","LTt",TTin(y,y),LTout(t)),
 ("LL","TLz",LLin(),TLout(z)),("LL","TLt",LLin(),TLout(t)),
 ("LL","LTz",LLin(),LTout(z)),("LL","LTt",LLin(),LTout(t))]
for a,b,ini,out in pairs:
 print(f"{a}->{b} =",sp.factor(amp(ini+out)),flush=True)
print("PASS: 12 cross-sector entries computed from contact and s,t,u exchange diagrams.")
print("Scope: selected entries only; reverse amplitudes and full 9x9 Bose matrix remain to be audited.")
