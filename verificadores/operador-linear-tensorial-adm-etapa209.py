#!/usr/bin/env python3
"""Controles algébricos da expansão tensorial linear ADM — Etapa 209."""
import unittest
import numpy as np

def projector(k):
    k=np.asarray(k,dtype=float)
    nrm=np.linalg.norm(k)
    if nrm == 0:
        raise ValueError("modo k=0 tratado separadamente")
    n=k/nrm
    P=np.eye(3)-np.outer(n,n)
    return 0.5*(np.einsum("il,jm->ijlm",P,P)
                +np.einsum("im,jl->ijlm",P,P)
                -np.einsum("ij,lm->ijlm",P,P))

def tt(A,k):
    return np.einsum("ijlm,lm->ij",projector(k),A)

def linear_coefficients(H,Hdot,kappa,phidot,V):
    """Residual coefficients after moving RHS to LHS, divided by a^2."""
    # LHS: .5 gamma_ddot + 2H gamma_dot +(2H^2+Hdot) gamma
    # RHS: .5 a^-2 laplacian +(-H^2+.5H d/dt+ kappa V) gamma
    return {
        "ddot": 0.5,
        "dot": 1.5*H,
        "gamma": 3*H*H+Hdot-kappa*V,
        "spatial_operator_factor": 0.5,
        "source_conversion": 2.0,
    }

class LinearTensorADM(unittest.TestCase):
    def test_background_gamma_cancellation_random(self):
        rng=np.random.default_rng(209)
        for _ in range(100):
            kappa=float(rng.uniform(.1,3.))
            H=float(rng.uniform(.05,2.))
            phidot=float(rng.uniform(-2,2))
            V=3*H*H/kappa-.5*phidot*phidot
            Hdot=-.5*kappa*phidot*phidot
            c=linear_coefficients(H,Hdot,kappa,phidot,V)
            self.assertAlmostEqual(c["gamma"],0.,places=11)

    def test_damping_coefficient_is_three_H_after_normalization(self):
        for H in (.01,.2,.3,1.7):
            c=linear_coefficients(H,-.4,1.,.5,0.)
            self.assertAlmostEqual(c["dot"]/.5,3*H,places=14)

    def test_ddot_normalization(self):
        c=linear_coefficients(.3,-.2,1.,.4,.1)
        self.assertEqual(c["ddot"],.5)
        self.assertEqual(c["source_conversion"],2.)

    def test_tt_projector_transverse_tracefree(self):
        k=np.array([2.,-1.,3.])
        rng=np.random.default_rng(210)
        A=rng.normal(size=(3,3))
        A=(A+A.T)/2
        T=tt(A,k)
        np.testing.assert_allclose(T,T.T,atol=1e-12)
        np.testing.assert_allclose(T@k,0.,atol=1e-12)
        self.assertAlmostEqual(np.trace(T),0.,places=12)

    def test_hessian_tt_zero(self):
        k=np.array([1.,2.,-2.])
        np.testing.assert_allclose(tt(np.outer(k,k),k),0.,atol=1e-12)

    def test_zero_mode_rejected(self):
        with self.assertRaises(ValueError):
            projector((0.,0.,0.))

if __name__=="__main__":
    unittest.main(verbosity=2)
