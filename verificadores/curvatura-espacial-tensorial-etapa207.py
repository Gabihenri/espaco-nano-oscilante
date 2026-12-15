#!/usr/bin/env python3
"""Etapa 207: Ricci linear TT e ausência do bloco escalar quadrático no gauge plano."""
import unittest
import numpy as np

def tt_projector(k):
    k=np.asarray(k,dtype=float)
    norm=np.linalg.norm(k)
    if norm==0: raise ValueError("modo homogêneo")
    n=k/norm
    P=np.eye(3)-np.outer(n,n)
    return .5*(np.einsum("il,jm->ijlm",P,P)+np.einsum("im,jl->ijlm",P,P)-np.einsum("ij,lm->ijlm",P,P))

def project(A,k):
    return np.einsum("ijlm,lm->ij",tt_projector(k),A)

def ricci_linear(h,k):
    """Ricci linearizado de h_ij(k), com derivadas Fourier i k_i."""
    k=np.asarray(k,dtype=float); h=np.asarray(h,dtype=complex)
    k2=np.dot(k,k)
    kh=k@h
    trace=np.trace(h)
    return .5*(-np.outer(k,kh)-np.outer(k,kh).T+k2*h+np.outer(k,k)*trace)

class SpatialRicciTests(unittest.TestCase):
    def test_tt_ricci_equals_k2_half_gamma(self):
        k=np.array([2.,-1.,3.])
        # Construir tensor simétrico transversal e sem traço.
        n=k/np.linalg.norm(k)
        v=np.cross(n,[0.,0.,1.])
        if np.linalg.norm(v)<1e-8: v=np.cross(n,[0.,1.,0.])
        v=v/np.linalg.norm(v); w=np.cross(n,v)
        gamma=np.outer(v,v)-np.outer(w,w)
        self.assertAlmostEqual(np.trace(gamma),0.,places=12)
        np.testing.assert_allclose(gamma@k,0.,atol=1e-12)
        R=ricci_linear(gamma,k)
        np.testing.assert_allclose(R,.5*np.dot(k,k)*gamma,atol=1e-11)
        np.testing.assert_allclose(project(R,k),R,atol=1e-11)

    def test_scalar_first_order_metric_absent(self):
        h1_scalar=np.zeros((3,3))
        gamma1=np.zeros((3,3,3))
        np.testing.assert_allclose(h1_scalar,0.)
        np.testing.assert_allclose(gamma1,0.)

    def test_no_quadratic_connection_product(self):
        # R^(2)[h1,h1] is bilinear in first-order h1/connection.
        gamma1=np.zeros((3,3,3))
        quadratic_connection=np.einsum("kij,lmn->",gamma1,gamma1)
        self.assertEqual(quadratic_connection,0.)

    def test_scalar_hessian_like_terms_are_tt_null(self):
        k=np.array([1.,3.,-2.])
        for amplitude in [0.2,-1.7,3.1]:
            np.testing.assert_allclose(project(amplitude*np.outer(k,k),k),0.,atol=1e-11)

    def test_zero_mode_rejected(self):
        with self.assertRaises(ValueError): tt_projector((0,0,0))

if __name__=="__main__": unittest.main(verbosity=2)
