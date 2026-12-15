"""Etapa 79 — auditoria estrutural da matriz ordenada de dois fônons.
Não atribui zeros a elementos não calculados: lista explicitamente o bloco
transversal antissimétrico e seus acoplamentos ainda não auditados.
"""
import sympy as sp

# Base TT ordenada: yy, yz, zy, zz.
# Base adaptada à troca: yy, zz, (yz+zy)/sqrt(2), (yz-zy)/sqrt(2).
r2 = sp.sqrt(2)
U = sp.Matrix([
    [1,0,0,0],
    [0,0,1/r2,1/r2],
    [0,0,1/r2,-1/r2],
    [0,1,0,0],
])
assert U.T*U == sp.eye(4)

# O setor TT simétrico tem dimensão 3 e o antissimétrico dimensão 1.
P = sp.zeros(4)
pairs=[("y","y"),("y","z"),("z","y"),("z","z")]
for i,(a,b) in enumerate(pairs):
    P[pairs.index((b,a)),i]=1
Pe=(sp.eye(4)+P)/2
Po=(sp.eye(4)-P)/2
assert Pe.rank()==3 and Po.rank()==1
assert Pe*Po==sp.zeros(4)

# No espaço TT + LL, o subespaço conhecido inclui:
# 3x3 TT simétrico, 1x1 TT antissimétrico, e LL acoplado ao TT simétrico.
# Os quatro acoplamentos independentes do estado TT antissimétrico com
# (TTyy, TTzz, TTyz+, LL) ainda precisam de cálculo explícito.
unknown_pairs=[
    ("TT_yz_minus","TT_yy"),
    ("TT_yz_minus","TT_zz"),
    ("TT_yz_minus","TT_yz_plus"),
    ("TT_yz_minus","LL"),
]
assert len(unknown_pairs)==4

# Matriz total: 4 estados TT + 4 mistos + LL = 9.
basis=["TT_yy","TT_yz","TT_zy","TT_zz",
       "TL_t","TL_z","LT_t","LT_z","LL"]
assert len(basis)==9 and len(set(basis))==9

print("PASS: Cartesian ordered basis has 9 channels.")
print("PASS: TT exchange decomposition has dimensions 3 + 1.")
print("Known TT symmetric block: 3x3; TT antisymmetric diagonal: 1x1.")
print("Unresolved independent TT-antisymmetric couplings:",len(unknown_pairs))
for a,b in unknown_pairs:
    print("OPEN:",a,"<->",b)
print("No uncomputed matrix element was set to zero.")
