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
            eps = 1e-5
            alpha = eps*alpha0
            X = eps*X0
            exact = (1+alpha)*a*a*(-(3*H+np.trace(X))*(H*I+X)
                                  + 2*(H*I+X)@(H*I+X))
            expansion = (1+alpha)*a*a*(-H*H*I + H*X
                         - H*np.trace(X)*I + 2*X@X - np.trace(X)*X)
            np.testing.assert_allclose(exact, expansion, rtol=2e-13, atol=2e-13)
            # Remove background and first-order pieces. The remaining O(eps^2)
            # term includes H*alpha*X; the trace term is isotropic and TT-null.
            remainder = exact - (1+alpha)*a*a*(-H*H*I) - a*a*(H*X-H*np.trace(X)*I)
            k = np.array([1.,2.,3.])
            observed = tt(remainder, k)/(eps*eps)
            expected = tt(a*a*(2*X0@X0-np.trace(X0)*X0+H*alpha0*X0), k)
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
