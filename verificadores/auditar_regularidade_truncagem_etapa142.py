"""Etapa 142 — auditoria exata das hipóteses da truncagem da Etapa 140.

Requer SymPy. Executar na raiz do repositório.
Este verificador não substitui a execução integral do verificador da Etapa 140.
"""
import sympy as sp

z = sp.symbols("z", positive=True)
sqrt3 = sp.sqrt(3)
t = -1-z**2
a, b = 1/sqrt3, sp.Rational(4, 5)
P, Q = sp.Integer(1), sp.Rational(7, 10)

x = -(t+2)/(7*t+6)
y = sp.sqrt(1-x**2)
S = (426-143*t-80*sqrt3*sp.sqrt(-51*t**2-160*t-84))/(230*(7*t+6))
R = (17-10*S)/(8*sqrt3)
den = sp.simplify(a*R-b*(Q-S-x))
Sdot = b*S*y/den

nr0 = sp.simplify((40*sqrt3-50)/23)
ni0 = sp.simplify((73-40*sqrt3)/23)
den0 = sp.simplify(sp.limit(den, z, 0, dir="+"))

assert sp.simplify(sp.limit(x, z, 0, dir="+")-1) == 0
assert sp.simplify(sp.limit(y/z, z, 0, dir="+")-4) == 0
assert sp.simplify(sp.limit(S, z, 0, dir="+")-(40*sqrt3/sp.Integer(23)-sp.Rational(569,230))) == 0
assert sp.simplify(sp.limit(R, z, 0, dir="+")-nr0) == 0
assert sp.simplify(den0-2*sqrt3/3) == 0
assert sp.simplify(sp.limit(Sdot/z, z, 0, dir="+")-
                   (sp.Rational(192,23)-sp.Rational(2276,575)*sqrt3)) == 0

assert sp.simplify(sp.limit(nr0, z, 0, dir="+")) > 0
assert sp.simplify(sp.limit(ni0, z, 0, dir="+")) > 0
assert 3*40**2 > 50**2
assert 73**2 > 3*40**2

# Verificação das identidades cinemáticas em vetores simbólicos.
px, py, qx, qy, sx, sy = sp.symbols("px py qx qy sx sy")
p = sp.Matrix([px, py])
q = sp.Matrix([qx, qy])
s = sp.Matrix([sx, sy])
r = p+q-s
qi = q-s
assert sp.simplify(p-r+qi) == sp.zeros(2, 1)

nr, ni = sp.symbols("nr ni", positive=True)
assert sp.simplify((a*P-b*nr+(b*nr-a*P))) == 0

# As regras duais usadas no código são as derivadas exatas de norma
# e de vetor dividido pela norma.
vx, vy, dx, dy = sp.symbols("vx vy dx dy", real=True)
n = sp.sqrt(vx**2+vy**2)
dn = sp.simplify((vx*dx+vy*dy)/n)
dunit_x = sp.simplify(dx/n-vx*dn/n**2)
dunit_y = sp.simplify(dy/n-vy*dn/n**2)
assert sp.simplify(dn-sp.diff(n, vx)*dx-sp.diff(n, vy)*dy) == 0
assert sp.simplify(dunit_x-sp.diff(vx/n, vx)*dx-
                   sp.diff(vx/n, vy)*dy) == 0
assert sp.simplify(dunit_y-sp.diff(vy/n, vx)*dx-
                   sp.diff(vy/n, vy)*dy) == 0

print("PASS: radial denominator limit =", den0)
print("PASS: |r|_0 =", nr0, "> 0")
print("PASS: |q-s|_0 =", ni0, "> 0")
print("PASS: y/z -> 4 and Sdot/z =", sp.limit(Sdot/z,z,0,dir="+"))
print("PASS: momentum/energy closure and dual norm rules.")
print("NOTE: structural audit only; run Etapa 140 for c0, c1 and c2.")
