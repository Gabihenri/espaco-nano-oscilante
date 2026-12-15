#!/usr/bin/env python3
"""Etapa 202: controles geométricos independentes para projeção TT."""
import unittest
import numpy as np

def projector_tt(k):
    k=np.asarray(k,dtype=float)
    norm=np.linalg.norm(k)
    if norm==0:
        raise ValueError("O modo homogêneo não possui projetor TT definido.")
    n=k/norm
    P=np.eye(3)-np.outer(n,n)
    L=np.empty((3,3,3,3))
    for i in range(3):
        for j in range(3):
            for l in range(3):
                for m in range(3):
                    L[i,j,l,m]=.5*(P[i,l]*P[j,m]+P[i,m]*P[j,l]-P[i,j]*P[l,m])
    return P,L

def apply_tt(k,A):
    _,L=projector_tt(k)
    return np.einsum("ijlm,lm->ij",L,np.asarray(A,dtype=float))

class TTGeometryTests(unittest.TestCase):
    def setUp(self):
        self.k=np.array([2.0,-1.0,3.0])
        self.A=np.array([[1.2,.3,-.7],[.3,-.4,.8],[-.7,.8,2.1]])

    def test_transverse_projector(self):
        P,L=projector_tt(self.k)
        np.testing.assert_allclose(P@self.k,0.,atol=1e-13)
        np.testing.assert_allclose(P@P,P,atol=1e-13)
        self.assertAlmostEqual(np.trace(P),2.,places=13)

    def test_tt_output_symmetric_transverse_traceless(self):
        out=apply_tt(self.k,self.A)
        np.testing.assert_allclose(out,out.T,atol=1e-13)
        np.testing.assert_allclose(out@self.k,0.,atol=1e-12)
        self.assertAlmostEqual(np.trace(out),0.,places=12)

    def test_tt_projector_idempotent(self):
        _,L=projector_tt(self.k)
        LL=np.einsum("ijab,abmn->ijmn",L,L)
        np.testing.assert_allclose(LL,L,atol=1e-13)

    def test_tt_annihilates_trace_and_longitudinal(self):
        k=self.k
        pure_trace=np.eye(3)
        longitudinal=np.outer(k,k)
        vector_long=np.outer(k,[.2,-.5,.7])+np.outer([.2,-.5,.7],k)
        np.testing.assert_allclose(apply_tt(k,pure_trace),0.,atol=1e-13)
        np.testing.assert_allclose(apply_tt(k,longitudinal),0.,atol=1e-12)
        np.testing.assert_allclose(apply_tt(k,vector_long),0.,atol=1e-12)

    def test_tt_preserves_already_tt_tensor(self):
        _,L=projector_tt(self.k)
        T=np.einsum("ijmn,mn->ij",L,self.A)
        np.testing.assert_allclose(apply_tt(self.k,T),T,atol=1e-13)

    def test_zero_mode_is_explicitly_excluded(self):
        with self.assertRaises(ValueError):
            projector_tt([0.,0.,0.])

if __name__=="__main__":
    print("Etapa 202 — propriedades algébricas do projetor TT")
    unittest.main(verbosity=2)
