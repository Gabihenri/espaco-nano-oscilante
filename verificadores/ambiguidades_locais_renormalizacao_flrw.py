#!/usr/bin/env python3
"""Finite local renormalization ambiguities on spatially flat FLRW.

Uses cosmic time for the same background a(eta)=eta**2, where
t=eta**3/3 and hence a(t)=(3t)**(2/3), H=2/(3t).

Convention:
H1_munu = 2 R R_munu - (1/2) g_munu R**2
          + 2 (g_munu Box - nabla_munu nabla_nu) R.
This convention has trace 6 Box R.
"""
import sympy as sp

t = sp.symbols("t", positive=True, real=True)
c0, c1, c2, m = sp.symbols("c0 c1 c2 m", real=True)
H = sp.Rational(2, 3) / t
R = sp.Rational(4, 3) / t**2
Rdot = sp.diff(R, t)
Rddot = sp.diff(Rdot, t)
R00 = -3 * (sp.diff(H, t) + H**2)
Rsp_over_gsp = sp.diff(H, t) + 3 * H**2
boxR = -Rddot - 3 * H * Rdot

# Components of H^(1)_mu_nu in the comoving orthonormal frame.
# For a homogeneous scalar: nabla_0 nabla_0 R = Rddot,
# nabla_i nabla_j R / g_ij = -H Rdot.
H1_00 = sp.simplify(
    2 * R * R00 + sp.Rational(1, 2) * R**2 + 2 * (-1 * boxR - Rddot)
)
H1p = sp.simplify(
    2 * R * Rsp_over_gsp - sp.Rational(1, 2) * R**2
    + 2 * (boxR + H * Rdot)
)

# Local shifts: c0 m^4 g_munu + c1 m^2 G_munu + c2 H1_munu.
rho0, p0 = -c0 * m**4, c0 * m**4
rho1 = c1 * m**2 * 3 * H**2
p1 = c1 * m**2 * (-(2 * sp.diff(H, t) + 3 * H**2))
rho2, p2 = c2 * H1_00, c2 * H1p
rho = sp.simplify(rho0 + rho1 + rho2)
pressure = sp.simplify(p0 + p1 + p2)
continuity = sp.simplify(sp.diff(rho, t) + 3 * H * (rho + pressure))

# Check H^(1) trace and conservation independently.
h1_continuity = sp.simplify(
    sp.diff(H1_00, t) + 3 * H * (H1_00 + H1p)
)
h1_trace = sp.simplify(-H1_00 + 3 * H1p - 6 * boxR)

print("Background: a(eta)=eta^2, t=eta^3/3, H=2/(3t), R=4/(3t^2)")
print(f"R00={sp.simplify(R00)}, Rii/gii={sp.simplify(Rsp_over_gsp)}")
print(f"Box R={sp.simplify(boxR)}")
print(f"H1_00={H1_00}, H1_ii/gii={H1p}")
print(f"H1 conservation residual={h1_continuity}")
print(f"H1 trace-minus-6BoxR={h1_trace}")
print(f"Total ambiguity delta rho={sp.collect(rho, t)}")
print(f"Total ambiguity delta p={sp.collect(pressure, t)}")
print(f"Total conservation residual={continuity}")

assert H1_00 == -8 / t**4
assert H1p == -8 / t**4
assert h1_continuity == 0
assert h1_trace == 0
assert continuity == 0

# Numerical spot checks at the time corresponding to eta=1.2.
eta_star = sp.Rational(6, 5)
t_star = eta_star**3 / 3
subs = {t: t_star, m: 1}
print(f"eta*=1.2 corresponds to cosmic time t*={t_star}")
for coeffs in ({c0: 1, c1: 0, c2: 0},
               {c0: 0, c1: 1, c2: 0},
               {c0: 0, c1: 0, c2: 1},
               {c0: 1, c1: 1, c2: 1}):
    values = {
        "delta_rho": sp.N(rho.subs(subs).subs(coeffs), 12),
        "delta_p": sp.N(pressure.subs(subs).subs(coeffs), 12),
    }
    print(f"coefficients={coeffs}: {values}")

print("PASS: local tensors, trace identity, and covariant conservation.")
print("LIMIT: conventional four-dimensional local ambiguity basis;")
print("       no renormalization conditions or semiclassical backreaction chosen.")
