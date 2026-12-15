"""Etapa 80 — acoplamentos do canal TT antissimétrico.

Calcula diretamente, a partir do gerador de vértices da etapa 54,
as transições A <-> TT_yy, TT_zz, TT_yz^(+) e LL, além do autocanal A->A.
Todos os estados são montados no centro de massa com pares de momentos
opostos e módulos iguais; a cinemática LL usa p/k=c_T/c_L.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave,vertex3,vertex4,q,L4,c1,c2,Z
c=sp.symbols("c",real=True); s=sp.sqrt(1-c**2); rt=sp.sqrt(2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cT2,cL2=sp.Rational(43,45),sp.Rational(13,15)
cT,cL=sp.sqrt(cT2),sp.sqrt(cL2)
k=sp.Integer(1); p=sp.sqrt(cT2/cL2)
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
def tt_in(name):
 if name=='A': return [(y,z,1/rt),(z,y,-1/rt)]
 if name=='yy': return [(y,y,1)]
 if name=='zz': return [(z,z,1)]
 if name=='+': return [(y,z,1/rt),(z,y,1/rt)]
def tt_out(name):
 if name=='A': return [(t,z,1/rt),(z,t,-1/rt)]
 if name=='yy': return [(t,t,1)]
 if name=='zz': return [(z,z,1)]
 if name=='+': return [(t,z,1/rt),(z,t,1/rt)]
def entry(initial,final):
 total=0
 ins=tt_in(initial) if initial!='LL' else [(x,-x,1)]
 outs=tt_out(final) if final!='LL' else [(n,-n,1)]
 mi=k if initial!='LL' else p; wi=cT*mi if initial!='LL' else cL*mi
 mo=k if final!='LL' else p; wo=cT*mo if final!='LL' else cL*mo
 for a,b,ca in ins:
  for d,e,cd in outs:
   legs=[(mi*x,wi,a),(-mi*x,wi,b),(-mo*n,-wo,d),(mo*n,-wo,e)]
   check(legs); total+=ca*cd*amp(legs)
 return sp.factor(sp.simplify(total))
def reverse_entry(initial,final):
 # Independent construction: final state is incoming along +/-x,
 # initial state is outgoing along +/-n.
 total=0
 ins=tt_in(final) if final!='LL' else [(x,-x,1)]
 outs=tt_out(initial) if initial!='LL' else [(n,-n,1)]
 mi=k if final!='LL' else p; wi=cT*mi if final!='LL' else cL*mi
 mo=k if initial!='LL' else p; wo=cT*mo if initial!='LL' else cL*mo
 for a,b,ca in ins:
  for d,e,cd in outs:
   legs=[(mi*x,wi,a),(-mi*x,wi,b),(-mo*n,-wo,d),(mo*n,-wo,e)]
   check(legs); total+=ca*cd*amp(legs)
 return sp.factor(sp.simplify(total))
for target in ['yy','zz','+','LL']:
 direct=entry('A',target); reverse=reverse_entry('A',target)
 print(f'M(A -> {target}) =',direct,flush=True)
 print(f'M({target} -> A) =',reverse,flush=True)
 assert sp.simplify(direct)==0 and sp.simplify(reverse)==0
 assert sp.simplify(direct-reverse)==0
expected_AA=-32*(431505*c**2-90992)/sp.Integer(275069925)
AA=entry('A','A')
assert sp.simplify(AA-expected_AA)==0
print('A -> A regression =',AA,flush=True)
print('PASS: four direct/reverse couplings, CM conservation, reciprocity, and etapa-68 regression.')
