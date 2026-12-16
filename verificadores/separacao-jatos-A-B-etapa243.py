#!/usr/bin/env python3
"""Etapa 243: separação dos espaços de jatos de A e dot(B)."""
import sympy as sp
import unittest

class Stage243Tests(unittest.TestCase):
    def setUp(self):
        self.a,self.kappa,self.phid,self.H=sp.symbols(
            "a kappa phidot H", nonzero=True)
        self.Om_p,self.Om_q=sp.symbols("Omega_p Omega_q")
        self.Qp,self.Qq=sp.symbols("Q_p Q_q")
        self.Dp,self.Dq=sp.symbols("dotQ_p dotQ_q")
        self.DDp,self.DDq=sp.symbols("ddotQ_p ddotQ_q")
        self.Ep=self.DDp+3*self.H*self.Dp+self.Om_p**2*self.Qp
        self.Eq=self.DDq+3*self.H*self.Dq+self.Om_q**2*self.Qq
        self.F=self.a**3*self.kappa*self.phid**2/(8*self.H**2)

    def test_90_degree_acceleration_coefficients(self):
        expr=sp.expand(-self.F*(self.Ep*self.Qq-self.Eq*self.Qp))
        self.assertEqual(expr.coeff(self.DDp*self.Qq),-self.F)
        self.assertEqual(expr.coeff(self.DDq*self.Qp),self.F)

    def test_45_degree_acceleration_coefficients(self):
        expr=sp.expand(-self.F*self.Ep*self.Qq)
        self.assertEqual(expr.coeff(self.DDp*self.Qq),-self.F)
        self.assertEqual(expr.coeff(self.DDq*self.Qp),0)

    def test_static_A_has_no_acceleration_jets(self):
        c00,c01,c10,c11=sp.symbols("C00 C01 C10 C11")
        deltaA=c00*self.Qp*self.Qq+c01*self.Qp*self.Dq+c10*self.Dp*self.Qq+c11*self.Dp*self.Dq
        self.assertFalse(deltaA.has(self.DDp))
        self.assertFalse(deltaA.has(self.DDq))
        self.assertEqual(sp.diff(deltaA,self.DDp),0)
        self.assertEqual(sp.diff(deltaA,self.DDq),0)

    def test_static_A_coefficients_remain_separate(self):
        C90=-sp.sqrt(2)*self.kappa**2*self.phid**2/(8*self.H**2)
        C45=-sp.sqrt(2)*self.kappa**2*self.phid**2/(16*self.H**2)
        self.assertEqual(sp.simplify(C45-C90/2),0)
        self.assertNotEqual(sp.simplify(C90),0)

    def test_90_and_45_have_distinct_jet_support(self):
        d90=sp.expand(-self.F*(self.Ep*self.Qq-self.Eq*self.Qp))
        d45=sp.expand(-self.F*self.Ep*self.Qq)
        self.assertNotEqual(sp.diff(d90,self.DDq),0)
        self.assertEqual(sp.diff(d45,self.DDq),0)

    def test_no_offshell_identity_from_EOM_terms(self):
        d90=sp.expand(-self.F*(self.Ep*self.Qq-self.Eq*self.Qp))
        # The expression is not identically zero on the unrestricted jet space.
        self.assertNotEqual(sp.simplify(d90),0)
        # It vanishes after imposing both mode equations, which is a separate operation.
        self.assertEqual(sp.simplify(d90.subs({self.DDp:-3*self.H*self.Dp-self.Om_p**2*self.Qp, self.DDq:-3*self.H*self.Dq-self.Om_q**2*self.Qq})),0)

if __name__=="__main__":
    unittest.main(verbosity=2)
