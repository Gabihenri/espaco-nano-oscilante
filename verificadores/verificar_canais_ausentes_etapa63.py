"""Etapa 63 — dois setores ausentes calculados diretamente da EFT.
Standalone: inclui a implementação mínima dos vértices cúbico/quártico.
Benchmark e convenções iguais às etapas 59–61.
"""
from dataclasses import dataclass
from itertools import permutations
import sympy as sp

I = sp.I
q, L4, c1, c2, Z = sp.symbols("q Lambda4 c1 c2 Z", nonzero=True)
@dataclass(frozen=True)
class Wave:
    k: sp.Matrix
    omega: sp.Expr
    e: sp.Matrix

def _validate_wave(w):
    assert w.k.shape == (3, 1)
    assert w.e.shape == (3, 1)

def build_B_perturbations(waves):
    """Return B1 (linear) and B2 (quadratic) in formal wave amplitudes."""
    n = len(waves)
    z = sp.symbols(f"z0:{n}")
    B1, B2 = sp.zeros(3), sp.zeros(3)
    for a, wa in enumerate(waves):
        _validate_wave(wa)
        B1 += z[a] * I*q*(wa.k*wa.e.T + wa.e*wa.k.T)
    # Ordered double sum with 1/2: gives the correct cross coefficient
    # for distinct legs and the correct diagonal self-contraction.
    for a, wa in enumerate(waves):
        for b, wb in enumerate(waves):
            scalar = wa.omega*wb.omega - wa.k.dot(wb.k)
            sym_outer = wa.e*wb.e.T + wb.e*wa.e.T
            B2 += z[a]*z[b]*scalar*sym_outer/2
    return z, B1, B2

def vertex3(waves):
    """Canonical cubic vertex for three distinct incoming legs."""
    if len(waves) != 3:
        raise ValueError("vertex3 requires exactly three waves")
    z, B1, B2 = build_B_perturbations(waves)
    X, Y = sp.trace(B1), sp.trace(B2)
    L3 = (2*c1*X*Y + 2*c2*sp.trace(B1*B2))/(L4*Z**sp.Rational(3,2))
    v = sp.diff(L3, *z).subs({x: 0 for x in z})
    return sp.factor(v)

def vertex4(waves):
    """Canonical quartic contact vertex for four distinct incoming legs."""
    if len(waves) != 4:
        raise ValueError("vertex4 requires exactly four waves")
    z, B1, B2 = build_B_perturbations(waves)
    Y = sp.trace(B2)
    L4int = (c1*Y**2 + c2*sp.trace(B2*B2))/(L4*Z**2)
    v = sp.diff(L4int, *z).subs({x: 0 for x in z})
    return sp.factor(v)

def longitudinal_reference():
    """Independent closed forms for all-x longitudinal legs, for tests."""
    ks = sp.symbols("k0:4")
    ws = sp.symbols("w0:4")
    v3 = (8*I*q*(c1+c2)*
          (-3*ks[0]*ks[1]*ks[2]
           +ks[0]*ws[1]*ws[2]
           +ks[1]*ws[0]*ws[2]
           +ks[2]*ws[0]*ws[1])/(L4*Z**sp.Rational(3,2)))
    v4 = (8*(c1+c2)*
          (3*ks[0]*ks[1]*ks[2]*ks[3]
           -ks[0]*ks[1]*ws[2]*ws[3]
           -ks[0]*ks[2]*ws[1]*ws[3]
           -ks[0]*ks[3]*ws[1]*ws[2]
           -ks[1]*ks[2]*ws[0]*ws[3]
           -ks[1]*ks[3]*ws[0]*ws[2]
           -ks[2]*ks[3]*ws[0]*ws[1]
           +3*ws[0]*ws[1]*ws[2]*ws[3])/(L4*Z**2))
    return ks, ws, v3, v4

def run_tests():
    ks, ws, ref3, ref4 = longitudinal_reference()
    waves3 = [Wave(sp.Matrix([ks[i],0,0]), ws[i], sp.Matrix([1,0,0]))
              for i in range(3)]
    waves4 = [Wave(sp.Matrix([ks[i],0,0]), ws[i], sp.Matrix([1,0,0]))
              for i in range(4)]
    assert sp.simplify(vertex3(waves3)-ref3) == 0
    assert sp.simplify(vertex4(waves4)-ref4) == 0

    # Permutation symmetry for distinct external legs.
    v3base = vertex3(waves3)
    for perm in permutations(waves3):
        assert sp.simplify(vertex3(list(perm))-v3base) == 0
    v4base = vertex4(waves4)
    for perm in permutations(waves4):
        assert sp.simplify(vertex4(list(perm))-v4base) == 0

    # A generic non-collinear configuration: B2 must be symmetric in I,J.
    generic = [
        Wave(sp.Matrix([1,0,0]), sp.Symbol("w1"), sp.Matrix([0,0,1])),
        Wave(sp.Matrix([0,1,0]), sp.Symbol("w2"), sp.Matrix([1,0,0])),
        Wave(sp.Matrix([0,0,1]), sp.Symbol("w3"), sp.Matrix([0,1,0])),
    ]
    _, _, B2 = build_B_perturbations(generic)
    assert B2 == B2.T
    print("PASS: longitudinal cubic and quartic reference identities")
    print("PASS: full permutation symmetry for 3- and 4-leg vertices")
    print("PASS: B2 field-space tensor symmetry in a non-collinear test")
    print("Scope: vertex generation only; no complete 2->2 amplitude/unitarity.")

if __name__ == "__main__":
    run_tests()

# Mixed-channel calculations invalidated by etapa66.
raise SystemExit('INVALIDADO: TL viola conservação de momento no CM. O resultado TT antissimétrico acima permanece válido; ver modelo/correcao-cinematica-mistos-etapa66.md.')

# --- kinematics and amplitude assembly ---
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


def state_TT(e1,e2):
    return [(k*x,ET,e1),(-k*x,ET,e2)]
def state_TL(eT):
    return [(k*x,ET,eT),(-p*x,EL,-x)]
def out_TT(e1,e2):
    return [(-k*n,-ET,e1),(k*n,-ET,e2)]
def out_TL(eT):
    return [(-k*n,-ET,eT),(p*n,-EL,-n)]

# Antisymmetric transverse pair TT_yz^(-).
Ain=[(state_TT(y,z),1/rt),(state_TT(z,y),-1/rt)]
Aout=[(out_TT(t,z),1/rt),(out_TT(z,t),-1/rt)]
Maa=sp.factor(sum(ci*co*amp(ii+oo) for ii,ci in Ain for oo,co in Aout))
expected_AA=-32*(431505*c**2-90992)/sp.Integer(275069925)
assert sp.simplify(Maa-expected_AA)==0

# Mixed TL channel: transverse z polarization and longitudinal partner.
Mtl=sp.factor(amp(state_TL(z)+out_TL(z)))
# Reverse process: incoming (-n,+n), outgoing (-x,+x).
Mtl_reverse=sp.factor(amp([
    (-k*n,ET,z),(p*n,EL,n),(k*x,-ET,z),(-p*x,-EL,x)
]))
assert sp.simplify(Mtl-Mtl_reverse)==0
# Reflection selection: out-of-plane -> in-plane transverse polarization.
Mtl_cross=sp.factor(amp(state_TL(z)+out_TL(t)))
assert sp.simplify(Mtl_cross)==0

print("TT_yz(-) -> TT_yz(-) =",Maa)
print("TL(z) -> TL(z) =",Mtl)
print("reverse TL(z) =",Mtl_reverse)
print("TL(z) -> TL(t) =",Mtl_cross)
print("PASS: antisymmetric TT channel matches exact closed form.")
print("PASS: TL direct/reverse reciprocity.")
print("PASS: out-of-plane/in-plane mixed-polarization selection rule.")
print("Scope: two additional sectors only; not yet a complete 9-channel matrix.")
