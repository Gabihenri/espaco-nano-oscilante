#!/usr/bin/env python3
"""Verificação simbólica de uma métrica conforme periódica em Minkowski.

Convenções: assinatura (-,+,+,+), coordenadas (t,x,y,z),
g_{mu nu}=exp(2 phi) eta_{mu nu}, phi=eps*cos(k*x).

O teste verifica o tensor de Einstein exato, sua divergência covariante
e a média por período das componentes covariantes em coordenadas fixas.
Essa última média é apenas diagnóstica; não é uma média tensorial covariante.
"""
import sympy as sp

t, x, y, z = sp.symbols("t x y z", real=True)
eps, k = sp.symbols("eps k", real=True, nonzero=True)
coords = (t, x, y, z)
phi = eps * sp.cos(k * x)
n = 4

eta = sp.diag(-1, 1, 1, 1)
metric = sp.exp(2 * phi) * eta
inverse = sp.simplify(metric.inv())

# Gamma^a_{bc}
Gamma = [[[sp.S.Zero for _ in range(n)] for _ in range(n)] for _ in range(n)]
for a in range(n):
    for b in range(n):
        for c in range(n):
            Gamma[a][b][c] = sp.simplify(
                sum(
                    inverse[a, d] * (
                        sp.diff(metric[d, c], coords[b])
                        + sp.diff(metric[d, b], coords[c])
                        - sp.diff(metric[b, c], coords[d])
                    ) / 2
                    for d in range(n)
                )
            )

# Ricci tensor: R_ab = d_c Gamma^c_ab - d_b Gamma^c_ac
#                  + Gamma^c_cd Gamma^d_ab - Gamma^c_bd Gamma^d_ac
ricci = sp.MutableDenseMatrix(n, n, lambda _i, _j: sp.S.Zero)
for a in range(n):
    for b in range(n):
        value = sp.S.Zero
        for c in range(n):
            value += sp.diff(Gamma[c][a][b], coords[c])
            value -= sp.diff(Gamma[c][a][c], coords[b])
            for d in range(n):
                value += Gamma[c][c][d] * Gamma[d][a][b]
                value -= Gamma[c][b][d] * Gamma[d][a][c]
        ricci[a, b] = sp.simplify(value)

ricci_scalar = sp.simplify(
    sum(inverse[a, b] * ricci[a, b] for a in range(n) for b in range(n))
)
einstein = sp.MutableDenseMatrix(
    n, n, lambda a, b: sp.simplify(ricci[a, b] - metric[a, b] * ricci_scalar / 2)
)

expected_diagonal = (
    eps * k**2 * (2 * sp.cos(k*x) - eps * sp.sin(k*x)**2),
    3 * eps**2 * k**2 * sp.sin(k*x)**2,
    eps * k**2 * (eps * sp.sin(k*x)**2 - 2 * sp.cos(k*x)),
    eps * k**2 * (eps * sp.sin(k*x)**2 - 2 * sp.cos(k*x)),
)
for i in range(n):
    for j in range(n):
        expected = expected_diagonal[i] if i == j else sp.S.Zero
        assert sp.simplify(einstein[i, j] - expected) == 0

# Contracted Bianchi identity: nabla_mu G^{mu nu}=0.
einstein_up = sp.MutableDenseMatrix(
    n, n,
    lambda i, j: sp.simplify(
        sum(inverse[i, a] * inverse[j, b] * einstein[a, b]
            for a in range(n) for b in range(n))
    )
)
for nu in range(n):
    divergence = sp.S.Zero
    for mu in range(n):
        divergence += sp.diff(einstein_up[mu, nu], coords[mu])
        for lam in range(n):
            divergence += Gamma[mu][mu][lam] * einstein_up[lam, nu]
            divergence += Gamma[nu][mu][lam] * einstein_up[mu, lam]
    assert sp.simplify(divergence) == 0

# Uniform coordinate average over one spatial period 2*pi/k.
theta = sp.symbols("theta", real=True)
averages = tuple(
    sp.simplify(
        sp.integrate(expr.subs(k*x, theta), (theta, 0, 2*sp.pi)) / (2*sp.pi)
    )
    for expr in expected_diagonal
)
expected_averages = (
    -eps**2*k**2/2,
    3*eps**2*k**2/2,
    eps**2*k**2/2,
    eps**2*k**2/2,
)
assert tuple(map(sp.simplify, averages)) == expected_averages

print("PASS: tensor de Einstein exato coincide com as quatro componentes esperadas.")
print("PASS: divergencia covariante nabla_mu G^{mu nu}=0.")
print("PASS: medias coordenadas por periodo calculadas exatamente.")
print("G_mu_nu diagonal =", expected_diagonal)
print("media coordenada diagonal =", averages)
print("AVISO: a media por coordenadas fixas nao define, por si so, tensor efetivo covariante.")
