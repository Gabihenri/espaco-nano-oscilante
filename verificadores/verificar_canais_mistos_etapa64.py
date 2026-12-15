raise SystemExit('INVALIDADO: TL/LT viola conservação de momento no CM. Ver modelo/correcao-cinematica-mistos-etapa66.md')

"""Etapa 64 — canais LT e conversão TL <-> LT.
Usa o gerador de vértices auditado da etapa 54.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

c=sp.symbols("c", real=True)
s=sp.sqrt(1-c**2)
subs={q:1,L4:100,c1:sp.Rational(1,2),c2:1,Z:sp.Rational(9,10)}
cL2,cT2=sp.Rational(13,15),sp.Rational(43,45)
k=sp.Integer(1)
p=sp.sqrt(cT2/cL2)
ET,EL=sp.sqrt(cT2),sp.sqrt(cL2)*p
x=sp.Matrix([1,0,0]); y=sp.Matrix([0,1,0]); z=sp.Matrix([0,0,1])
n=sp.Matrix([c,s,0]); t=sp.Matrix([-s,c,0])

def V3(L):
    return sp.simplify(vertex3([Wave(K,W,E) for K,W,E in L]).subs(subs))
def V4(L):
    return sp.simplify(vertex4([Wave(K,W,E) for K,W,E in L]).subs(subs))
def prop(Q,O,A,B):
    Q2=sp.simplify(Q.dot(Q))
    va=sp.Matrix([V3(A+[(Q,O,sp.eye(3)[:,i])]) for i in range(3)])
    vb=sp.Matrix([V3(B+[(-Q,-O,sp.eye(3)[:,i])]) for i in range(3)])
    if Q2==0:
        return sp.simplify(-va.dot(vb)/O**2)
    PL=Q*Q.T/Q2
    PT=sp.eye(3)-PL
    return sp.simplify(-(va.T*PL*vb)[0]/(O**2-cL2*Q2)
                       -(va.T*PT*vb)[0]/(O**2-cT2*Q2))
def amp(L):
    out=V4(L)
    for (a,b),(d,e) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        Q=-(L[a][0]+L[b][0])
        O=-(L[a][1]+L[b][1])
        out+=prop(Q,O,[L[a],L[b]],[L[d],L[e]])
    return sp.factor(sp.trigsimp(sp.simplify(out)))

# All four entries are all-incoming waves. Longitudinal polarization
# is parallel to its own physical momentum, including outgoing legs.
def TL_in(eT):
    return [(k*x,ET,eT),(-p*x,EL,-x)]
def TL_out(eT):
    return [(-k*n,-ET,eT),(p*n,-EL,-n)]
def LT_in(eT):
    return [(p*x,EL,x),(-k*x,ET,eT)]
def LT_out(eT):
    return [(-p*n,-EL,-n),(k*n,-ET,eT)]

M_TLz=sp.factor(amp(TL_in(z)+TL_out(z)))
M_TLt=sp.factor(amp(TL_in(y)+TL_out(t)))
M_TLz_to_t=sp.factor(amp(TL_in(z)+TL_out(t)))
M_LTz=sp.factor(amp(LT_in(z)+LT_out(z)))
M_LTt=sp.factor(amp(LT_in(y)+LT_out(t)))
M_LTz_to_t=sp.factor(amp(LT_in(z)+LT_out(t)))

# TL -> LT, followed by the physically reversed LT -> TL process.
M_TL_to_LT=sp.factor(amp(TL_in(z)+LT_out(z)))
M_LT_to_TL_reverse=sp.factor(amp([
    (-k*n,ET,z),(p*n,EL,n),
    (-k*x,-ET,z),(p*x,-EL,x)
]))

assert sp.simplify(M_LTz+M_TLz)==0
assert sp.simplify(M_LTt+M_TLt)==0
assert sp.simplify(M_TLz_to_t)==0
assert sp.simplify(M_LTz_to_t)==0
assert sp.simplify(M_TL_to_LT-M_LT_to_TL_reverse)==0

print("M_TL(z)->TL(z) =",M_TLz)
print("M_LT(z)->LT(z) =",M_LTz)
print("M_TL(y)->TL(t) =",M_TLt)
print("M_LT(y)->LT(t) =",M_LTt)
print("M_TL(z)->LT(z) =",M_TL_to_LT)
print("M_LT(z)->TL(z), physical reverse =",M_LT_to_TL_reverse)
print("PASS: LT/TL elastic sign relation in this polarization convention.")
print("PASS: mixed-polarization reflection selection rules.")
print("PASS: TL <-> LT physical reciprocity.")
print("Scope: selected mixed channels only; not a complete 9x9 matrix.")
