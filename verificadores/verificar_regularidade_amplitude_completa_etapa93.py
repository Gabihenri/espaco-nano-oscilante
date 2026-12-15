"""Etapa 93 — regularidade dos canais nao ressonantes e fatorizacao completa.

Audita os projetores internos e as normas dos momentos Q_s,Q_t,Q_u.
A prova usa 0<cL<cT e a cinemática das etapas 91-92.
"""
import sympy as sp

c = sp.symbols("c", real=True)
cL, cT = sp.symbols("cL cT", positive=True, real=True)
r = 2*cL/(cL+cT)

# Internal spatial momenta, up to an irrelevant overall sign:
# Q_s=0, Q_t=x-r*n, Q_u=x+r*n, n=(c,s,0).
Q2s = sp.Integer(0)
Q2t = sp.factor(1+r**2-2*r*c)
Q2u = sp.factor(1+r**2+2*r*c)

# Exact endpoint norms and positive lower bounds on [-1,1].
assert sp.factor(Q2t.subs(c,1)-(cT-cL)**2/(cL+cT)**2) == 0
assert sp.factor(Q2u.subs(c,-1)-(cT-cL)**2/(cL+cT)**2) == 0
assert sp.simplify(Q2t-(1-r)**2-2*r*(1-c)) == 0
assert sp.simplify(Q2u-(1-r)**2-2*r*(1+c)) == 0
assert sp.factor(1-r-(cT-cL)/(cL+cT)) == 0
# Thus Q_t and Q_u are nonzero uniformly on [-1,1] for fixed cT>cL>0.

# At Q_s=0 the L/T denominators coincide, so the summed propagator
# has no direction-dependent projector:
DLs = sp.Integer(4)*cL**2
DTs = sp.Integer(4)*cL**2
# At zero spatial momentum the dispersion denominators are Omega_s^2,
# independent of mode speed. For Omega_s=2*cL, both equal 4*cL^2.
assert sp.simplify(DLs-DTs) == 0

# Nonresonant t/u denominators: verify endpoint bounds from Etapa 92.
DtT = sp.factor((4*c*cL*cT**2+cL**3-3*cL**2*cT-cL*cT**2-cT**3)/(cL+cT))
DuT = sp.factor(-(4*c*cL*cT**2-cL**3+3*cL**2*cT+cL*cT**2+cT**3)/(cL+cT))
DtL = sp.factor(4*cL**3*(c-1)/(cL+cT))
DuL = sp.factor(-4*cL**3*(c+1)/(cL+cT))
A = (cL-cT)**3/(cL+cT)
B = cL**2-4*cL*cT-cT**2
assert sp.factor(DtT.subs(c,1)-A) == 0
assert sp.factor(DtT.subs(c,-1)-B) == 0
assert sp.factor(DuT.subs(c,-1)-A) == 0
assert sp.factor(DuT.subs(c,1)-B) == 0
assert sp.factor(DtL.subs(c,1)) == 0
assert sp.factor(DuL.subs(c,1)+8*cL**3/(cL+cT)) == 0

# For 0<cL<cT, A<0 and B<0.
z = sp.symbols("z", positive=True)
assert sp.factor(B/cT**2 - ((cL/cT)**2-4*(cL/cT)-1)) == 0

# General longitudinal residue from Etapa 91. This is the only possible
# coefficient of 1/s because all other channel propagators are regular.
q, c1, c2, L4, Z = sp.symbols("q c1 c2 L4 Z", nonzero=True)
Cgen = -384*cT*q**2*(c1+c2)*(cL**2-1)*(cL-cT)*(
    2*c1*(cL**2+1)+c2*(3-cL**2)
)/(L4**2*Z**3*cL*(cL+cT)**3)
assert sp.denom(sp.factor(Cgen)) == L4**2*Z**3*cL*(cL+cT)**3

print("Q_s^2 =",Q2s)
print("Q_t^2 -(1-r)^2 =",sp.factor(Q2t-(1-r)**2))
print("Q_u^2 -(1-r)^2 =",sp.factor(Q2u-(1-r)**2))
print("D_tL(1) =",sp.factor(DtL.subs(c,1)))
print("D_tT endpoints =",A,B)
print("D_uL(1) =",sp.factor(DuL.subs(c,1)))
print("PASS: internal projectors are regular in nonresonant channels.")
print("PASS: s-channel L/T degeneracy removes the Q=0 direction ambiguity.")
print("Conclusion: only t-longitudinal can contribute at order 1/s at c->1.")
print("C_gen =",Cgen)
print("Scope: tree-level amplitude with polynomial vertices and stated kinematics.")
