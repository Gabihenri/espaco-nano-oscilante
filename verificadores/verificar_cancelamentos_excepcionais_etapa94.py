"""Etapa 94 — superfícies de cancelamento e ordem subdominante.

Deriva os dois vértices com o gerador original da etapa 54 e verifica
os fatores (c-1) nas superfícies C_gen=0. A ordem é expressa em
s=sqrt(1-c^2): D_tL=O(s^2).
"""
import sys
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gerador_vertices_eft_etapa54 import Wave, vertex3

c = sp.symbols("c", real=True)
cL, cT = sp.symbols("cL cT", positive=True, real=True)
c1, c2, q, L4, Z = sp.symbols("c1 c2 q L4 Z", nonzero=True)
s = sp.sqrt(1-c**2)
r = 2*cL/(cL+cT)
x = sp.Matrix([1,0,0])
n = sp.Matrix([c,s,0])
t = sp.Matrix([-s,c,0])

Q = sp.simplify(-(x-r*n))
Omega = sp.simplify(-(cL-cT*r))
eQ = sp.simplify(Q/sp.sqrt(Q.dot(Q)))

def V(legs):
    return vertex3([Wave(k,w,e) for k,w,e in legs])

VL = V([(x,cL,x), (-r*n,-cT*r,t), (Q,Omega,eQ)])
VR = V([(-x,cL,-x), (r*n,-cL*r,-n), (-Q,-Omega,eQ)])

# Remove the explicit external transverse factor s from the left vertex.
H = sp.factor(sp.together(VL/s))
Hnum, Hden = sp.fraction(H)
R = sp.factor(sp.together(VR))
Rnum, Rden = sp.fraction(R)

B = 2*c1*(cL**2+1)+c2*(3-cL**2)

# Exceptional surface I: B=0. The numerator of VL/s has a factor c-1.
H_B = sp.factor(Hnum.subs(c2, -2*c1*(cL**2+1)/(3-cL**2)))
assert sp.Poly(sp.together(H_B).as_numer_denom()[0], c).rem(sp.Poly(c-1, c)).is_zero

# Exceptional surface II: c1+c2=0. The right vertex numerator has
# factors (c-1)(c+1), so VR=O(1-c)=O(s^2).
R_sum = sp.factor(Rnum.subs(c2, -c1))
assert sp.Poly(sp.together(R_sum).as_numer_denom()[0], c).rem(sp.Poly(c-1, c)).is_zero
assert sp.Poly(sp.together(R_sum).as_numer_denom()[0], c).rem(sp.Poly(c+1, c)).is_zero

# Explicit factor certificates, retained for audit.
HB_factor = sp.factor(H_B)
RS_factor = sp.factor(R_sum)
assert sp.cancel(HB_factor/(c-1)) != 0
assert sp.cancel(RS_factor/((c-1)*(c+1))) != 0

# Since D_tL = 4 cL^3(c-1)/(cL+cT), it is O(s^2).
DtL = 4*cL**3*(c-1)/(cL+cT)
assert sp.factor(DtL/(s**2) + 4*cL**3/((cL+cT)*(1+c))) == 0

# Thus the t-longitudinal exchange is O(s) on either exceptional surface.
# On their intersection it is O(s^3), because both vertices gain a factor.
intersection = sp.factor(B.subs(c2,-c1))
assert intersection == c1*(3*cL**2-1)

print("B=0 surface: numerator(VL/s) has exact factor (c-1).")
print("c1+c2=0 surface: numerator(VR) has exact factors (c-1)(c+1).")
print("D_tL/s^2 =",sp.factor(DtL/s**2))
print("Intersection condition:",intersection,"= 0.")
print("Orders: B=0 -> VL=O(s^3), VR=O(1), M_tL=O(s).")
print("Orders: c1+c2=0 -> VL=O(s), VR=O(s^2), M_tL=O(s).")
print("Intersection (nontrivial c1): cL^2=1/3; M_tL=O(s^3).")
print("PASS: exceptional-surface factor certificates.")
print("Scope: tree-level t-longitudinal exchange; full finite limit also includes regular diagrams.")
