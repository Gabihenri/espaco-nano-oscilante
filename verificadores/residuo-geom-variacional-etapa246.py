#!/usr/bin/env python3
"""Etapa 246: confronto simbólico completo do resíduo não direto em 90° e 45°."""
import sympy as sp
import unittest

rt2 = sp.sqrt(2)
a, kappa, H, phidot = sp.symbols("a kappa H phidot", nonzero=True, real=True)
ap, aq, cp, cq = sp.symbols("alpha_p alpha_q chi_p chi_q", real=True)
dap, daq, dcp, dcq = sp.symbols("dot_alpha_p dot_alpha_q dot_chi_p dot_chi_q", real=True)

def outer(x, y):
    return sp.Matrix(3, 3, lambda i, j: x[i] * y[j])

def contraction(e, M):
    return sp.simplify(sum(e[i, j] * M[i, j] for i in range(3) for j in range(3)))

def build_case(p_values, q_values):
    p, q = sp.Matrix(p_values), sp.Matrix(q_values)
    g = p + q
    u = sp.Matrix([-g[1], g[0], 0]) / sp.sqrt(g.dot(g))
    v = sp.Matrix([0, 0, 1])
    e = (outer(u, u) - outer(v, v)) / rt2
    eye = sp.eye(3)

    def E(x, chi, alpha):
        return outer(x, x) * chi - a**2 * H * alpha * eye

    def X(x, chi, alpha):
        return outer(x, x) * chi / a**2 - H * alpha * eye

    def lie_kernel(x, y, chix, chiy, alphay):
        Ex, Ey = E(x, chix, ap if x == p else aq), E(y, chiy, alphay)
        out = -(x.dot(y) / a**2) * chix * Ey
        for i in range(3):
            for j in range(3):
                out[i, j] += -y[j] * sum(y[l] * Ex[i, l] for l in range(3)) * chiy / a**2
                out[i, j] += -y[i] * sum(y[l] * Ex[l, j] for l in range(3)) * chiy / a**2
        return out

    def extrinsic_kernel(x, y, chix, chiy, alphax, alphay):
        Xx, Xy = X(x, chix, alphax), X(y, chiy, alphay)
        return 2 * Xx * Xy - sp.trace(Xx) * Xy + H * alphax * Xy

    def Rhat(s):
        R = sp.zeros(3, 3)
        for i in range(3):
            for j in range(3):
                first = sum(e[i, l] * (-s[l] * s[j]) / 2 for l in range(3))
                second = sum(
                    sp.I * (g[i] * e[m, j] + g[j] * e[m, i] - g[m] * e[i, j]) / 4
                    * (sp.I * s[m]) for m in range(3)
                )
                R[i, j] = sp.simplify((first + second) / a**2)
        return R

    ordered = [
        (p, q, cp, cq, ap, aq, ap, cq, cp, 2 * H * ap / (kappa * phidot)),
        (q, p, cq, cp, aq, ap, aq, cp, cq, 2 * H * aq / (kappa * phidot)),
    ]
    Ltot, Ktot = sp.zeros(3, 3), sp.zeros(3, 3)
    Ashift, Agrav, B = 0, 0, 0
    coefficient_table = []

    for x, y, chix, chiy, alphax, alphay, alpha_r, chi_s, chi_r, Qr in ordered:
        Ltot += lie_kernel(x, y, chix, chiy, alphay)
        Ktot += extrinsic_kernel(x, y, chix, chiy, alphax, alphay)

        # Variational channel labels r=-x, s=-y; r_i s_j = x_i y_j.
        Ashift += -a * phidot / 2 * contraction(e, outer(x, y)) * Qr * chi_s

        R = Rhat(-y)
        S0 = outer(-x, -x) / a**2
        g1 = sp.simplify(a**3 / (2 * kappa) * 4 * H * sp.trace(R))
        g2 = sp.simplify(a**3 / (2 * kappa) * (
            2 * sp.trace(S0 * R) - 2 * sp.trace(S0) * sp.trace(R)
        ))
        C = contraction(e, outer(-y, -y))
        b = -a * C / (4 * kappa)
        Agrav += g1 * alpha_r * chi_s + g2 * chi_r * chi_s
        B += b * alpha_r * chi_s
        coefficient_table.append((sp.simplify(g1), sp.simplify(g2), sp.simplify(b)))

    Sgeom = sp.simplify(2 / a**2 * contraction(e, Ltot + a**2 * Ktot))
    # Q_r = alpha_r / A_r, A_r = kappa*phidot/(2H).
    Ashift = sp.simplify(Ashift)

    # Total derivative: a_dot=H*a; comoving momenta and polarization are fixed.
    dotB = sp.diff(B, a) * H * a
    for variable, derivative in [(ap, dap), (aq, daq), (cp, dcp), (cq, dcq)]:
        dotB += sp.diff(B, variable) * derivative
    dotB = sp.simplify(dotB)

    Svar = sp.simplify(8 * kappa / a**3 * (Ashift + Agrav - dotB))
    Delta = sp.factor(Sgeom - Svar)
    P = ap * cq + aq * cp
    dotP = dap * cq + ap * dcq + daq * cp + aq * dcp
    return {
        "e": e, "Sgeom": Sgeom, "Ashift": Ashift, "Agrav": sp.factor(Agrav),
        "B": sp.factor(B), "dotB": sp.factor(dotB), "Svar": Svar,
        "Delta": Delta, "P": P, "dotP": dotP,
        "coefficients": coefficient_table,
    }

CASES = {
    "90": ([2, 0, 0], [0, 1, 0], sp.Rational(4, 5) / rt2),
    "45": ([2, 0, 0], [1, 1, 0], sp.Rational(2, 5) / rt2),
}

class Stage246Tests(unittest.TestCase):
    def test_full_residual_exactly_reduces_to_temporal_operator(self):
        for name, (p, q, _) in CASES.items():
            with self.subTest(configuration=name):
                z = build_case(p, q)
                expected_factor = 4 * rt2 / (5 * a**2) if name == "90" else 2 * rt2 / (5 * a**2)
                expected = expected_factor * (H * z["P"] - z["dotP"])
                self.assertEqual(sp.simplify(z["Delta"] - expected), 0)

    def test_90_degree_residual_is_twice_45_degree_residual(self):
        z90 = build_case(*CASES["90"][:2])
        z45 = build_case(*CASES["45"][:2])
        self.assertEqual(sp.simplify(z90["Delta"] - 2 * z45["Delta"]), 0)

    def test_static_chichi_and_shift_gravity_terms_cancel_in_residual(self):
        for name, (p, q, _) in CASES.items():
            with self.subTest(configuration=name):
                z = build_case(p, q)
                for variable in (ap, aq, cp, cq):
                    self.assertEqual(sp.simplify(sp.diff(z["Delta"], variable, 2)), 0)
                self.assertEqual(sp.simplify(sp.diff(z["Delta"], cp, cq)), 0)

    def test_ordered_gravitational_coefficients(self):
        expected = {
            "90": [
                (-2 * rt2 * H * a / (5 * kappa), -rt2 / (10 * a * kappa)),
                (-2 * rt2 * H * a / (5 * kappa), -2 * rt2 / (5 * a * kappa)),
            ],
            "45": [
                (-rt2 * H * a / (5 * kappa), -rt2 / (5 * a * kappa)),
                (-rt2 * H * a / (5 * kappa), -3 * rt2 / (10 * a * kappa)),
            ],
        }
        for name, (p, q, _) in CASES.items():
            z = build_case(p, q)
            for got, want in zip(z["coefficients"], expected[name]):
                self.assertEqual(sp.simplify(got[0] - want[0]), 0)
                self.assertEqual(sp.simplify(got[1] - want[1]), 0)

    def test_derivative_of_B_contains_all_four_slot_derivatives(self):
        z = build_case(*CASES["90"][:2])
        for derivative in (dap, daq, dcp, dcq):
            self.assertNotEqual(sp.diff(z["dotB"], derivative), 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
