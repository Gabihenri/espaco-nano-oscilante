#!/usr/bin/env python3
"""Etapa 208: controles algébricos da síntese parcial da fonte ADM."""
import unittest
import numpy as np

def projector(k):
    k=np.asarray(k,float)
    nrm=np.linalg.norm(k)
    if nrm==0: raise ValueError("modo homogêneo")
    n=k/nrm; P=np.eye(3)-np.outer(n,n)
    return .5*(np.einsum("il,jm->ijlm",P,P)+np.einsum("im,jl->ijlm",P,P)-np.einsum("ij,lm->ijlm",P,P))

def tt(A,k):
    return np.einsum("ijlm,lm->ij",projector(k),A)

class ADMPartialSynthesis(unittest.TestCase):
    def setUp(self):
        self.k=np.array([2.,1.,-1.])
        self.P=projector(self.k)

    def test_projector_idempotent(self):
        np.testing.assert_allclose(np.einsum("ijab,abkl->ijkl",self.P,self.P),self.P,atol=1e-12)

    def test_scalar_hessian_blocks_zero(self):
        np.testing.assert_allclose(tt(np.outer(self.k,self.k),self.k),0.,atol=1e-12)

    def test_isotropic_matter_piece_zero(self):
        np.testing.assert_allclose(tt(2.7*np.eye(3),self.k),0.,atol=1e-12)

    def test_source_sum_symmetric_transverse_tracefree(self):
        rng=np.random.default_rng(208)
        raw=[rng.normal(size=(3,3)) for _ in range(3)]
        source=sum((x+x.T)/2 for x in raw)
        out=tt(source,self.k)
        np.testing.assert_allclose(out,out.T,atol=1e-12)
        np.testing.assert_allclose(out@self.k,0.,atol=1e-12)
        self.assertAlmostEqual(np.trace(out),0.,places=12)

    def test_zero_mode_requires_separate_treatment(self):
        with self.assertRaises(ValueError): projector((0,0,0))

if __name__=="__main__": unittest.main(verbosity=2)
