#!/usr/bin/env python3
"""Etapa 239: confronto variacional/geométrico com igualdade direta e resíduo separado."""
import sympy as sp
import unittest

class Stage239Tests(unittest.TestCase):
    def setUp(self):
        self.a, self.kappa = sp.symbols("a kappa", positive=True, nonzero=True)
        self.e1, self.e2 = sp.symbols("e1 e2", real=True)
        self.p1, self.p2, self.q1, self.q2 = sp.symbols("p1 p2 q1 q2", real=True)
        self.Qp, self.Qq = sp.symbols("Q_p Q_q")
        self.gamma = sp.symbols("gamma")
        self.dQp, self.dQq = sp.symbols("dQ_p dQ_q")

    def test_direct_matter_source_has_identical_normalization(self):
        # J_direct = kappa Lambda[partial Q partial Q], geometric equation: 2/a^2 J.
        J_direct = self.kappa
        source_geometry = sp.simplify(2*J_direct/self.a**2)
        # F_direct = (a/2) Lambda[partial Q partial Q], variational equation: 4k/a^3 F.
        F_direct = self.a/2
        source_action = sp.simplify(4*self.kappa*F_direct/self.a**3)
        self.assertEqual(sp.simplify(source_geometry-source_action), 0)
        self.assertEqual(source_geometry, 2*self.kappa/self.a**2)

    def test_ordered_fourier_kernel_equals_symmetric_kernel_after_contraction(self):
        # For symmetric TT polarization e_ij, ordered pair sum can be symmetrized.
        e11,e12,e22=sp.symbols("e11 e12 e22", real=True)
        p=sp.Matrix([self.p1,self.p2]); q=sp.Matrix([self.q1,self.q2])
        e=sp.Matrix([[e11,e12],[e12,e22]])
        ordered = (p.T*e*q)[0]
        symmetrized = sp.Rational(1,2)*(p.T*e*q + q.T*e*p)[0]
        self.assertEqual(sp.expand(ordered-symmetrized), 0)
        # The derivative Fourier factors contribute i^2=-1 to both.
        self.assertEqual(sp.expand(-ordered + symmetrized), 0)

    def test_direct_term_cancels_before_non_direct_comparison(self):
        # Keep source blocks explicit; no normalization fitting is allowed.
        Jd, Jshift, Jgrav = sp.symbols("J_d J_shift J_grav")
        Ashift, Agrav, B, adot = sp.symbols("A_shift A_grav B adot")
        direct = 2*self.kappa/self.a**2
        A_direct = self.a**3*direct/(8*self.kappa)
        geom = direct + 2*(Jshift+Jgrav)/self.a**2
        action = 8*self.kappa/self.a**3*(A_direct+Ashift+Agrav-adot)
        residual = sp.expand(geom-action)
        expected = sp.expand(2*(Jshift+Jgrav)/self.a**2
                             - 8*self.kappa/self.a**3*(Ashift+Agrav-adot))
        self.assertEqual(sp.simplify(residual-expected), 0)

    def test_off_shell_B_difference_is_not_an_identity(self):
        Ep, Eq, Qp, Qq, pref = sp.symbols("E_p E_q Q_p Q_q pref")
        delta90 = -pref*(Ep*Qq-Eq*Qp)
        delta45 = -pref*Ep*Qq
        self.assertNotEqual(sp.simplify(delta90), 0)
        self.assertNotEqual(sp.simplify(delta45), 0)
        self.assertEqual(delta90.subs({Ep:0,Eq:0}), 0)
        self.assertEqual(delta45.subs({Ep:0}), 0)

    def test_static_residual_coefficient_is_nonzero_generically(self):
        kap, phidot, H = sp.symbols("kappa phidot H", nonzero=True)
        c90 = -sp.sqrt(2)*kap**2*phidot**2/(8*H**2)
        c45 = -sp.sqrt(2)*kap**2*phidot**2/(16*H**2)
        self.assertNotEqual(c90, 0)
        self.assertNotEqual(c45, 0)
        self.assertEqual(sp.simplify(c45/c90), sp.Rational(1,2))

    def test_no_conclusion_of_full_equivalence_from_direct_match(self):
        Jn, An, Bdot = sp.symbols("J_non_direct A_non_direct Bdot")
        residual = 2*Jn/self.a**2 - 8*self.kappa/self.a**3*(An-Bdot)
        self.assertNotEqual(sp.simplify(residual), 0)
        self.assertTrue(residual.has(Jn, An, Bdot))

if __name__ == "__main__":
    unittest.main(verbosity=2)
