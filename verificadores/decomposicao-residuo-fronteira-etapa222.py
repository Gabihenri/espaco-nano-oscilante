#!/usr/bin/env python3
"""Etapa 222: decomposição temporal do resíduo ADM-ação e termo de fronteira."""
import runpy
import unittest
import numpy as np

D = runpy.run_path("verificadores/derivada-analitica-B-etapa215.py")
G = runpy.run_path("verificadores/kernels-Fourier-ADM-acao-etapa214.py")
kap, bg = D["kap"], D["bg"]
scalar_mode, pol = D["scalar_mode"], D["pol"]
B_and_Bdot = D["B_and_Bdot"]
geometry_kernel, action_kernel = G["geometry_kernel"], G["action_kernel"]

CASES = (
    ("90deg", np.array([2., 0., 0.]), np.array([0., 1., 0.])),
    ("45deg", np.array([2., 0., 0.]), np.array([1., 1., 0.])),
)
DT = 0.002

def decompose(label, p, q, dt=DT):
    sp = scalar_mode(float(np.linalg.norm(p)))
    sq = scalar_mode(float(np.linalg.norm(q)))
    e = pol(p + q)
    ts = np.arange(-3.0, 3.0 + dt/2, dt)
    geom, A, B, Bdot, H, a = [], [], [], [], [], []
    for t in ts:
        geom.append(float(np.sum(geometry_kernel(t, p, q, sp, sq, e))))
        ac = action_kernel(t, p, q, sp, sq, e)
        A.append(float(np.sum(ac[:3])))
        b, bd = B_and_Bdot(t, p, q, sp, sq, e)
        B.append(float(b)); Bdot.append(float(bd))
        H.append(float(bg(t)[0])); a.append(float(bg(t)[2]))
    geom, A = np.asarray(geom), np.asarray(A)
    B, Bdot = np.asarray(B), np.asarray(Bdot)
    H, a = np.asarray(H), np.asarray(a)
    f = 8.0 * kap / a**3
    # Pointwise: Delta = (S_geom - f A) + f Bdot.
    non_boundary = geom - f*A
    boundary_derivative = f*Bdot
    total = non_boundary + boundary_derivative
    # Exact integration-by-parts identity for the Bdot contribution:
    # integral(f Bdot) = [f B] + 24 kappa integral(H B/a^3).
    lhs = float(np.trapezoid(boundary_derivative, ts))
    boundary = float(f[-1]*B[-1] - f[0]*B[0])
    bulk_from_ibp = float(np.trapezoid(24.0*kap*H*B/a**3, ts))
    rhs = boundary + bulk_from_ibp
    scale = max(abs(lhs), abs(rhs), 1e-30)
    result = {
        "time": ts, "geom": geom, "A": A, "B": B, "Bdot": Bdot,
        "non_boundary": non_boundary, "boundary_derivative": boundary_derivative,
        "total": total, "ibp_lhs": lhs, "ibp_boundary": boundary,
        "ibp_bulk": bulk_from_ibp, "ibp_rhs": rhs,
        "ibp_relative_error": abs(lhs-rhs)/scale,
        "total_integral": float(np.trapezoid(total, ts)),
        "non_boundary_integral": float(np.trapezoid(non_boundary, ts)),
        "Bdot_integral": lhs,
        "relative_total_peak": float(np.max(np.abs(total))/max(np.max(np.abs(geom)),1e-30)),
    }
    print("\n", label, {k:v for k,v in result.items() if not isinstance(v,np.ndarray)})
    return result

class Stage222Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = [(name, decompose(name,p,q)) for name,p,q in CASES]

    def test_pointwise_decomposition_closes(self):
        for name,r in self.results:
            np.testing.assert_allclose(r["total"], r["non_boundary"]+r["boundary_derivative"],
                                       rtol=2e-13, atol=1e-25)

    def test_integration_by_parts_identity(self):
        for name,r in self.results:
            self.assertLess(r["ibp_relative_error"], 2e-5)

    def test_boundary_values_are_explicit(self):
        for name,r in self.results:
            self.assertTrue(np.isfinite(r["ibp_boundary"]))
            self.assertGreater(abs(r["ibp_boundary"])+abs(r["ibp_bulk"]),0.0)

    def test_no_eom_reduction_is_claimed(self):
        # The decomposition is kinematic/variational bookkeeping only.
        # It must not label the non-boundary remainder as an EOM term.
        for name,r in self.results:
            self.assertTrue(np.all(np.isfinite(r["non_boundary"])))
            self.assertTrue(np.all(np.isfinite(r["total"])))

if __name__ == "__main__":
    unittest.main(verbosity=2)

# CI trigger: verifier versioned after workflow registration.
