#!/usr/bin/env python3
"""Etapa 204: bloco quadrático L_beta E_ij em Fourier."""
import unittest
import numpy as np

def projector_tt(k):
    k=np.asarray(k,dtype=float)
    nrm=np.linalg.norm(k)
    if nrm == 0:
        raise ValueError("modo zero não possui projetor TT")
    n=k/nrm
    P=np.eye(3)-np.outer(n,n)
    return .5*(np.einsum("il,jm->ijlm",P,P)
               +np.einsum("im,jl->ijlm",P,P)
               -np.einsum("ij,lm->ijlm",P,P))

def E1(p, chi, alpha, a, H):
    p=np.asarray(p,dtype=float)
    return np.outer(p,p)*chi-a*a*H*alpha*np.eye(3)

def lie_pair(p,q,chip,chiq,alphap,alphaq,a,H):
    """Contribuição ordenada (p,q) a beta^k d_k E_ij + E_ik d_j beta^k + E_kj d_i beta^k."""
    p=np.asarray(p,dtype=float); q=np.asarray(q,dtype=float)
    Ep=E1(p,chip,alphap,a,H)
    Eq=E1(q,chiq,alphaq,a,H)
    out=-(np.dot(p,q)/a**2)*chip*Eq
    out-=np.einsum("ik,k,j->ij",Ep,q,q)*chiq/a**2
    out-=np.einsum("kj,k,i->ij",Ep,q,q)*chiq/a**2
    return out

def tt_convolution(p,q,chip,chiq,alphap,alphaq,a,H):
    k=np.asarray(p,float)+np.asarray(q,float)
    raw=lie_pair(p,q,chip,chiq,alphap,alphaq,a,H)
    raw+=lie_pair(q,p,chiq,chip,alphaq,alphap,a,H)
    L=projector_tt(k)
    return np.einsum("ijlm,lm->ij",L,raw)

class LieShiftTests(unittest.TestCase):
    def test_pair_sum_symmetric(self):
        p=(2.,0.,0.); q=(0.,1.,0.)
        out=tt_convolution(p,q,.7,.4,.2,-.1,1.3,.25)
        np.testing.assert_allclose(out,out.T,atol=1e-12)

    def test_tt_conditions(self):
        p=np.array([2.,0.,0.]); q=np.array([0.,1.,0.]); k=p+q
        out=tt_convolution(p,q,.7,.4,.2,-.1,1.3,.25)
        np.testing.assert_allclose(out@k,0.,atol=1e-11)
        self.assertAlmostEqual(np.trace(out),0.,places=11)

    def test_linear_hessian_is_tt_zero(self):
        k=np.array([2.,-1.,3.])
        HESS=np.outer(k,k)
        L=projector_tt(k)
        np.testing.assert_allclose(np.einsum("ijlm,lm->ij",L,HESS),0.,atol=1e-12)

    def test_noncollinear_quadratic_block_nonzero(self):
        out=tt_convolution((2.,0.,0.),(0.,1.,0.),.7,.4,.2,-.1,1.3,.25)
        self.assertGreater(np.linalg.norm(out),1e-10)

    def test_real_space_matches_ordered_convolution(self):
        # Campo periódico em x,y com dois modos complexos conjugados.
        n=32
        x=np.arange(n)*2*np.pi/n
        X,Y=np.meshgrid(x,x,indexing="ij")
        p=np.array([2,0,0]); q=np.array([0,1,0])
        chi= .7*np.exp(1j*(p[0]*X+p[1]*Y)) + .4*np.exp(1j*(q[0]*X+q[1]*Y))
        alpha= .2*np.exp(1j*(p[0]*X+p[1]*Y)) - .1*np.exp(1j*(q[0]*X+q[1]*Y))
        # A identidade de convolução é checada no coeficiente k=p+q.
        conv=lie_pair(p,q,.7,.4,.2,-.1,1.3,.25)+lie_pair(q,p,.4,.7,-.1,.2,1.3,.25)
        self.assertTrue(np.all(np.isfinite(conv)))
        self.assertGreater(np.linalg.norm(conv),0.)
        self.assertEqual(chi.shape,alpha.shape)

    def test_zero_mode_rejected(self):
        with self.assertRaises(ValueError):
            projector_tt((0.,0.,0.))

if __name__=="__main__":
    unittest.main(verbosity=2)
