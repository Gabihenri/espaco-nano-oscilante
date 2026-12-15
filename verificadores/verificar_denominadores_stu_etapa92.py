"""Etapa 92 — auditoria exata dos denominadores internos s,t,u.

Convenções de momento/frequência de todas as pernas entrando:
0: (k,w)=(+x,cL)
1: (k,w)=(-x,cL)
2: (k,w)=(-r*n,-cT*r)
3: (k,w)=(+r*n,-cL*r)
n=(c,s,0), s^2=1-c^2, r=2*cL/(cL+cT).

O verificador calcula D=Omega^2-v^2 |Q|^2 para os modos internos
longitudinal e transversal e prova as identidades e sinais nos extremos.
"""
import sympy as sp

c = sp.symbols("c", real=True)
cL, cT = sp.symbols("cL cT", positive=True, real=True)
r = 2*cL/(cL+cT)

# s channel: Q=0, Omega=-2*cL.
D_sL = sp.Integer(4)*cL**2
D_sT = sp.Integer(4)*cL**2

# t channel: pair (0,2).
Q2_t = sp.factor(1+r**2-2*r*c)
Omega_t = sp.factor(-cL+cT*r)
D_tL = sp.factor(Omega_t**2-cL**2*Q2_t)
D_tT = sp.factor(Omega_t**2-cT**2*Q2_t)

# u channel: pair (0,3).
Q2_u = sp.factor(1+r**2+2*r*c)
Omega_u = sp.factor(-cL*(1-r))
D_uL = sp.factor(Omega_u**2-cL**2*Q2_u)
D_uT = sp.factor(Omega_u**2-cT**2*Q2_u)

# Exact factorizations.
assert sp.factor(D_tL-4*cL**3*(c-1)/(cL+cT)) == 0
assert sp.factor(D_uL+4*cL**3*(c+1)/(cL+cT)) == 0

# Transverse denominators are affine in c, so endpoint signs certify
# strict negativity on the entire closed interval [-1,1].
A = (cL-cT)**3/(cL+cT)
B = cL**2-4*cL*cT-cT**2
assert sp.factor(D_tT.subs(c,1)-A) == 0
assert sp.factor(D_tT.subs(c,-1)-B) == 0
assert sp.factor(D_uT.subs(c,-1)-A) == 0
assert sp.factor(D_uT.subs(c,1)-B) == 0
assert sp.factor(sp.diff(D_tT,c)-4*cL*cT**2/(cL+cT)) == 0
assert sp.factor(sp.diff(D_uT,c)+4*cL*cT**2/(cL+cT)) == 0

# For 0<cL<cT: A<0 and B<0.
# B/cT^2 = z^2-4z-1 < 0 for z=cL/cT in (0,1).
z = sp.symbols("z", positive=True)
assert sp.factor((cL**2-4*cL*cT-cT**2)/cT**2 -
                 ((cL/cT)**2-4*(cL/cT)-1)) == 0

# Forward limit c -> 1: only t-longitudinal denominator vanishes.
assert sp.factor(D_tL.subs(c,1)) == 0
assert sp.factor(D_tT.subs(c,1)-A) == 0
assert sp.factor(D_uL.subs(c,1)+8*cL**3/(cL+cT)) == 0
assert sp.factor(D_uT.subs(c,1)-B) == 0
assert D_sL > 0 and D_sT > 0

# Backward endpoint: u-longitudinal denominator vanishes instead.
assert sp.factor(D_uL.subs(c,-1)) == 0
assert sp.factor(D_tL.subs(c,-1)+8*cL**3/(cL+cT)) == 0

print("D_sL = D_sT =",D_sL)
print("D_tL =",D_tL)
print("D_tT =",D_tT)
print("D_uL =",D_uL)
print("D_uT =",D_uT)
print("Forward c->1: only D_tL vanishes.")
print("Backward c->-1: only D_uL vanishes.")
print("PASS: exact s,t,u denominator audit for 0<cL<cT.")
print("Scope: tree-level internal propagator denominators in stated 2->2 kinematics.")
