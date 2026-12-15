"""Etapa 153 — álgebra de paridade, duais e matrizes."""
from dataclasses import dataclass
import importlib.util, sys
from pathlib import Path
import sympy as sp

# Reuse the exact Jet class already loaded by the kinematics module.
# Loading the same source under a second module name creates a distinct
# Python class, which breaks isinstance-based coercion in PJet.
if "jatos151" in sys.modules:
    module=sys.modules["jatos151"]
else:
    source=Path(__file__).with_name("jatos_formais_u_etapa151.py")
    spec=importlib.util.spec_from_file_location("jatos151",source)
    module=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=module
    spec.loader.exec_module(module)
Jet=module.Jet
N=6
ZERO=Jet.constant(0,N)
ONE=Jet.constant(1,N)
U=Jet.variable(N)

def iszero(j):
    return all(sp.simplify(c)==0 for c in j.c)

@dataclass(frozen=True)
class PJet:
    even: Jet
    odd: Jet
    @classmethod
    def constant(cls,x): return cls(Jet.constant(x,N),ZERO)
    def coerce(self,x): return x if isinstance(x,PJet) else PJet.constant(x)
    def __add__(self,x):
        x=self.coerce(x); return PJet(self.even+x.even,self.odd+x.odd)
    __radd__=__add__
    def __neg__(self): return PJet(-self.even,-self.odd)
    def __sub__(self,x): return self+(-self.coerce(x))
    def __mul__(self,x):
        x=self.coerce(x)
        return PJet(self.even*x.even+U*self.odd*x.odd,
                    self.even*x.odd+self.odd*x.even)
    __rmul__=__mul__
    def inverse(self):
        d=(self.even*self.even-U*self.odd*self.odd).inverse()
        return PJet(self.even*d,-self.odd*d)
    def __truediv__(self,x): return self*self.coerce(x).inverse()
    def sqrt_even(self):
        if not iszero(self.odd): raise ValueError("argumento não par")
        return PJet(self.even.sqrt(),ZERO)

@dataclass(frozen=True)
class Dual:
    value: PJet
    derivative: PJet
    @classmethod
    def constant(cls,x): return cls(PJet.constant(x),PJet.constant(0))
    def coerce(self,x): return x if isinstance(x,Dual) else Dual.constant(x)
    def __add__(self,x):
        x=self.coerce(x); return Dual(self.value+x.value,self.derivative+x.derivative)
    __radd__=__add__
    def __neg__(self): return Dual(-self.value,-self.derivative)
    def __sub__(self,x): return self+(-self.coerce(x))
    def __mul__(self,x):
        x=self.coerce(x)
        return Dual(self.value*x.value,self.derivative*x.value+self.value*x.derivative)
    __rmul__=__mul__
    def __truediv__(self,x): return self*self.coerce(x).inverse()
    def inverse(self):
        v=self.value.inverse()
        return Dual(v,-v*self.derivative*v)
    def __truediv__(self,x): return self*self.coerce(x).inverse()

def dz(): return Dual.constant(0)
def outer(a,b): return tuple(tuple(x*y for y in b) for x in a)
def madd(A,B): return tuple(tuple(x+y for x,y in zip(ra,rb)) for ra,rb in zip(A,B))
def mscale(s,A): return tuple(tuple(s*x for x in row) for row in A)
def matmul(A,B):
    return tuple(tuple(sum((A[i][k]*B[k][j] for k in range(len(B))),dz())
                         for j in range(len(B[0]))) for i in range(len(A)))
def trace(A):
    out=dz()
    for i in range(len(A)): out=out+A[i][i]
    return out
def dot(a,b):
    out=dz()
    for x,y in zip(a,b): out=out+x*y
    return out
def norm(v):
    sq=dot(v,v)
    root=sq.value.sqrt_even()
    return Dual(root,sq.derivative/(2*root))
def normalize(v):
    n=norm(v)
    return tuple(x/n for x in v)
def wave_A(k,e):
    return mscale(Dual.constant(sp.I),madd(outer(k,e),outer(e,k)))
def wave_D(wj,wk,kj,kk,ej,ek):
    C=wj*wk-dot(kj,kk)
    return mscale(C,madd(outer(ej,ek),outer(ek,ej)))
def vertex3(waves,t):
    total=dz()
    for i in range(3):
        j,k=[n for n in range(3) if n!=i]
        ki,wi,ei=waves[i]; kj,wj,ej=waves[j]; kk,wk,ek=waves[k]
        A=wave_A(ki,ei); D=wave_D(wj,wk,kj,kk,ej,ek)
        total=total+2*trace(A)*trace(D)+2*t*trace(matmul(A,D))
    return total
def pzero(x): return iszero(x.even) and iszero(x.odd)
def assert_pzero(x): assert pzero(x),(x.even.c,x.odd.c)

if __name__=="__main__":
    # (1+2z)(1-2z)=1-4u and inverse identity.
    a=PJet(Jet.constant(1,N),Jet.constant(2,N))
    b=PJet(Jet.constant(1,N),Jet.constant(-2,N))
    assert_pzero(a*b-PJet(ONE-4*U,ZERO))
    assert_pzero(a*a.inverse()-PJet.constant(1))

    # Dual product and inverse.
    f=Dual(PJet(Jet((1,2,3,0,0,0,0)),Jet((2,1,0,0,0,0,0))),
           PJet(Jet((3,1,0,0,0,0,0)),Jet((1,0,0,0,0,0,0))))
    g=Dual(PJet(Jet((2,1,0,0,0,0,0)),ZERO),
           PJet(Jet((1,0,0,0,0,0,0)),ZERO))
    h=f*g
    assert_pzero(h.derivative-(f.derivative*g.value+f.value*g.derivative))
    assert_pzero((f*f.inverse()).derivative)

    # Norm derivative and unit-vector normalization.
    v=(Dual(PJet(Jet((3,1,0,0,0,0,0)),ZERO),PJet(Jet((1,0,0,0,0,0,0)),ZERO)),
       Dual(PJet(ZERO,Jet((4,1,0,0,0,0,0))),PJet(ZERO,Jet((2,0,0,0,0,0,0)))),
       Dual.constant(0))
    nv=normalize(v)
    assert_pzero(dot(nv,nv).value-PJet.constant(1))
    assert_pzero(dot(nv,nv).derivative)

    # Matrix trace contraction on exact test data.
    k1=(Dual.constant(1),Dual.constant(0),Dual.constant(0))
    e1=(Dual.constant(0),Dual.constant(1),Dual.constant(0))
    k2=(Dual.constant(0),Dual.constant(1),Dual.constant(0))
    e2=(Dual.constant(1),Dual.constant(0),Dual.constant(0))
    k3=(Dual.constant(-1),Dual.constant(-1),Dual.constant(0))
    e3=(Dual.constant(0),Dual.constant(0),Dual.constant(1))
    waves=[(k1,Dual.constant(1),e1),(k2,Dual.constant(1),e2),
           (k3,Dual.constant(2),e3)]
    out=vertex3(waves,Dual.constant(sp.Rational(1,3)))
    assert_pzero(out.derivative)
    print("PASS: extensão par/ímpar z²=u.")
    print("PASS: duais, inverso, norma e normalização.")
    print("PASS: matrizes, traços e contração do vértice em dados de teste.")
    print("Limite: infraestrutura; ainda não avalia o vértice físico completo.")
