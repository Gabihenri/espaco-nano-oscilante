"""Etapa 154 — vértices físicos com jatos pares/ímpares e dual angular.

Executar da raiz:
    python verificadores/vertices_fisicos_jatos_etapa154.py

Requer SymPy e os verificadores das Etapas 151–153.
O cálculo permanece formal, truncado em u^6.
"""
import importlib.util, sys, os
from pathlib import Path
import sympy as sp

HERE=Path(__file__).resolve().parent
print("ETAPA154: módulo carregado; iniciando imports cinemáticos e algébricos", flush=True)

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod

kin=load("kinematica_etapa152",HERE/"jatos_cinematicos_u_etapa152.py")
print("ETAPA154: cinemática importada", flush=True)
alg=load("algebra_etapa153",HERE/"jatos_paridade_duais_etapa153.py")
print("ETAPA154: álgebra de jatos importada", flush=True)
Jet,PJet,Dual=kin.Jet,alg.PJet,alg.Dual
N=6
Z=Jet.constant(0,N)
ONE=Jet.constant(1,N)
sqrt3=sp.sqrt(3)
a=1/sqrt3
b=sp.Rational(4,5)
P=sp.Integer(1)
Q=sp.Rational(7,10)

def pj(even,odd=None):
    return PJet(even,Z if odd is None else odd)
def dconst(value):
    return Dual(value,PJet.constant(0)) if isinstance(value,PJet) else Dual.constant(value)
def dfrom(value,derivative):
    return Dual(value,derivative)
def vec_add(v,w): return tuple(x+y for x,y in zip(v,w))
def vec_sub(v,w): return tuple(x-y for x,y in zip(v,w))
def vec_neg(v): return tuple(-x for x in v)
def vec_scale(c,v): return tuple(c*x for x in v)
def vec_div(v,c): return tuple(x/c for x in v)
def vec_dot(v,w): return alg.dot(v,w)
def vec_norm(v): return alg.norm(v)
def vec_normalize(v): return alg.normalize(v)
def zero_coeffs(j):
    # Denest nested algebraic radicals before testing exact zero.
    # `simplify` alone leaves nonzero-looking expressions such as
    # sqrt(73-40*sqrt(3)) even when they equal 4*sqrt(3)-5.
    return all(sp.simplify(sp.sqrtdenest(c)) == 0 for c in j.c)

# Signed analytic branch: y=z*ybar(u).
x=pj(kin.x)
y=pj(Z,kin.ybar)
S=pj(kin.S0)
Sdot=pj(Z,kin.sdotbar)
t=pj(-ONE-kin.u)
print("ETAPA154: jatos cinemáticos preparados", flush=True)

# Theta=0 values and first theta derivatives.
p=(dconst(-P),dconst(0),dconst(0))
q=(dconst(Q*x),dconst(Q*y),dconst(0))
s_value=(S*x,S*y,pj(Z))
s_deriv=(Sdot*x-S*y,Sdot*y+S*x,pj(Z))
s=tuple(dfrom(s_value[i],s_deriv[i]) for i in range(3))
r=vec_sub(vec_add(p,q),s)
qi=vec_sub(q,s)
print("ETAPA154: vetores cinemáticos e derivadas angulares construídos", flush=True)

# Magnitudes and unit polarizations; norms are computed as formal jets.
nr=vec_norm(r)
ns=vec_norm(s)
ni=vec_norm(qi)
# The three norms must be even in z for the local square-root branch.
print("ETAPA154: normas formais calculadas; verificando paridade", flush=True)
for label,n in (("R",nr),("S",ns),("I",ni)): 
    if not zero_coeffs(n.value.odd):
        raise ArithmeticError(f"Norma {label} não é par em z; ramo sqrt inadequado.")

ep=(dconst(-1),dconst(0),dconst(0))
eq=(dconst(x),dconst(y),dconst(0))
# mr=-r, hence e_mr=(-mr_y/|r|,mr_x/|r|)=(r_y/|r|,-r_x/|r|).
emr=(r[1]/nr,-r[0]/nr,dconst(0))
ems=(s[0]/ns,s[1]/ns,dconst(0))
eint=vec_div(qi,ni)
print("ETAPA154: polarizações normalizadas", flush=True)

omega=b*nr-dconst(a*P)
waves_left=[
    (p,dconst(a*P),ep),
    (vec_neg(r),-b*nr,emr),
    (qi,omega,eint),
]
print("ETAPA154: iniciando montagem das ondas", flush=True)
waves_right=[
    (q,dconst(a*Q),eq),
    (vec_neg(s),-a*ns,ems),
    (vec_neg(qi),-omega,eint),
]
if os.environ.get("ENO_SKIP_PHYSICAL_MATRIX", "0") == "1":
    print("ETAPA154: vértices matriciais omitidos por solicitação do diagnóstico isolado", flush=True)
else:
    print("ETAPA154: ondas montadas; iniciando vértice esquerdo matricial", flush=True)
    VL=alg.vertex3(waves_left,dconst(t))
    print("ETAPA154: vértice esquerdo concluído; iniciando vértice direito", flush=True)
    VR=alg.vertex3(waves_right,dconst(t))
    print("ETAPA154: vértice direito concluído; iniciando produto F", flush=True)
    F=VL.derivative*VR.value
    print("ETAPA154: produto F concluído", flush=True)

if __name__=="__main__":
    # Independent checks against the scalar kinematics of Etapa 152.
    assert zero_coeffs(nr.value.even-kin.R0)
    assert zero_coeffs(ns.value.even-kin.S0)
    # The on-shell left vertex is expected to vanish at theta=0.
    left_residual=VL.value
    print("||r|| - R0 coefficients:",[sp.simplify(c) for c in (nr.value.even-kin.R0).c])
    print("||s|| - S0 coefficients:",[sp.simplify(c) for c in (ns.value.even-kin.S0).c])
    print("V_L(theta=0), even coefficients:",[sp.simplify(c) for c in left_residual.even.c])
    print("V_L(theta=0), odd coefficients:",[sp.simplify(c) for c in left_residual.odd.c])
    print("V_L angular derivative, even:",[sp.simplify(c) for c in VL.derivative.even.c])
    print("V_R(theta=0), even:",[sp.simplify(c) for c in VR.value.even.c])
    print("F=V_L'(0)V_R(0), even:",[sp.simplify(c) for c in F.even.c])
    print("F odd coefficients:",[sp.simplify(c) for c in F.odd.c])
    if not zero_coeffs(F.odd):
        raise AssertionError("A simetria esperada exige F par; coeficientes ímpares não nulos.")
    print("PASS: vetores físicos e vértices avaliados por jatos formais.")
    print("Nota: c4/c6 só serão certificados após execução independente e comparação matricial.")
