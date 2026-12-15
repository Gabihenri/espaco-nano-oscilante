"""Etapa 118 — zeros e ordem de anulacao de D_L na cinematica nao-COM."""
import sympy as sp

a, b, P, Q = sp.symbols("a b P Q", positive=True, real=True)
y, c = sp.symbols("y c", real=True)
t0 = sp.simplify((a*(P+Q) - b*(P-Q))/(a+b))
R0 = sp.simplify(P-Q+t0)

# Explicit non-COM collinear on-shell point:
# p=(-P,0), q=(Q,0), s=(t0,0), r=(-(P-Q+t0),0).
assert sp.simplify(b*R0 + a*t0 - a*(P+Q)) == 0
assert sp.simplify(R0 - 2*a*P/(a+b)) == 0

# On-shell energy conservation implies b|r|-aP = a(Q-|s|).
# Thus D_L = a^2[(Q-|s|)^2-|q-s|^2] = 2a^2 Q(t-|s|)
# for q=(Q,0), s=(t,y).
T = sp.symbols("T", positive=True, real=True)
t_y = T + c*y**2  # implicit-function symmetry gives t'(0)=0
s_norm = sp.sqrt(t_y**2 + y**2)
D_local = sp.simplify(a**2*((Q-s_norm)**2 - ((Q-t_y)**2+y**2)))
assert sp.simplify(D_local - 2*a**2*Q*(t_y-s_norm)) == 0
leading = sp.simplify(sp.limit(D_local/y**2, y, 0))
assert sp.simplify(leading + a**2*Q/T) == 0

# A concrete admissible non-COM instance.
aval = 1/sp.sqrt(3)
bval = sp.Rational(4,5)
Pval = sp.Integer(1)
Qval = sp.Rational(7,10)
tval = sp.simplify(t0.subs({a:aval,b:bval,P:Pval,Q:Qval}))
Rval = sp.simplify(R0.subs({a:aval,b:bval,P:Pval,Q:Qval}))
assert tval.is_positive
assert Rval.is_positive
assert Pval != Qval  # total momentum K=(Q-P,0) is nonzero

numeric_t = sp.N(tval, 15)
numeric_R = sp.N(Rval, 15)
numeric_coeff = sp.N((-aval**2*Qval/tval), 15)

print("PASS: exact on-shell collinear non-COM solution.")
print("PASS: on-shell identity D_L = -2 a^2 (|q||s| - q.s) <= 0.")
print("PASS: transverse local coordinate y gives D_L = -(a^2 Q/t0)y^2 + O(y^4).")
print(f"Example: t0={numeric_t}, |r|={numeric_R}, K_x={Qval-Pval}.")
print(f"Quadratic coefficient in y: {numeric_coeff}.")
print("Scope: one explicit non-COM branch and the exact channel identity; no numerator cancellation test.")
