"""Etapa 178 — polarizações e produtos escalares no DAG, isolados."""
import importlib.util
import os
import sys
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
os.environ["ENO_SKIP_PHYSICAL_MATRIX"] = "1"

def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

dag = load("dag_etapa178", "prototipo_dag_jatos_etapa175.py")
kin = load("kin_etapa178", "jatos_cinematicos_u_etapa152.py")
physical = load("physical_etapa178", "vertices_fisicos_jatos_etapa154.py")

# Memoização por identidade: Expr/LazyJet são imutáveis, e os mesmos nós
# aparecem em várias contrações. Evita materializar repetidamente subárvores.
# O cache é local a esta execução e não altera os módulos canônicos no disco.
_expr_materialize = dag.Expr.materialize
_expr_cache = {}
def _memo_expr_materialize(self):
    key = id(self)
    entry = _expr_cache.get(key)
    if entry is not None and entry[0] is self:
        return entry[1]
    value = _expr_materialize(self)
    _expr_cache[key] = (self, value)
    return value
dag.Expr.materialize = _memo_expr_materialize

_jet_materialize = dag.LazyJet.materialize
_jet_cache = {}
def _memo_jet_materialize(self):
    key = id(self)
    entry = _jet_cache.get(key)
    if entry is not None and entry[0] is self:
        return entry[1]
    value = _jet_materialize(self)
    _jet_cache[key] = (self, value)
    return value
dag.LazyJet.materialize = _memo_jet_materialize
LJ, LP = dag.LazyJet, dag.LazyPJet
N = 6
u = LJ((0,1,0,0,0,0,0))
Z = LJ.constant(0,N)
ONE = LJ.constant(1,N)
sqrt3 = sp.sqrt(3)

def pjet(even, odd=None):
    return LP(even, Z if odd is None else odd)

def pconst(value):
    return LP.constant(value,N)

def vadd(a,b): return tuple(x+y for x,y in zip(a,b))
def vsub(a,b): return tuple(x-y for x,y in zip(a,b))
def vneg(a): return tuple(-x for x in a)
def dot(a,b):
    out=pconst(0)
    for x,y in zip(a,b): out=out+x*y
    return out

def pinverse(a):
    d=(a.even*a.even-u*a.odd*a.odd).inverse()
    return LP(a.even*d,-a.odd*d)

def norm(v):
    sq=dot(v,v)
    assert all(sp.simplify(c)==0 for c in sq.odd.materialize().c), "norma não par"
    return pjet(sq.even.sqrt())

def divide_vector(v,n):
    ni=pinverse(n)
    return tuple(x*ni for x in v)

def compare_jet(a,b,label):
    aa=a.materialize().c
    bb=b.c
    assert len(aa)==len(bb)
    for i,(x,y) in enumerate(zip(aa,bb)):
        delta=sp.simplify(sp.sqrtdenest(x-y))
        assert delta==0,(label,i,delta)
    print(f"PASS: {label} ({len(aa)} coeficientes).")

def compare_pjet(a,b,label):
    compare_jet(a.even,b.even,label+"/par")
    compare_jet(a.odd,b.odd,label+"/ímpar")

def compare_vector(actual, expected, label):
    for i,(a,e) in enumerate(zip(actual,expected)):
        compare_pjet(a,e.value,label+f"/componente-{i}")

# Reconstrução independente no DAG, mantendo a decomposição par/ímpar.
x=(ONE-u)/(ONE+7*u)
ybar=4*(ONE+3*u).sqrt()/(ONE+7*u)
rad=25+58*u-51*u*u
S0=(569+143*u-80*sqrt3*rad.sqrt())/(230*(-ONE-7*u))
xP=pjet(x)
yP=pjet(Z,ybar)
SP=pjet(S0)
q=(xP*sp.Rational(7,10),yP*sp.Rational(7,10),pconst(0))
p=(pconst(-1),pconst(0),pconst(0))
s=(SP*xP,SP*yP,pconst(0))
r=vsub(vadd(p,q),s)
qi=vsub(q,s)
nr=norm(r); ns=norm(s); ni=norm(qi)
emr=(r[1]*pinverse(nr),-r[0]*pinverse(nr),pconst(0))
ems=(s[0]*pinverse(ns),s[1]*pinverse(ns),pconst(0))
eint=tuple(v*pinverse(ni) for v in qi)
ep=(pconst(-1),pconst(0),pconst(0))
eq=(xP,yP,pconst(0))

# Referência canônica: Etapa 154, sem executar vértices matriciais.
left=physical.waves_left
right=physical.waves_right
compare_vector(p,left[0][0],"k_left_1")
compare_vector(vneg(r),left[1][0],"k_left_2")
compare_vector(qi,left[2][0],"k_left_3")
compare_vector(q,right[0][0],"k_right_1")
compare_vector(vneg(s),right[1][0],"k_right_2")
compare_vector(vneg(qi),right[2][0],"k_right_3")
compare_vector(ep,left[0][2],"e_left_1")
compare_vector(emr,left[1][2],"e_left_2")
compare_vector(eint,left[2][2],"e_left_3")
compare_vector(eq,right[0][2],"e_right_1")
compare_vector(ems,right[1][2],"e_right_2")
compare_vector(eint,right[2][2],"e_right_3")

# Todas as contrações k_i.k_j, k_i.e_j e e_i.e_j em cada lado.
def compare_gram(waves, label):
    for i in range(3):
        for j in range(3):
            ki,ei=waves[i][0],waves[i][2]
            kj,ej=waves[j][0],waves[j][2]
            for name,a,b in (
                ("kk",dot(ki,kj),physical.alg.dot(ki,kj)),
                ("ke",dot(ki,ej),physical.alg.dot(ki,ej)),
                ("ee",dot(ei,ej),physical.alg.dot(ei,ej)),
            ):
                compare_pjet(a,b.value,f"{label}/{name}-{i+1}{j+1}")

dag_left=[(p,None,ep),(vneg(r),None,emr),(qi,None,eint)]
dag_right=[(q,None,eq),(vneg(s),None,ems),(vneg(qi),None,eint)]
compare_gram(dag_left,"gram-esquerda")
compare_gram(dag_right,"gram-direita")

print(f"DIAGNÓSTICO: {len(_expr_cache)} nós Expr e {len(_jet_cache)} jatos materializados em cache.")
print("PASS: vetores, polarizações e contrações escalares coincidem exatamente.")
print("Limite: não calcula frequência, Dual angular nem V_L/V_R; nenhum benchmark.")
