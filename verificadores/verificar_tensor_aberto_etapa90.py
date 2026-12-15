"""Etapa 90 — amplitude com índice transversal aberto e projeção física.

Executar no diretório verificadores:
    python verificar_tensor_aberto_etapa90.py

Usa o gerador da etapa 54, monta contato + trocas s,t,u e mantém aberto
o índice da polarização transversal de saída. Verifica a projeção P_ij.
"""
import sympy as sp
from gerador_vertices_eft_etapa54 import Wave, vertex3, vertex4, q, L4, c1, c2, Z

c = sp.symbols("c", real=True)
s = sp.sqrt(1-c**2)
cT = sp.sqrt(sp.Rational(43,45))
cL = sp.sqrt(sp.Rational(13,15))
r = sp.simplify(2*cL/(cT+cL))
subs = {q: 1, L4: 100, c1: sp.Rational(1,2),
        c2: 1, Z: sp.Rational(9,10)}

n = sp.Matrix([c,s,0])
ex = sp.Matrix([1,0,0])

def legs_for(e_out):
    # All momenta incoming. Leg 2 is the outgoing transverse state,
    # whose polarization index is deliberately left open.
    return [
        (ex, cL, ex),
        (-ex, cL, -ex),
        (-r*n, -cT*r, e_out),
        (r*n, -cL*r, -n),
    ]

def V3(data):
    return vertex3([Wave(k,w,e) for k,w,e in data]).subs(subs)

def V4(data):
    return vertex4([Wave(k,w,e) for k,w,e in data]).subs(subs)

PAIRINGS = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]

def full_tree_amplitude(e_out):
    data = legs_for(e_out)
    result = V4(data)  # quartic contact term
    for (ia,ib),(ic,id_) in PAIRINGS:
        ka,wa,_ = data[ia]
        kb,wb,_ = data[ib]
        Q = sp.simplify(-(ka+kb))
        Omega = sp.simplify(-(wa+wb))
        Q2 = sp.factor(Q.dot(Q))
        Qnorm = sp.sqrt(Q2)
        internal_polarizations = [
            (cL, [sp.simplify(Q/Qnorm)]),
            (cT, [sp.simplify(sp.Matrix([-Q[1],Q[0],0])/Qnorm),
                  sp.Matrix([0,0,1])]),
        ]
        for speed, pols in internal_polarizations:
            denominator = sp.factor(Omega**2-speed**2*Q2)
            for e_internal in pols:
                left = V3([data[ia],data[ib],(Q,Omega,e_internal)])
                right = V3([data[ic],data[id_],(-Q,-Omega,e_internal)])
                result += -left*right/denominator
    return sp.factor(result)

# Coefficients of the open spatial index: M(e)=e_i M_i.
Mx = full_tree_amplitude(sp.Matrix([1,0,0]))
My = full_tree_amplitude(sp.Matrix([0,1,0]))
Mz = full_tree_amplitude(sp.Matrix([0,0,1]))
M = sp.Matrix([Mx,My,Mz])

# Physical transverse projector for outgoing momentum parallel to n.
P = sp.eye(3)-n*n.T
t = sp.Matrix([-s,c,0])
M_T = sp.simplify(P*M)
M_t = sp.factor(t.dot(M))

R = sp.sqrt(1677)
C = sp.Rational(56416,135)-sp.Rational(53728,5265)*R
Ax = -sp.Rational(399272,675)+sp.Rational(380248,26325)*R
Ay = -sp.Rational(516464,675)+sp.Rational(163952,8775)*R

lim_x = sp.simplify(sp.limit((1-c)*Mx,c,1,dir="-"))
lim_y = sp.simplify(sp.limit(s*My,c,1,dir="-"))
lim_phys = sp.simplify(sp.limit(s*M_t,c,1,dir="-"))

assert sp.simplify(Mz) == 0
assert all(sp.simplify(M_T[j]-t[j]*M_t)==0 for j in range(3))
assert sp.simplify(lim_x-Ax)==0
assert sp.simplify(lim_y-Ay)==0
assert sp.simplify(lim_phys-C)==0

# The projected response is a physical transverse vector and its norm
# diverges as |C|/s; the stronger Mx component is removed by projection.
assert sp.simplify(sp.limit(M_T[0],c,1,dir="-")+C)==0
assert sp.simplify(sp.limit(s*M_T[1],c,1,dir="-")-C)==0

print("lim (1-c) M_x =", lim_x, "≈", sp.N(lim_x,14))
print("lim s M_y =", lim_y, "≈", sp.N(lim_y,14))
print("lim s (t_i M_i) =", lim_phys, "≈", sp.N(lim_phys,14))
print("PASS: open-index amplitude, transverse projection, and collinear limits.")
print("Scope: tree-level benchmark; no loop resummation or unitarity conclusion.")
