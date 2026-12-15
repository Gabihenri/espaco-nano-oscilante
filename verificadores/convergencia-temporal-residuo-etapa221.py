#!/usr/bin/env python3
"""Etapa 221: convergência temporal independente do resíduo ADM-ação."""
import runpy
import unittest
import numpy as np

S = runpy.run_path("verificadores/residuo-EOM-restricoes-etapa220.py")
source_comparison = S["source_comparison"]
B_and_Bdot = S["B_and_Bdot"]
scalar_mode = S["scalar_mode"]
pol = S["pol"]

CASES = (
    ("90deg", np.array([2., 0., 0.]), np.array([0., 1., 0.])),
    ("45deg", np.array([2., 0., 0.]), np.array([1., 1., 0.])),
)
STEPS = (0.02, 0.01, 0.005)

def evaluate(label, p, q):
    rows = []
    for dt in STEPS:
        r = source_comparison(p, q, dt)
        rows.append((dt, r))
        print(label, "dt", dt, r)
    return rows

class Stage221Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = [(label, evaluate(label, p, q)) for label, p, q in CASES]

    def test_residual_survives_refinement(self):
        for label, rows in self.results:
            values = [r["relative_residual"] for _, r in rows]
            self.assertTrue(np.all(np.isfinite(values)))
            self.assertGreater(values[-1], 1e-3)
            self.assertLess(values[-1], 2e-2)

    def test_refined_grid_is_stable(self):
        for label, rows in self.results:
            coarse = rows[0][1]["relative_residual"]
            medium = rows[1][1]["relative_residual"]
            fine = rows[2][1]["relative_residual"]
            # Tolerance is deliberately conservative: this is a stability
            # check, not a claim of a measured asymptotic convergence order.
            self.assertLess(abs(fine - medium), 2e-3)
            self.assertLess(abs(fine - coarse), 3e-3)

    def test_maximum_time_is_inside_common_interval(self):
        for label, rows in self.results:
            for dt, r in rows:
                self.assertGreaterEqual(r["time_of_max"], -3.0)
                self.assertLessEqual(r["time_of_max"], 3.0)
                self.assertTrue(np.isfinite(r["absolute_residual"]))

    def test_temporal_boundary_coefficient_is_reported_not_discarded(self):
        p = np.array([2., 0., 0.])
        q = np.array([0., 1., 0.])
        sp = scalar_mode(float(np.linalg.norm(p)))
        sq = scalar_mode(float(np.linalg.norm(q)))
        e = pol(p + q)
        left = B_and_Bdot(-3.0, p, q, sp, sq, e)[0]
        right = B_and_Bdot(3.0, p, q, sp, sq, e)[0]
        print("boundary B(-3), B(3):", left, right)
        self.assertTrue(np.isfinite(left))
        self.assertTrue(np.isfinite(right))
        self.assertGreater(abs(left) + abs(right), 0.0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
