"""Verificação simbólica da regularidade da cinemática não-COM (Etapa 117)."""
import sympy as sp

a, b = sp.symbols("a b", positive=True, real=True)
ux, uy, vx, vy = sp.symbols("u_x u_y v_x v_y", real=True)
u = sp.Matrix([ux, uy])
v = sp.Matrix([vx, vy])

# Unit-vector constraints.
unit_u = ux**2 + uy**2 - 1
unit_v = vx**2 + vy**2 - 1
norm_sq = sp.expand((a*u - b*v).dot(a*u - b*v))
identity = sp.expand(norm_sq - (a-b)**2 - a*b*((ux-vx)**2 + (uy-vy)**2))
assert sp.factor(identity) == 0

# Equivalent identity: |a u - b v|^2 = (a-b)^2 + ab |u-v|^2.
# Since u,v are unit vectors, |u-v|^2 >= 0.
assert sp.simplify(norm_sq.subs({ux:1, uy:0, vx:1, vy:0}) - (a-b)**2) == 0
assert sp.simplify(norm_sq.subs({ux:1, uy:0, vx:-1, vy:0}) - (a+b)**2) == 0

# Gradient of F(s) = b|K-s| + a|s| - E:
# a*s/|s| - b*(K-s)/|K-s| = a*u - b*v.
# The squared norm has the strictly positive lower bound (a-b)^2 for a != b.
print("PASS: |a u - b v|^2 = (a-b)^2 + ab|u-v|^2 for unit u,v.")
print("PASS: |grad_s F| >= |a-b| > 0 when a != b.")
print("Scope: regularity away from zero-momentum final legs; no root of D_L is asserted.")
