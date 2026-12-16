#!/usr/bin/env python3
"""Cross-check damped oscillator <-> Mathieu monodromy under exact changes of variables."""
import numpy as np
from scipy.integrate import solve_ivp

GAMMA=0.03
CASES=(
    (0.7120757568125,0.6381155),
    (0.7120758056375,0.63812485),
    (0.7120758544625,0.6381345),
)
RTOL=2.3e-13
ATOL=2.3e-14
MAX_TRACE_ERROR=2.0e-9
MAX_MATRIX_ERROR=2.0e-9
MAX_DET_ERROR=2.0e-10


def fundamental(rhs, period, max_step):
    # Propagate the two columns of the fundamental matrix in one solve.
    def lifted(t, v):
        M=v.reshape(2,2)
        dM=rhs(t)@M
        return dM.reshape(4)
    sol=solve_ivp(lifted,(0.0,period),np.eye(2).reshape(4),
                  method="DOP853",rtol=RTOL,atol=ATOL,max_step=max_step)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:,-1].reshape(2,2)


def main():
    S=np.array([[1.0,0.0],[-GAMMA,1.0]])
    S_inv=np.linalg.inv(S)
    for eps,Omega in CASES:
        T=2*np.pi/Omega
        a=4*(1-GAMMA**2)/(Omega**2)
        Q=-2*eps/(Omega**2)
        # Original damped q equation in t.
        Mq=fundamental(
            lambda t: np.array([[0.0,1.0],[-(1+eps*np.cos(Omega*t)),-2*GAMMA]]),
            T,T/3000)
        # Undamped transformed y equation in t.
        My=fundamental(
            lambda t: np.array([[0.0,1.0],[-(1-GAMMA**2+eps*np.cos(Omega*t)),0.0]]),
            T,T/3000)
        # Standard Mathieu equation in z: Y'' + [a - 2Q cos(2z)]Y = 0.
        P=np.pi
        Mz=fundamental(
            lambda z: np.array([[0.0,1.0],[-(a-2*Q*np.cos(2*z)),0.0]]),
            P,P/3000)
        D=np.diag([1.0,Omega/2])
        My_from_mathieu=D@Mz@np.linalg.inv(D)
        Mq_from_mathieu=np.exp(-GAMMA*T)*S@My_from_mathieu@S_inv
        err_y=float(np.max(np.abs(My-My_from_mathieu)))
        err_q=float(np.max(np.abs(Mq-Mq_from_mathieu)))
        tr_err=abs(float(np.trace(Mq)-np.trace(Mq_from_mathieu)))
        det_q_err=abs(float(np.linalg.det(Mq)-np.exp(-2*GAMMA*T)))
        det_y_err=abs(float(np.linalg.det(My)-1.0))
        print(
            f"MAP eps={eps:.13f}; Omega={Omega:.10f}; a={a:.12f}; Q={Q:.12f}; "
            f"matrix_y={err_y:.3e}; matrix_q={err_q:.3e}; trace_q={tr_err:.3e}; "
            f"det_y={det_y_err:.3e}; det_q={det_q_err:.3e}"
        )
        if err_y>MAX_MATRIX_ERROR or err_q>MAX_MATRIX_ERROR:
            raise AssertionError("monodromy matrices disagree under exact variable transformations")
        if tr_err>MAX_TRACE_ERROR:
            raise AssertionError("damped monodromy traces disagree")
        if det_y_err>MAX_DET_ERROR or det_q_err>MAX_DET_ERROR:
            raise AssertionError("Liouville determinant check failed")
    print("OK: direct q, transformed y and standard Mathieu monodromies agree.")
    print("LIMIT: three parameter pairs; numerical verification of the exact mapping, not physical derivation of the modulation.")


if __name__=="__main__":
    main()
