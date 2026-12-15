#!/usr/bin/env python3
"""Verificação simbólica do tensor de Einstein conforme dinâmico.

Métrica: g_munu = exp(2 phi) eta_munu, phi=eps*cos(omega*t)*cos(k*x).
Assinatura (-+++). Verifica G_munu pela fórmula conforme exata e
a igualdade entre G_nn e a restrição hamiltoniana ADM.
"""
import sympy as sp

t, x = sp.symbols("t x", real=True)
eps, omega, k = sp.symbols("eps omega k", real=True)
coords = (t, x, sp.Symbol("y", real=True), sp.Symbol("z", real=True))
eta = sp.diag(-1, 1, 1, 1)
phi = eps * sp.cos(omega*t) * sp.cos(k*x)
dphi = [sp.diff(phi, q) for q in coords]
ddphi = [[sp.diff(phi, coords[i], coords[j]) for j in range(4)] for i in range(4)]
box = -sp.diff(phi, t, 2) + sp.diff(phi, x, 2)
grad_sq = -sp.diff(phi, t)**2 + sp.diff(phi, x)**2

G = sp.MutableDenseMatrix(4, 4, lambda i, j: sp.simplify(
    -2*ddphi[i][j] + 2*dphi[i]*dphi[j]
    + eta[i, j]*(2*box + grad_sq)
))

expected_G00 = sp.simplify(
    3*sp.diff(phi, t)**2 - 2*sp.diff(phi, x, 2)
    - sp.diff(phi, x)**2
)
assert sp.simplify(G[0, 0] - expected_G00) == 0

# ADM Hamiltonian constraint: 16*pi*G_N*rho = 3R + K^2 - Kij K^ij.
three_R = sp.exp(-2*phi) * (
    -4*sp.diff(phi, x, 2) - 2*sp.diff(phi, x)**2
)
K_trace_sq = 9*sp.exp(-2*phi)*sp.diff(phi, t)**2
Kij_Kij = 3*sp.exp(-2*phi)*sp.diff(phi, t)**2
hamiltonian_rhs = sp.simplify(three_R + K_trace_sq - Kij_Kij)
normal_projection = sp.simplify(sp.exp(-2*phi)*G[0, 0])
assert sp.simplify(hamiltonian_rhs - 2*normal_projection) == 0

# Explicit substitution for the selected standing, space-time periodic profile.
expected_profile = sp.exp(-2*phi) * (
    3*eps**2*omega**2*sp.sin(omega*t)**2*sp.cos(k*x)**2
    + 2*eps*k**2*sp.cos(omega*t)*sp.cos(k*x)
    - eps**2*k**2*sp.cos(omega*t)**2*sp.sin(k*x)**2
)
assert sp.simplify(normal_projection - expected_profile) == 0

print("PASS: G_00 coincide com a forma conforme exata.")
print("PASS: projecao normal coincide com a restricao hamiltoniana ADM.")
print("PASS: perfil espaco-temporal periodico reproduz a expressao analitica.")
print("AVISO: fonte formal nao equivale a modelo material fisicamente validado.")
