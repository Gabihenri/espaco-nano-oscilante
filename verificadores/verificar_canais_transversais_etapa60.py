"""Etapa 60: bloco angular completo das polarizações TT e canais mistos."""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave,vertex3,vertex4,q,L4,c1,c2,Z
c=sp.symbols("c", real=True); s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
k=sp.Integer(1); p=sp.sqrt(cT2/cL2)
ET=sp.sqrt(cT2); EL=sp.sqrt(cL2)*p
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
    return sp.simplify(-(va.T*PL*vb)[0]/(O**2-cL2*Q2)
                       -(va.T*PT*vb)[0]/(O**2-cT2*Q2))
def amp(L):
    out=V4(L)
    for (a,b),(d,e) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        Q=-(L[a][0]+L[b][0]); O=-(L[a][1]+L[b][1])
        out+=prop(Q,O,[L[a],L[b]],[L[d],L[e]])
    return sp.factor(sp.trigsimp(sp.simplify(out)))
Tin={"zz":[(z,z,1)],"tt":[(y,y,1)],"tz":[(y,z,1/rt),(z,y,1/rt)]}
Tout={"zz":[(z,z,1)],"tt":[(t,t,1)],"tz":[(t,z,1/rt),(z,t,1/rt)]}
def state_entry(si,so):
    value=0
    for a,b,ca in Tin[si]:
      for d,e,cd in Tout[so]:
        legs=[(k*x,ET,a),(-k*x,ET,b),(-k*n,-ET,d),(k*n,-ET,e)]
        value+=ca*cd*amp(legs)
    return sp.factor(sp.cancel(value))
names=["zz","tt","tz"]
M={(a,b):state_entry(a,b) for a in names for b in names}
expected={
 ("zz","zz"):8*(50625*c**2+136969)/sp.Integer(1279395),
 ("zz","tt"):8*(79335*c**2+253747)/sp.Integer(7053075),
 ("tt","tt"):8*(222750*c**4+476645*c**2+238607)/sp.Integer(6396975),
 ("tz","tz"):16*c*(4250475*c**2+9421109)/sp.Integer(275069925)}
for key,val in expected.items(): assert sp.simplify(M[key]-val)==0
for a in names:
 for b in names: assert sp.simplify(M[a,b]-M[b,a])==0
def mixed_to_LL(reverse=False):
    value=0
    if not reverse:
      for a,b,ca in Tin["tz"]:
        legs=[(k*x,ET,a),(-k*x,ET,b),(-p*n,-EL,n),(p*n,-EL,-n)]
        value+=ca*amp(legs)
    else:
      for d,e,cd in Tout["tz"]:
        legs=[(p*x,EL,x),(-p*x,EL,-x),(-k*n,-ET,d),(k*n,-ET,e)]
        value+=cd*amp(legs)
    return sp.factor(sp.cancel(value))
assert sp.simplify(mixed_to_LL())==0
assert sp.simplify(mixed_to_LL(True))==0
assert sp.simplify(M["zz","zz"].subs(c,0)-sp.Rational(1095752,1279395))==0
assert sp.simplify(M["zz","tt"].subs(c,0)-sp.Rational(2029976,7053075))==0
assert sp.simplify(M["tt","tt"].subs(c,0)-sp.Rational(1908856,6396975))==0
assert sp.simplify(M["tz","tz"].subs(c,0))==0
print("Complete TT block:")
for a in names:
 print(a,[sp.factor(M[a,b]) for b in names])
print("Mixed TT -> LL =",mixed_to_LL())
print("LL -> mixed TT =",mixed_to_LL(True))
print("PASS: 3x3 transverse block, reciprocity, and 90-degree regressions.")
print("Scope: tree amplitudes in the specified coplanar polarization basis.")
