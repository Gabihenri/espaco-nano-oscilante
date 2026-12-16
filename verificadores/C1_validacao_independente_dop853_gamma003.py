#!/usr/bin/env python3
"""Independent DOP853 cross-check of the damped Mathieu monodromy."""
import numpy as np
from scipy.integrate import solve_ivp

GAMMA=0.03
AMPLITUDES=(0.7120757568125,0.7120758056375,0.7120758544625)
FREQUENCIES=(0.6381155,0.63812485,0.6381345)
RTOL=2.3e-14
ATOL=2.3e-14
DET_TOL=2e-10
TRACE_TOL=2e-9


def direct_monodromy(eps,omega):
    period=2*np.pi/omega
    def rhs(t,y):
        a=1.0+eps*np.cos(omega*t)
        # Columns of the fundamental matrix are propagated simultaneously.
        return np.array([y[1],-2*GAMMA*y[1]-a*y[0],
                         y[3],-2*GAMMA*y[3]-a*y[2]])
    cols=[]
    for initial in (np.array([1.,0.,0.,1.]),):
        sol=solve_ivp(rhs,(0.,period),initial,method="DOP853",
                      rtol=RTOL,atol=ATOL,max_step=period/3000)
        if not sol.success:
            raise AssertionError(sol.message)
        cols=sol.y[:,-1]
    # State ordering is (q1,p1,q2,p2).
    M=np.array([[cols[0],cols[2]],[cols[1],cols[3]]])
    tr=float(np.trace(M)); det=float(np.linalg.det(M))
    det_exact=float(np.exp(-2*GAMMA*period))
    det_err=abs(det-det_exact)
    if det_err>DET_TOL:
        raise AssertionError(f"Liouville determinant error {det_err:.3e}")
    disc=tr*tr-4*det_exact
    if disc>0:
        rho=.5*(abs(tr)+np.sqrt(disc))
        mu=float(np.log(rho)/period)
    else:
        mu=-GAMMA
    return tr,det,mu,det_err


def midpoint_monodromy(eps,omega,steps=65536):
    period=2*np.pi/omega
    h=period/steps
    # Direct damped first-order system, midpoint-frozen coefficients.
    M=np.eye(2)
    for j in range(steps):
        t=(j+.5)*h
        a=1.0+eps*np.cos(omega*t)
        A=np.array([[0.,1.],[-a,-2*GAMMA]])
        # RK2 midpoint exponential approximation via exact 2x2 matrix exponential
        # for constant A; eigenvalues are used only to construct exp(A h).
        half=np.trace(A)/2
        B=A-half*np.eye(2)
        delta2=float(half*half-np.linalg.det(A))
        if delta2>0:
            delta=np.sqrt(delta2)
            E=np.cosh(delta*h)*np.eye(2)+(np.sinh(delta*h)/delta)*B
        elif delta2<0:
            delta=np.sqrt(-delta2)
            E=np.cos(delta*h)*np.eye(2)+(np.sin(delta*h)/delta)*B
        else:
            E=np.eye(2)+h*B
        E=np.exp(half*h)*E
        M=E@M
    tr=float(np.trace(M)); det=float(np.linalg.det(M))
    disc=tr*tr-4*np.exp(-2*GAMMA*period)
    mu=-GAMMA if disc<=0 else float(np.log(.5*(abs(tr)+np.sqrt(disc)))/period)
    return tr,det,mu


def main():
    for eps in AMPLITUDES:
        for omega in FREQUENCIES:
            tr_ref,det_ref,mu_ref,derr=direct_monodromy(eps,omega)
            tr_mid,det_mid,mu_mid=midpoint_monodromy(eps,omega)
            dt=abs(tr_ref-tr_mid)
            dm=abs(mu_ref-mu_mid)
            print(f"CHECK eps={eps:.13f}; omega={omega:.10f}; mu_DOP853={mu_ref:.12e}; mu_mid={mu_mid:.12e}; dmu={dm:.3e}; dtrace={dt:.3e}; det_err={derr:.3e}")
            if dt>TRACE_TOL:
                raise AssertionError(f"trace disagreement {dt:.3e}")
    print("OK: independent DOP853 monodromy cross-check completed.")
    print("LIMIT: finite sample of amplitudes/frequencies; agreement validates numerical integration only, not physical derivation.")


if __name__=="__main__":
    main()
