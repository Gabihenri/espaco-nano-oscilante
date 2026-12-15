#!/usr/bin/env python3
"""Etapa 205: bloco TT de -N E E_ij + 2 N E_ik E^k_j."""
import unittest
import numpy as np

def tt_projector(k):
    k=np.asarray(k,dtype=float); norm=np.linalg.norm(k)
    if norm==0: raise ValueError("k=0 requer tratamento separado")
    n=k/norm; P=np.eye(3)-np.outer(n,n)
    return .5*(np.einsum("il,jm->ijlm",P,P)
               +np.einsum("im,jl->ijlm",P,P)
               -np.einsum("ij,lm->ijlm",P,P))

def Xmode(p,chi,alpha,a,H):
    p=np.asarray(p,dtype=float)
    return np.outer(p,p)*(chi/a**2)-H*alpha*np.eye(3)

def pair_kernel(p,q,chip,chiq,alphap,alphaq,a,H):
    Xp=Xmode(p,chip,alphap,a,H)
    Xq=Xmode(q,chiq,alphaq,a,H)
    return (2*Xp@Xq-np.trace(Xp)*Xq+H*alphap*Xq)

def convolution_tt(p,q,chip,chiq,alphap,alphaq,a,H):
    k=np.asarray(p,float)+np.asarray(q,float)
    raw=pair_kernel(p,q,chip,chiq,alphap,alphaq,a,H)
    raw+=pair_kernel(q,p,chiq,chip,alphaq,alphap,a,H)
    return a*a*np.einsum("ijlm,lm->ij",tt_projector(k),raw)

class ExtrinsicProductTests(unittest.TestCase):
    def test_tt_symmetry_transverse_trace(self):
        p=(2.,0.,0.); q=(0.,1.,0.); k=np.array(p)+np.array(q)
        out=convolution_tt(p,q,.7,.4,.2,-.1,1.3,.25)
        np.testing.assert_allclose(out,out.T,atol=1e-12)
        np.testing.assert_allclose(out@k,0.,atol=1e-11)
        self.assertAlmostEqual(np.trace(out),0.,places=11)

    def test_zero_fields(self):
        out=convolution_tt((2,0,0),(0,1,0),0,0,0,0,1.4,.3)
        np.testing.assert_allclose(out,0.,atol=1e-14)

    def test_linear_hessian_tt_zero(self):
        k=np.array([2.,-1.,3.])
        L=tt_projector(k)
        np.testing.assert_allclose(np.einsum("ijlm,lm->ij",L,np.outer(k,k)),0.,atol=1e-12)
        np.testing.assert_allclose(np.einsum("ijlm,lm->ij",L,np.eye(3)),0.,atol=1e-12)

    def test_noncollinear_product_nonzero(self):
        out=convolution_tt((2,0,0),(0,1,0),.7,.4,.2,-.1,1.3,.25)
        self.assertGreater(np.linalg.norm(out),1e-10)

    def test_convolution_matches_fft_product(self):
        n=32; a=1.3; H=.25
        x=np.arange(n)*2*np.pi/n
        Xg,Yg=np.meshgrid(x,x,indexing="ij")
        p=np.array([2,0,0]); q=np.array([0,1,0]); k=p+q
        chi=.7*np.exp(1j*(p[0]*Xg+p[1]*Yg))+.4*np.exp(1j*(q[0]*Xg+q[1]*Yg))
        alpha=.2*np.exp(1j*(p[0]*Xg+p[1]*Yg))-.1*np.exp(1j*(q[0]*Xg+q[1]*Yg))
        modes=np.fft.fftfreq(n,d=1/n)
        KX,KY=np.meshgrid(modes,modes,indexing="ij")
        def deriv(f,axis):
            if axis==2: return np.zeros_like(f)
            wave=KX if axis==0 else KY
            return np.fft.ifft2(1j*wave*np.fft.fft2(f))
        Xm=np.empty((3,3,n,n),dtype=complex)
        for i in range(3):
            for j in range(3):
                Xm[i,j]=-(deriv(deriv(chi,j),i)/a**2)-H*alpha*(1. if i==j else 0.)
        tr=np.einsum("iixy->xy",Xm)
        prod=np.zeros((3,3,n,n),dtype=complex)
        for i in range(3):
            for j in range(3):
                for m in range(3):
                    prod[i,j]+=2*Xm[i,m]*Xm[m,j]-tr*Xm[i,j]+H*alpha*Xm[i,j]
        coeff=np.fft.fft2(prod[0,1])[k[0],k[1]]/(n*n)
        conv=(pair_kernel(p,q,.7,.4,.2,-.1,a,H)
              +pair_kernel(q,p,.4,.7,-.1,.2,a,H))
        np.testing.assert_allclose(coeff,conv[0,1],rtol=1e-11,atol=1e-11)

    def test_zero_mode_rejected(self):
        with self.assertRaises(ValueError): tt_projector((0,0,0))

if __name__=="__main__":
    unittest.main(verbosity=2)
