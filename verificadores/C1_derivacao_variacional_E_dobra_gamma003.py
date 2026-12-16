#!/usr/bin/env python3
"""Deriva E da dobra C1 por sensibilidades variacionais até quarta ordem em Omega."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

GAMMA=0.03
K=4.0*math.pi*GAMMA
TWO_PI=2.0*math.pi
GUESS=np.array([0.712075729483388,0.638124856774669])
CONFIGS=((2.3e-13,2.3e-14,3000),(5.75e-14,5.75e-15,5000),(1e-13,1e-14,8000))
ASYMPTOTIC_E=9.525584305972e-2
MAX_POINT_DRIFT=2e-9
MAX_COEFF_DRIFT=2e-4
MAX_E_RELERR=2e-3
MAX_LIOUVILLE=2e-10

# Multi-indices (i,j) = d^(i+j)/(d eps^i d omega^j).
INDICES=[(i,j) for total in range(5) for i in range(3) for j in range(5) if i+j==total]
INDEX_SET=set(INDICES)
def choose(n,k): return math.comb(n,k)

def exp_inverse_derivatives(omega, order=4):
    # P_n in z^(n)=z*P_n, P_0=1, l'=K/omega^2.
    p={0:1.0}
    out=[1.0]
    for n in range(order):
        q={}
        for power,coef in p.items():
            q[power+1]=q.get(power+1,0.0)-power*coef
            q[power+2]=q.get(power+2,0.0)+K*coef
        p=q
        z=sum(coef*omega**(-power) for power,coef in p.items())
        out.append(z)
    return out

def integrate(eps,omega,cfg):
    rtol,atol,subdiv=cfg
    def rhs(tau,state):
        mats={idx:state[4*n:4*n+4].reshape(2,2) for n,idx in enumerate(INDICES)}
        b=np.array([[0.,1.],[-(1.+eps*np.cos(tau)),-2.*GAMMA]])
        be=np.array([[0.,0.],[-np.cos(tau),0.]])
        derivs={}
        for i in range(2):
            if i==1: base=be
            else: base=b
            for j in range(5):
                if (i,j) not in INDEX_SET: continue
                derivs[(i,j)]=((-1.)**j*math.factorial(j))*base/(omega**(j+1))
        result=[]
        for i,j in INDICES:
            acc=np.zeros((2,2))
            for bi in range(i+1):
                for bj in range(j+1):
                    ai,aj=i-bi,j-bj
                    if (bi,bj) not in derivs or (ai,aj) not in mats: continue
                    acc += choose(i,bi)*choose(j,bj)*(derivs[(bi,bj)] @ mats[(ai,aj)])
            result.extend(acc.ravel())
        return np.asarray(result)
    initial=[]
    for idx in INDICES:
        initial.extend((np.eye(2) if idx==(0,0) else np.zeros((2,2))).ravel())
    sol=solve_ivp(rhs,(0.,TWO_PI),np.asarray(initial),method="DOP853",
                  rtol=rtol,atol=atol,max_step=TWO_PI/subdiv)
    if not sol.success: raise RuntimeError(sol.message)
    mats={idx:sol.y[4*n:4*n+4,-1].reshape(2,2) for n,idx in enumerate(INDICES)}
    z=math.exp(-K/omega)
    zp=exp_inverse_derivatives(omega,4)
    f={}
    for i,j in INDICES:
        val=float(np.trace(mats[(i,j)]))
        if i==0 and j==0: val += 1.0+z
        elif i==0: val += z*zp[j]
        f[(i,j)]=val
    liouville=abs(float(np.linalg.det(mats[(0,0)]))-z)
    return f,liouville

def solve_one(cfg,guess):
    def eq(x):
        f,_=integrate(float(x[0]),float(x[1]),cfg)
        return np.array([f[(0,0)],1e-2*f[(0,1)]])
    sol=root(eq,guess,method="hybr",options={"xtol":1e-10,"maxfev":80})
    if not sol.success and np.linalg.norm(eq(sol.x),np.inf)>1e-10:
        raise AssertionError(sol.message)
    point=np.asarray(sol.x,float)
    f,liouville=integrate(*point,cfg)
    if abs(f[(0,0)])>5e-10 or abs(f[(0,1)])>5e-8: raise AssertionError("resíduo crítico")
    if liouville>MAX_LIOUVILLE: raise AssertionError("Liouville")
    fe=f[(1,0)]; fww=f[(0,2)]
    if abs(fe)<1e-4 or abs(fww)<1e-2: raise AssertionError("dobra degenerada")
    c2=-2*fe/fww
    if c2<=0: raise AssertionError("C² não positivo")
    c=math.sqrt(c2)
    d=-(f[(1,1)]+f[(0,3)]*c2/6)/fww
    numerator=(0.5*fww*d*d + f[(1,1)]*d + 0.5*f[(2,0)]
               +0.5*f[(1,2)]*c2 +0.5*f[(0,3)]*c2*d
               +f[(0,4)]*c2*c2/24)
    e=-numerator/(fww*c)
    print(f"DERIV epsc={point[0]:.15f}; Omegac={point[1]:.15f}; "
          f"C={c:.12e}; D={d:.12e}; E={e:.12e}; "
          f"F_eps_eps={f[(2,0)]:.9e}; F_eps_omega_omega={f[(1,2)]:.9e}; "
          f"F_omega4={f[(0,4)]:.9e}; Liouville={liouville:.3e}")
    return point,c,d,e,liouville

def main():
    results=[]; guess=GUESS.copy()
    for cfg in CONFIGS:
        r=solve_one(cfg,guess); results.append(r); guess=r[0]
    pts=np.array([r[0] for r in results])
    drift=float(np.max(np.ptp(pts,axis=0)))
    cs=np.array([r[1] for r in results]); ds=np.array([r[2] for r in results]); es=np.array([r[3] for r in results])
    coeff_drift=max(float(np.max(np.abs(cs/cs[-1]-1))),
                    float(np.max(np.abs(ds/ds[-1]-1))),
                    float(np.max(np.abs(es/es[-1]-1))))
    erel=abs(es[-1]/ASYMPTOTIC_E-1)
    print(f"SUMMARY point_drift={drift:.6e}; coefficient_relative_drift={coeff_drift:.6e}; "
          f"E_variational={es[-1]:.12e}; E_asymptotic={ASYMPTOTIC_E:.12e}; "
          f"E_relative_difference={erel:.6e}; max_liouville={max(r[4] for r in results):.6e}")
    if drift>MAX_POINT_DRIFT: raise AssertionError("ponto crítico não estável")
    if coeff_drift>MAX_COEFF_DRIFT: raise AssertionError("coeficientes não estáveis")
    if erel>MAX_E_RELERR: raise AssertionError("E variacional diverge do ajuste assintótico")
    print("LIMIT: derivadas variacionais de F no ponto crítico e coeficiente local; sem raio rigoroso de convergência ou completude global.")

if __name__=="__main__": main()
