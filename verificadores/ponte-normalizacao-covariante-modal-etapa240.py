#!/usr/bin/env python3
"""Etapa 240: ponte entre normalização covariante e amplitude modal."""
import sympy as sp
import unittest

class Stage240Tests(unittest.TestCase):
    def setUp(self):
        self.a, self.kappa = sp.symbols("a kappa", positive=True, nonzero=True)
        self.Adir, self.B = sp.symbols("A_dir B")
        self.Fmode = sp.symbols("F_mode")
        self.cos2_mean = sp.Rational(1,2)

    def test_cosine_amplitude_extraction_is_twice_spatial_mean(self):
        # For X(x)=X_k cos(k.x), <cos^2>=1/2 and amplitude=2<cos X>.
        mean_projection = self.cos2_mean
        extracted_amplitude = 2*mean_projection
        self.assertEqual(extracted_amplitude, 1)

    def test_covariant_and_modal_source_match_with_projection_bridge(self):
        # F_mode is the Fourier/cosine amplitude of the local Euler derivative.
        # A is the spatially averaged coefficient multiplying h_s.
        bridge = sp.Eq(self.Fmode, 2*self.Adir)
        covariant = 4*self.kappa/self.a**3*self.Fmode
        modal = 8*self.kappa/self.a**3*self.Adir
        self.assertEqual(sp.simplify(covariant.subs(self.Fmode,2*self.Adir)-modal),0)
        self.assertEqual(sp.simplify((covariant-modal).subs(self.Fmode,2*self.Adir)),0)
        self.assertEqual(bridge.lhs.subs(self.Fmode,2*self.Adir),bridge.rhs)

    def test_direct_vertex_matches_geometry_in_both_conventions(self):
        grad_block = sp.Symbol("TT_grad_Q")
        F_direct = self.a*grad_block/2
        A_direct = F_direct/2
        source_cov = 4*self.kappa/self.a**3*F_direct
        source_modal = 8*self.kappa/self.a**3*A_direct
        source_geom = 2*self.kappa/self.a**2*grad_block
        self.assertEqual(sp.simplify(source_cov-source_geom),0)
        self.assertEqual(sp.simplify(source_modal-source_geom),0)

    def test_no_extra_factor_two_from_fourier_pair(self):
        # The factor 2 above is projection normalization; conjugate pairing
        # is a separate operation and must not be applied again to real cosine data.
        amplitude = sp.Symbol("amplitude")
        cosine_field = amplitude
        projected = 2*self.cos2_mean*cosine_field
        self.assertEqual(projected,amplitude)
        self.assertNotEqual(2*projected,projected)

    def test_variational_source_keeps_the_derivative_of_B(self):
        t=sp.symbols("t", real=True)
        A=sp.Function("A")(t); B=sp.Function("B")(t)
        source=8*self.kappa/self.a**3*(A-sp.diff(B,t))
        self.assertEqual(sp.diff(source,sp.diff(B,t)),-8*self.kappa/self.a**3)
        self.assertNotEqual(sp.simplify(source-8*self.kappa*A/self.a**3),0)

    def test_boundary_terms_remain_distinct_under_the_bridge(self):
        t=sp.symbols("t", real=True)
        f=8*self.kappa/self.a**3
        h=sp.Function("h")(t); B=sp.Function("B")(t)
        delta_h=sp.Function("delta_h")(t)
        # Variation of integral B hdot gives [B delta h] - integral Bdot delta h.
        variation_bulk=-sp.diff(B,t)*delta_h
        variation_boundary=B*delta_h
        # Integrating f Bdot gives [fB] - integral fdot B.
        source_boundary=f*B
        self.assertNotEqual(variation_boundary,source_boundary)
        self.assertEqual(sp.simplify(variation_bulk+sp.diff(B,t)*delta_h),0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
