#!/usr/bin/env python3
"""Estima empiricamente o coeficiente E de delta^(3/2) e testa expansão C1."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

GAMMA=0.03
EC=0.712075729483388
OC=0.638124856774669
C=0.05725133012512
D=-0.08995695476375
FIT_DELTAS=(1e-7,2e-7,5e-7,1e-6,2e-6,5e-6,1e-5,2e-5)
TEST_DELTAS=(2.5e-5,5e-5,5.75e-5,6e-5,7.5e-5,1e-4)
CONFIGS=((2.3e-13,2.3e-14),(5.75e-14,5.75e-15),(1e-13,1e-14))
MAX_DRIFT_E=2e-3
MAX_ROOT_DRIFT=2e-9
MIN_IMPROVEMENT=3.0


def f_trace(eps,omega,rtol,atol):
    def rhs(t,y):
        m=y.reshape(2,2)
        a=np.array([[0.,1.],[-(1.+eps*np.cos(t)),-2.*GAMMA]])/omega
        return (a@m).ravel()
    sol=solve_ivp(rhs,(0.,2*np.pi),np.eye(2).ravel(),method="DOP853",
                  rtol=rtol,atol=atol,max_step=2*np.pi/100)
    if not sol.success: raise RuntimeError(sol.message)
    m=sol.y[:,-1].reshape(2,2)
    z=np.exp(-4*np.pi*GAMMA/omega)
    return float(np.trace(m)+1+z),abs(float(np.linalg.det(m))-z)


def root_at(delta,branch,cfg):
    rt,at=cfg; eps=EC+delta
    pred=OC+branch*C*np.sqrt(delta)+D*delta
    radius=max(.12*C*np.sqrt(delta),2e-9)
    def fn(w): return f_trace(eps,w,rt,at)[0]
    for _ in range(12):
        lo,hi=pred-radius,pred+radius
        flo,fhi=fn(lo),fn(hi)
        if flo*fhi<0:
            w=brentq(fn,lo,hi,xtol=5e-15,rtol=1e-14,maxiter=100); break
        radius*=2
    else: raise AssertionError(f"bracket inexistente delta={delta} ramo={branch}")
    fv,det=f_trace(eps,w,rt,at)
    if abs(fv)>2e-12 or det>2e-11: raise AssertionError("resíduo/Liouville")
    return w,det


def fit_e(cfg):
    # Ajuste de Omega(s) até s^5; paridade dos ramos impõe os sinais.
    rows=[]; vals=[]
    for delta in FIT_DELTAS:
        s=np.sqrt(delta)
        for branch in (-1,1):
            w,_=root_at(delta,branch,cfg)
            rows.append([branch*s,s*s,branch*s**3,s**4,branch*s**5])
            vals.append(w-OC)
    # C e D já homologados; estimar E e termos seguintes sem os reajustar.
    mat=np.asarray(rows)
    target=np.asarray(vals)-mat[:,0]*C-mat[:,1]*D
    coeff,_,rank,_=np.linalg.lstsq(mat[:,2:],target,rcond=None)
    if rank<3: raise AssertionError("ajuste assintótico deficiente")
    residual=np.max(np.abs(mat[:,2:]@coeff-target))
    return float(coeff[0]),float(coeff[1]),float(coeff[2]),float(residual)


def main():
    fits=[fit_e(cfg) for cfg in CONFIGS]
    es=np.array([x[0] for x in fits])
    e=float(es[-1])
    drift=float(np.max(np.abs(es/es[-1]-1)))
    print("FIT "+ " ".join(f"config={i+1}:E={x[0]:.12e},G={x[1]:.12e},H={x[2]:.12e},res={x[3]:.3e}" for i,x in enumerate(fits)))
    print(f"FIT_SUMMARY E={e:.12e}; relative_E_drift={drift:.6e}")
    if drift>MAX_DRIFT_E: raise AssertionError(f"E não estabilizou: {drift:.3e}")
    roots_by_cfg=[]; rel2=[]; rel3=[]; one_err=[]; two_err=[]; three_err=[]; dets=[]
    for cfg in CONFIGS:
        rr=[]
        for delta in TEST_DELTAS:
            for branch in (-1,1):
                w,det=root_at(delta,branch,cfg); rr.append(w); dets.append(det)
                s=np.sqrt(delta)
                p1=OC+branch*C*s
                p2=p1+D*delta
                p3=p2+branch*e*s**3
                scale=C*s
                one_err.append(abs(w-p1)); two_err.append(abs(w-p2)); three_err.append(abs(w-p3))
                rel2.append(abs(w-p2)/scale); rel3.append(abs(w-p3)/scale)
                print(f"ROOT delta={delta:.8e}; branch={branch:+d}; exact={w:.15f}; E2={abs(w-p2)/scale:.6e}; E3={abs(w-p3)/scale:.6e}")
        roots_by_cfg.append(rr)
    root_drift=float(np.max(np.ptp(np.asarray(roots_by_cfg),axis=0)))
    gain=max(two_err)/max(three_err)
    print(f"SUMMARY E={e:.12e}; max_E2={max(rel2):.6e}; max_E3={max(rel3):.6e}; "
          f"max_two_error={max(two_err):.6e}; max_three_error={max(three_err):.6e}; "
          f"gain={gain:.6e}; root_drift={root_drift:.6e}; max_liouville={max(dets):.6e}")
    if root_drift>MAX_ROOT_DRIFT: raise AssertionError("raízes variam entre tolerâncias")
    if gain<MIN_IMPROVEMENT: raise AssertionError("termo E não melhora o erro suficientemente")
    print("LIMIT: E estimado por ajuste assintótico de raízes numéricas; não é derivada analítica de quarta ordem nem prova de convergência/globalidade.")


if __name__=="__main__": main()
