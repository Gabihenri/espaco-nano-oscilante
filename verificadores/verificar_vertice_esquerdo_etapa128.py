"""Etapa 128 — redução simbólica do vértice esquerdo."""
import sympy as sp

I = sp.I
P,Q,a,b,lam,x,y,R,c1,c2 = sp.symbols(
    "P Q a b lam x y R c1 c2", nonzero=True, real=True
)
def dot(u,v):
    return (u.T*v)[0]
def outer(u,v):
    return u*v.T

# All momenta enter the left cubic vertex. Polarizations follow the
# conventions fixed in Etapas 122–127.
k1 = sp.Matrix([-P,0])
k2 = sp.Matrix([P-(1-lam)*Q*x, -(1-lam)*Q*y])
k3 = sp.Matrix([(1-lam)*Q*x, (1-lam)*Q*y])
e1 = sp.Matrix([-1,0])
e2 = sp.Matrix([(1-lam)*Q*y/R, (P-(1-lam)*Q*x)/R])
e3 = sp.Matrix([x,y])
ks, es = [k1,k2,k3], [e1,e2,e3]
ws = [a*P, -b*R, a*(1-lam)*Q]

V = 0
for i in range(3):
    j,k = [n for n in range(3) if n != i]
    Ai = I*(outer(ks[i],es[i])+outer(es[i],ks[i]))
    Djk = (ws[j]*ws[k]-dot(ks[j],ks[k])) * (
        outer(es[j],es[k])+outer(es[k],es[j])
    )
    V += 2*c1*sp.trace(Ai)*sp.trace(Djk) + 2*c2*sp.trace(Ai*Djk)

# Reduce y^2 using the unit-circle identity, then impose the on-shell
# relation b*R = a*(P+Q-lam*Q).
V = sp.cancel(V.subs(y**2,1-x**2))
V = sp.factor(V.subs(R,a*(P+Q-lam*Q)/b))
expected = -4*I*P*Q*b*y*(lam-1)*(P+Q*lam-Q)/a * (
    -2*a**2*c1 + 2*a**2*c2*x - a**2*c2
    -2*c1*x - 3*c2*x
)
assert sp.simplify(V-expected) == 0

# Special sound-speed relation a^2=1/3.
V_a = sp.factor(V.subs(a**2,sp.Rational(1,3)))
expected_a = 4*I*P*Q*b*y*(lam-1)*(P+Q*lam-Q)/(3*a) * (
    (6*x+2)*c1+(7*x+1)*c2
)
assert sp.simplify(V_a-expected_a) == 0

# EFT cancellation line c2=-c1.
V_special = sp.factor(V_a.subs(c2,-c1))
expected_special = (
    4*I*P*Q*b*c1*y*(1-x)*(lam-1)*(P+Q*lam-Q)/(3*a)
)
assert sp.simplify(V_special-expected_special) == 0

# Exact reference coefficient of delta^3.
sqrt3 = sp.sqrt(3)
a0,b0,P0,Q0 = 1/sqrt3,sp.Rational(4,5),sp.Integer(1),sp.Rational(7,10)
lam0 = sp.simplify((a0*(P0+Q0)-b0*(P0-Q0))/(Q0*(a0+b0)))
cubic = sp.simplify(
    2*I*P0*Q0*b0/(3*a0)*(lam0-1)*(P0+Q0*lam0-Q0)
)
expected_cubic = -I*sp.Float(
    "0.12518782713848707719529014671745784431838246281263638",80
)
assert sp.N(sp.Abs(cubic-expected_cubic),60) < sp.Float("1e-45",60)

print("General on-shell V_L =", sp.factor(expected))
print("For a^2=1/3: V_L =", sp.factor(expected_a))
print("For c2=-c1: V_L =", sp.factor(expected_special))
print("lambda(0) exact =",lam0)
print("Cubic coefficient (c1=1) =",sp.N(cubic,45))
print("PASS: exact symbolic reduction and reference coefficient.")
