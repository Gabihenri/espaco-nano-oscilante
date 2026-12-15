"""Etapa 127 — prova simbólica da identidade do vértice direito."""
import sympy as sp

# Signed collinear momenta k_i = kappa_i*n, frequencies a*kappa_i,
# and the three polarization vectors e_i=n.
a, Q, lam, c1, c2 = sp.symbols("a Q lam c1 c2", nonzero=True)
kappa = [Q, -lam*Q, -(1-lam)*Q]
eta = [sp.Integer(1)]*3

# For rank-one tensors, tr(A_i) tr(D_jk) and tr(A_i D_jk)
# both reduce to the same scalar.
terms_c1 = []
terms_c2 = []
for i in range(3):
    j, k = [r for r in range(3) if r != i]
    trA = 2*sp.I*kappa[i]*eta[i]
    scalar_D = 2*(a**2-1)*kappa[j]*kappa[k]*eta[j]*eta[k]
    trD = scalar_D
    trAD = trA*scalar_D
    terms_c1.append(2*trA*trD)
    terms_c2.append(2*trAD)

V = sp.expand(c1*sum(terms_c1) + c2*sum(terms_c2))
expected = 24*sp.I*(a**2-1)*(c1+c2)*lam*(1-lam)*Q**3
assert sp.simplify(V-expected) == 0

# Exact reference values.
sqrt3 = sp.sqrt(3)
a0, b0, P0, Q0 = 1/sqrt3, sp.Rational(4,5), sp.Integer(1), sp.Rational(7,10)
lam0 = sp.simplify((a0*(P0+Q0)-b0*(P0-Q0))/(Q0*(a0+b0)))
B0 = sp.simplify(24*(1-a0**2)*lam0*(1-lam0)*Q0**3)
B0_expected = -sp.Rational(2507036,13225) + sp.Rational(290976,2645)*sqrt3
assert sp.simplify(B0-B0_expected) == 0

print("Symbolic identity:")
print("V_R =", sp.factor(V))
print("B(0) exact =", B0)
print("B(0) decimal =", sp.N(B0, 40))
print("PASS: V_R = -i*24*(1-a^2)*lambda*(1-lambda)*Q^3*(c1+c2).")
print("Scope: collinear pole curve and the three longitudinal polarizations specified.")
