import unittest
import numpy as np

def projector(k):
    k = np.asarray(k, dtype=float)
    n = np.linalg.norm(k)
    if n == 0:
        raise ValueError("TT projector undefined for k=0")
    kh = k / n
    P = np.eye(3) - np.outer(kh, kh)
    L = np.empty((3,3,3,3))
    for i in range(3):
        for j in range(3):
            for l in range(3):
                for m in range(3):
                    L[i,j,l,m] = 0.5*(P[i,l]*P[j,m] + P[i,m]*P[j,l] - P[i,j]*P[l,m])
    return L

def tt(A, k):
    return np.einsum("ijlm,lm->ij", projector(k), np.asarray(A, dtype=float))

def symgrad(v, k):
    k = np.asarray(k, dtype=float)
    return 0.5*(np.outer(k,v)+np.outer(v,k))

class TestADMSourceClosure(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(211)

    def test_extrinsic_block_exact_matrix_expansion(self):
        for _ in range(100):
            H = self.rng.normal()
            a = np.exp(self.rng.normal(scale=.2))
            alpha0 = self.rng.normal(scale=.3)
            X0 = self.rng.normal(size=(3,3))
            X0 = 0.5*(X0+X0.T)
            I = np.eye(3)
            def exact_at(s):
                X=s*X0
                alpha=s*alpha0
                return (1+alpha)*a*a*(-(3*H+np.trace(X))*(H*I+X)
                                      + 2*(H*I+X)@(H*I+X))
            # Check the exact algebraic rearrangement at a generic point.
            X=.37*X0
            alpha=.21*alpha0
            exact=exact_at(.37) if False else (1+alpha)*a*a*(-(3*H+np.trace(X))*(H*I+X)
                                      + 2*(H*I+X)@(H*I+X))
            expansion=(1+alpha)*a*a*(-H*H*I+H*X-H*np.trace(X)*I
                                      +2*X@X-np.trace(X)*X)
            np.testing.assert_allclose(exact, expansion, rtol=2e-13, atol=2e-13)
            # Symmetric finite difference isolates the O(s^2) coefficient;
            # odd cubic terms cancel. The trace contribution is TT-null.
            eps=1e-3
            second=(exact_at(eps)+exact_at(-eps)-2*exact_at(0.0))/(2*eps*eps)
            k=np.array([1.,2.,3.])
            observed=tt(second,k)
            expected=tt(a*a*(2*X0@X0-np.trace(X0)*X0
                             +H*alpha0*X0-H*alpha0*np.trace(X0)*I),k)
            np.testing.assert_allclose(observed, expected, rtol=2e-8, atol=2e-8)

    def test_tt_kills_hessian(self):
        for k in ([1,2,3], [2,-1,4], [-3,2,1]):
            k=np.array(k,dtype=float)
            self.assertLess(np.max(np.abs(tt(np.outer(k,k), k))), 1e-12)

    def test_tt_kills_symmetrized_gradient_any_vector(self):
        for _ in range(30):
            k=self.rng.normal(size=3)
            v=self.rng.normal(size=3)
            self.assertLess(np.max(np.abs(tt(symgrad(v,k),k))), 1e-12)

    def test_tt_kills_isotropic_matrix(self):
        for k in ([1,0,2], [1,3,-2]):
            self.assertLess(np.max(np.abs(tt(np.eye(3),k))), 1e-12)

    def test_projector_is_symmetric_transverse_and_traceless(self):
        for _ in range(30):
            k=self.rng.normal(size=3)
            A=self.rng.normal(size=(3,3))
            A=0.5*(A+A.T)
            T=tt(A,k)
            np.testing.assert_allclose(T,T.T,atol=1e-12)
            self.assertLess(np.max(np.abs(T@k)),1e-11)
            self.assertLess(abs(np.trace(T)),1e-11)

    def test_noncollinear_anisotropic_source_survives(self):
        k=np.array([2.,1.,0.])
        A=np.diag([1.,-1.,0.])
        self.assertGreater(np.linalg.norm(tt(A,k)),1e-3)

    def test_zero_mode_is_rejected(self):
        with self.assertRaises(ValueError):
            projector([0,0,0])

if __name__ == "__main__":
    unittest.main()
