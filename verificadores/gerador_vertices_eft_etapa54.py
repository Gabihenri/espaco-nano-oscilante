"""Etapa 54 — gerador simbólico de vértices da EFT F(I1,I2).

Convenções:
- referencial ortonormal local, assinatura (-+++);
- chi^I = q x^I + pi^I;
- B^{IJ} = -dot(chi)^I dot(chi)^J + grad(chi)^I.grad(chi)^J;
- ondas externas entram todas nos vértices, com exp[i(k.x-w t)];
- polarizações canônicas: cada perna traz Z^(-1/2).

O script deriva os vértices cúbico e quártico diferenciando a ação
polinomial em amplitudes formais. Não insere amplitudes de espalhamento
pré-calculadas. Ainda não monta a soma completa de diagramas 2->2.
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
