"""Etapa 82 — matriz dinâmica numérica 9x9 num ângulo fixo.
Importa o gerador independente da etapa 54; não usa amplitudes hardcoded.
Convenção: módulo do momento inicial p_in=1 em cada coluna.
"""
import sympy as sp
from functools import lru_cache
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

cT2, cL2 = sp.Rational(43,45), sp.Rational(13,15)
cT, cL = sp.sqrt(cT2), sp.sqrt(cL2)
subs = {q:1, L4:100, c1:sp.Rational(1,2), c2:1, Z:sp.Rational(9,10)}
c, s = sp.Rational(3,5), sp.Rational(4,5)
x=sp.Matrix([1,0,0]); y=sp.Matrix([0,1,0]); z=sp.Matrix([0,0,1])
n=sp.Matrix([c,s,0]); t=sp.Matrix([-s,c,0]); eye=sp.eye(3)

def pack(w):
    return (tuple(w[0]), sp.sympify(w[1]), tuple(w[2]))

@lru_cache(None)
def V3_cached(legs):
    return sp.N(vertex3([Wave(sp.Matrix(K),W,sp.Matrix(E)) for K,W,E in legs]).subs(subs),30)

@lru_cache(None)
def V4_cached(legs):
    return sp.N(vertex4([Wave(sp.Matrix(K),W,sp.Matrix(E)) for K,W,E in legs]).subs(subs),30)

def V3(L): return V3_cached(tuple(pack(w) for w in L))
def V4(L): return V4_cached(tuple(pack(w) for w in L))

def prop(Q,O,A,B):
    Q2=sp.N(Q.dot(Q),30)
    va=sp.Matrix([V3(A+[(tuple(Q),O,tuple(eye[:,i]))]) for i in range(3)])
    minusQ=tuple(-Q[j] for j in range(3))
    vb=sp.Matrix([V3(B+[(minusQ,-O,tuple(eye[:,i]))]) for i in range(3)])
    if abs(complex(Q2)) < 1e-25:
        return -va.dot(vb)/O**2
    PL=Q*Q.T/Q2; PT=eye-PL
    return -(va.T*PL*vb)[0]/(O**2-cL2*Q2) -(va.T*PT*vb)[0]/(O**2-cT2*Q2)

def amplitude(legs):
    out=V4(legs)
    for (a,b),(d,e) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        Q=-(sp.Matrix(legs[a][0])+sp.Matrix(legs[b][0]))
        O=-(legs[a][1]+legs[b][1])
        out += prop(Q,O,[legs[a],legs[b]],[legs[d],legs[e]])
    return complex(sp.N(out,18))

basis=[
 ("T",y,"T",y),("T",y,"T",z),("T",z,"T",y),("T",z,"T",z),
 ("T",y,"L",None),("T",z,"L",None),
 ("L",None,"T",y),("L",None,"T",z),("L",None,"L",None)
]
labels=["TT_yy","TT_yz","TT_zy","TT_zz","TL_t","TL_z","LT_t","LT_z","LL"]

def speed(species): return cT if species=="T" else cL

def incoming(state):
    a,ea,b,eb=state
    ea=x if a=="L" else ea
    eb=-x if b=="L" else eb
    return [(x,speed(a),ea),(-x,speed(b),eb)]

def outgoing(state,r):
    a,ea,b,eb=state
    # The longitudinal polarization phases follow the ordered-leg convention
    # used in the previous TT/TL/LT/LL verifiers.
    ea=(n if b=="L" else -n) if a=="L" else (t if ea==y else z)
    eb=-n if b=="L" else (t if eb==y else z)
    return [(-r*n,-r*speed(a),ea),(r*n,-r*speed(b),eb)]

M=[]
for out_state in basis:
    row=[]
    for in_state in basis:
        r=sp.simplify((speed(in_state[0])+speed(in_state[2]))/
                      (speed(out_state[0])+speed(out_state[2])))
        legs=incoming(in_state)+outgoing(out_state,r)
        assert sp.simplify(sum((sp.Matrix(w[0]) for w in legs),sp.zeros(3,1)))==sp.zeros(3,1)
        assert sp.simplify(sum(w[1] for w in legs))==0
        row.append(amplitude(legs))
    M.append(row)

# Regressions against the published TT block (stages 60, 68) and TT<->LL
# block (stage 61). All are evaluated at cos(theta)=3/5.
def close(a,b,tol=2e-11): return abs(complex(a)-complex(b))<tol
A=8*(50625*c**2+136969)/sp.Integer(1279395)
B=8*(79335*c**2+253747)/sp.Integer(7053075)
D=8*(222750*c**4+476645*c**2+238607)/sp.Integer(6396975)
F=16*c*(4250475*c**2+9421109)/sp.Integer(275069925)
anti=-32*(431505*c**2-90992)/sp.Integer(275069925)
assert close(M[0][0],D) and close(M[0][3],B)
assert close(M[3][0],B) and close(M[3][3],A)
assert close(M[1][1],(F+anti)/2) and close(M[2][2],(F+anti)/2)
assert close(M[1][2],(F-anti)/2) and close(M[2][1],(F-anti)/2)
assert all(close(M[i][j],0) for i,j in [(0,1),(0,2),(1,0),(1,3),(2,0),(2,3),(3,1),(3,2)])
R=sp.sqrt(1677)
C=-8*(61865505*c**4+71243676*c**2-133586405)/(2132325*(1677*c**2-1681))
E=8*(2993021138250*c**8-3829980704745*c**6-10763907640543*c**4+21066310928993*c**2-9465468537603)/(27720225*(1677*c**2-1681)**2)
G=14792*(24750*c**4+74045*c**2+23447)/sp.Integer(1081088775)
scale=(cT/cL)**4
assert close(M[8][0],E) and close(M[8][3],C)
assert close(M[0][8]*scale,E) and close(M[3][8]*scale,C)
assert close(M[8][8]*scale,G)

print("ORDER:",",".join(labels))
print("ROWS=final states; COLUMNS=initial states.")
print("cos(theta)=3/5; p_in=1 in every initial channel; units p_in^4/b.")
for row in M:
    print(" ".join(f"{v.real:+.12e}" for v in row))
print("PASS: 81 finite entries; CM energy/momentum conservation for every entry.")
print("PASS: TT block regressions against stages 60 and 68.")
print("PASS: TT<->LL and LL elastic regressions after common-scale conversion.")
print("Cubic vertex cache:",V3_cached.cache_info())
print("Quartic vertex cache:",V4_cached.cache_info())
print("LIMIT: one angle and one benchmark; not partial waves or unitarity.")
