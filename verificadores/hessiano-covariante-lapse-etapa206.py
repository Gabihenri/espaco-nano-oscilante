#!/usr/bin/env python3
"""Etapa 206: Hessiano covariante do lapse e contribuição TT."""
import unittest
import numpy as np

def tt(k):
    k=np.asarray(k,dtype=float)
    if np.linalg.norm(k)==0: raise ValueError("modo homogêneo")
    n=k/np.linalg.norm(k); P=np.eye(3)-np.outer(n,n)
    return .5*(np.einsum("il,jm->ijlm",P,P)+np.einsum("im,jl->ijlm",P,P)-np.einsum("ij,lm->ijlm",P,P))

def project(A,k):
    return np.einsum("ijlm,lm->ij",tt(k),A)

def conformal_pair(p,q,zeta,alpha):
    p=np.asarray(p,float); q=np.asarray(q,float)
    return (np.outer(p,q)+np.outer(q,p)-np.dot(p,q)*np.eye(3))*zeta*alpha

class LapseHessianTests(unittest.TestCase):
    def test_hessian_tt_zero(self):
        k=np.array([2.,1.,-1.])
        np.testing.assert_allclose(project(np.outer(k,k),k),0.,atol=1e-12)

    def test_flat_gauge_connection_zero(self):
        gamma1=np.zeros((3,3,3))
        grad_alpha=np.array([.2,-.4,.7])
        term=np.einsum("kij,k->ij",gamma1,grad_alpha)
        np.testing.assert_allclose(term,0.,atol=0.)

    def test_conformal_pair_tt_nonzero(self):
        p=(2,0,0); q=(0,1,0); k=np.array(p)+np.array(q)
        out=project(conformal_pair(p,q,.7,.3)+conformal_pair(q,p,.3,.7),k)
        self.assertGreater(np.linalg.norm(out),1e-10)
        np.testing.assert_allclose(out,out.T,atol=1e-12)
        np.testing.assert_allclose(out@k,0.,atol=1e-11)
        self.assertAlmostEqual(np.trace(out),0.,places=11)

    def test_convolution_matches_fft(self):
        n=32; x=np.arange(n)*2*np.pi/n
        X,Y=np.meshgrid(x,x,indexing="ij")
        p=np.array([2,0,0]); q=np.array([0,1,0]); k=p+q
        z=.7*np.exp(1j*(2*X))+.3*np.exp(1j*Y)
        al=.2*np.exp(1j*(2*X))-.4*np.exp(1j*Y)
        modes=np.fft.fftfreq(n,d=1/n); KX,KY=np.meshgrid(modes,modes,indexing="ij")
        def d(f,axis):
            wave=KX if axis==0 else KY
            return np.fft.ifft2(1j*wave*np.fft.fft2(f))
        fields=np.zeros((3,3,n,n),complex)
        for i in range(3):
            for j in range(3):
                fields[i,j]=-(d(z,i)*d(al,j)+d(z,j)*d(al,i))
        # The omitted isotropic term is TT-null.
        coeff=np.fft.fft2(fields[0,1])[k[0],k[1]]/(n*n)
        conv=(p[0]*q[1]+p[1]*q[0])*.7*(-.4)+(q[0]*p[1]+q[1]*p[0])*.3*.2
        self.assertAlmostEqual(coeff.real,conv,places=10)
        self.assertAlmostEqual(coeff.imag,0.,places=10)

    def test_zero_mode_rejected(self):
        with self.assertRaises(ValueError): tt((0,0,0))

if __name__=="__main__": unittest.main(verbosity=2)
