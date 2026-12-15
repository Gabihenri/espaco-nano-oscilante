"""Etapa 119 — numerador longitudinal no ponto não-COM.

Execute da raiz:
    python verificadores/verificar_numerador_nao_com_etapa119.py

Usa a extração compacta do coeficiente z0*z1*z2 de F^(3), algebricamente
equivalente à diferenciação simbólica do gerador da Etapa 54. Compara também
os valores em y=0 diretamente com o gerador publicado.
"""
from pathlib import Path
import sys
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gerador_vertices_eft_etapa54 import (
    Wave, vertex3, q as q_sym, L4 as L4_sym,
    c1 as c1_sym, c2 as c2_sym, Z as Z_sym
)

I = sp.I
y = sp.symbols("y", real=True)
a = 1/sp.sqrt(3)
b = sp.Rational(4, 5)
P = sp.Integer(1)
Q = sp.Rational(7, 10)

g = sp.factor(sp.sqrt(3)*(3*b**2 - 1)**2 /
              (36*sp.sqrt(3)*b**2 + 96*b - 12*sp.sqrt(3)))
p_star = (-sp.Integer(7102049903018285349)
          + sp.Integer(93113590594547204800)*sp.sqrt(3)) / sp.Integer(23376442270682068725300)
c1v, c2v = g, -g + p_star

t0 = sp.simplify((a*(P+Q) - b*(P-Q))/(a+b))
t2 = sp.simplify(-(b/(2*(P-Q+t0)) + a/(2*t0))/(a+b))
t = t0 + t2*y**2
R = P-Q+t
s_norm = sp.sqrt(t**2+y**2)
r_norm = sp.sqrt(R**2+y**2)
q_transfer_norm = sp.sqrt((Q-t)**2+y**2)

def vec(x, yy):
    return sp.Matrix([x, yy, 0])

pvec, qvec = vec(-P, 0), vec(Q, 0)
minus_r, minus_s = vec(R, y), vec(-t, -y)
Qvec = vec(Q-t, -y)
e_p, e_q = sp.Matrix([-1,0,0]), sp.Matrix([1,0,0])
e_rT = sp.Matrix([-y/r_norm, R/r_norm, 0])
e_sL = sp.Matrix([t/s_norm, y/s_norm, 0])
e_internal = sp.Matrix([(Q-t)/q_transfer_norm, -y/q_transfer_norm, 0])
Omega = b*r_norm-a*P

left = [(pvec,a*P,e_p), (minus_r,-b*r_norm,e_rT),
        (Qvec,Omega,e_internal)]
right = [(qvec,a*Q,e_q), (minus_s,-a*s_norm,e_sL),
         (-Qvec,-Omega,e_internal)]

def vertex3_fast(waves):
    """Coeficiente de z0*z1*z2 em 2*c1*X*Y+2*c2*Tr(B1*B2)."""
    sum_xy = 0
    sum_trace = 0
    for i in range(3):
        j,k = [m for m in range(3) if m != i]
        ki,wi,ei = waves[i]
        kj,wj,ej = waves[j]
        kk,wk,ek = waves[k]
        Ai = I*(ki*ei.T+ei*ki.T)  # q_phys=1
        Djk = (wj*wk-kj.dot(kk))*(ej*ek.T+ek*ej.T)
        sum_xy += sp.trace(Ai)*sp.trace(Djk)
        sum_trace += sp.trace(Ai*Djk)
    return sp.simplify(2*c1v*sum_xy+2*c2v*sum_trace)  # Lambda4=Z=1

VL, VR = vertex3_fast(left), vertex3_fast(right)
VL0, VR0 = sp.simplify(VL.subs(y,0)), sp.simplify(VR.subs(y,0))
VL1 = sp.simplify(sp.diff(VL,y).subs(y,0))
VR1 = sp.simplify(sp.diff(VR,y).subs(y,0))

# Compare the y=0 values with the published Etapa 54 generator.
subs_couplings = {q_sym:1, L4_sym:1, Z_sym:1, c1_sym:c1v, c2_sym:c2v}
def published_value(waves):
    data = [Wave(k,w,e) for k,w,e in waves]
    return sp.simplify(vertex3(data).subs(subs_couplings))

left0 = [(k.subs(y,0), sp.simplify(w.subs(y,0)), e.subs(y,0))
         for k,w,e in left]
right0 = [(k.subs(y,0), sp.simplify(w.subs(y,0)), e.subs(y,0))
          for k,w,e in right]
assert sp.simplify(published_value(left0)-VL0) == 0
assert sp.simplify(published_value(right0)-VR0) == 0

F = b*sp.sqrt((P-Q+t)**2+y**2)+a*sp.sqrt(t**2+y**2)-a*(P+Q)
assert sp.simplify(F.subs(y,0)) == 0
assert sp.simplify(sp.diff(F,y,2).subs(y,0)) == 0

R0 = sp.simplify(R.subs(y,0))
transfer0 = sp.simplify((Q-t).subs(y,0))
assert t0.is_positive and R0.is_positive and transfer0.is_positive
assert VL0 == 0 and VR0 != 0
assert VL1 != 0 and VR1 == 0

D2 = sp.simplify(-a**2*Q/t0)
N1 = sp.simplify(-VL1*VR0)
Mminus1 = sp.simplify(N1/D2)
assert sp.simplify(D2+a**2*Q/t0) == 0
assert N1 != 0 and Mminus1 != 0

print("PASS: on-shell curve through quadratic order.")
print("PASS: Etapa 54 generator agrees with compact vertices at y=0.")
print("PASS: nonzero external momenta and internal transfer.")
print("PASS: V_left(0)=0, V_right(0)!=0.")
print("PASS: V_left'(0)!=0, V_right'(0)=0.")
print("V_left'(0) =", sp.N(VL1,24))
print("V_right(0) =", sp.N(VR0,24))
print("D_L/y^2 ->", sp.N(D2,24))
print("N_L/y ->", sp.N(N1,24))
print("M_L*y ->", sp.N(Mminus1,24))
print("Scope: one non-COM point, one exchange channel and one in-plane transverse polarization.")
