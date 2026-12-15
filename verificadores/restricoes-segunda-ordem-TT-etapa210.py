#!/usr/bin/env python3
"""Identidades TT que eliminam lapse/shift de segunda ordem — Etapa 210."""
import unittest
import numpy as np

def projector(k):
    k=np.asarray(k,dtype=float)
    nrm=np.linalg.norm(k)
    if nrm == 0:
        raise ValueError("k=0 requer tratamento separado")
    n=k/nrm
    P=np.eye(3)-np.outer(n,n)
    return .5*(np.einsum("il,jm->ijlm",P,P)
               +np.einsum("im,jl->ijlm",P,P)
               -np.einsum("ij,lm->ijlm",P,P))

def tt(A,k):
    return np.einsum("ijlm,lm->ij",projector(k),A)

class SecondOrderConstraintsTT(unittest.TestCase):
    def setUp(self):
        self.k=np.array([2.0,-3.0,1.5])
        self.rng=np.random.default_rng(210)

    def test_scalar_hessian_is_tt_null(self):
        np.testing.assert_allclose(tt(np.outer(self.k,self.k),self.k),0.,atol=1e-12)

    def test_symmetrized_gradient_of_arbitrary_vector_is_tt_null(self):
        v=self.rng.normal(size=3)
        A=np.outer(self.k,v)+np.outer(v,self.k)
        np.testing.assert_allclose(tt(A,self.k),0.,atol=1e-12)

    def test_transverse_shift_is_also_tt_null(self):
        v=self.rng.normal(size=3)
        v=v-self.k*np.dot(v,self.k)/np.dot(self.k,self.k)
        self.assertAlmostEqual(float(np.dot(v,self.k)),0.,places=12)
        A=np.outer(self.k,v)+np.outer(v,self.k)
        np.testing.assert_allclose(tt(A,self.k),0.,atol=1e-12)

    def test_isotropic_second_order_terms_are_tt_null(self):
        for c in (-3.2,0.,1.7):
            np.testing.assert_allclose(tt(c*np.eye(3),self.k),0.,atol=1e-12)

    def test_projected_output_is_tt(self):
        A=self.rng.normal(size=(3,3))
        A=(A+A.T)/2
        T=tt(A,self.k)
        np.testing.assert_allclose(T,T.T,atol=1e-12)
        np.testing.assert_allclose(T@self.k,0.,atol=1e-12)
        self.assertAlmostEqual(float(np.trace(T)),0.,places=12)

    def test_zero_mode_rejected(self):
        with self.assertRaises(ValueError):
            projector((0.,0.,0.))

if __name__=="__main__":
    unittest.main(verbosity=2)
