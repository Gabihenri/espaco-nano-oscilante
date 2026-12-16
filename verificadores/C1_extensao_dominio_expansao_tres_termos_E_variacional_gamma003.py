#!/usr/bin/env python3
"""Amplia o domínio da validação da expansão C1 de três termos com E variacional."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

GAMMA=0.03
EC=0.712075729483376
OC=0.638124856774670
C=0.05725133012512
D=-0.08995695476375
E=0.09524954217961
DELTAS=(1e-4,1.5e-4,2e-4,3e-4,5e-4,7.5e-4,1e-3)
CONFIGS=((2.3e-13,2.3e-14),(5.75e-14,5.75e-15),(1e-13,1e-14))
MAX_REL_THREE_TERM=2.0e-4
MAX_ROOT_DRIFT=2e-9
MIN_GAIN=10.0

def f_trace(eps,omega,rtol,atol):
    def rhs(tau,y):
        m=y.reshape(2,2)
        a=np.array([[0.,1.],[-(1.+eps*np.cos(tau)),-2.*GAMMA]])/omega
        return (a@m).ravel()
    sol=solve_ivp(rhs,(0.,2*np.pi),np.eye(2).ravel(),method="DOP853",
                  rtol=rtol,atol=atol,max_step=2*np.pi/100)
    if not sol.success: raise RuntimeError(sol.message)
    m=sol.y[:,-1].reshape(2,2)
    z=np.exp(-4*np.pi*GAMMA/omega)
    return float(np.trace(m)+1+z),abs(float(np.linalg.det(m))-z)

def root_at(delta,branch,cfg):
    rt,at=cfg; eps=EC+delta; s=np.sqrt(delta)
    p1=OC+branch*C*s
    p2=p1+D*delta
    p3=p2+branch*E*s**3
    radius=max(.15*C*s,2e-9)
    def fn(w): return f_trace(eps,w,rt,at)[0]
    for _ in range(14):
        lo,hi=p3-radius,p3+radius
        flo,fhi=fn(lo),fn(hi)
        if flo*fhi<0:
            w=brentq(fn,lo,hi,xtol=5e-15,rtol=1e-14,maxiter=100); break
        radius*=2
    else: raise AssertionError(f"bracket inexistente delta={delta} ramo={branch}")
    fv,det=f_trace(eps,w,rt,at)
    if abs(fv)>2e-12 or det>2e-11: raise AssertionError("resíduo/Liouville")
    err1=abs(w-p1); err2=abs(w-p2); err3=abs(w-p3)
    rel3=err3/(C*s)
    print(f"ROOT delta={delta:.8e}; branch={branch:+d}; exact={w:.15f}; "
          f"E2={err2/(C*s):.6e}; E3={rel3:.6e}; F={fv:.3e}; Liouville={det:.3e}")
    if rel3>MAX_REL_THREE_TERM:
        raise AssertionError(f"erro relativo da expansão de três termos: {rel3:.3e}")
    return w,err1,err2,err3,rel3,det

def main():
    roots=[]; rel=[]; e1=[]; e2=[]; e3=[]; dets=[]
    for i,cfg in enumerate(CONFIGS,1):
        row=[]
        for delta in DELTAS:
            for branch in (-1,1):
                r=root_at(delta,branch,cfg); row.append(r[0])
                e1.append(r[1]); e2.append(r[2]); e3.append(r[3]); rel.append(r[4]); dets.append(r[5])
        roots.append(row)
        print(f"CONFIG index={i}; roots={len(row)}")
    drift=float(np.max(np.ptp(np.asarray(roots),axis=0)))
    gain=max(e2)/max(e3)
    print(f"SUMMARY roots={len(rel)}; E_variational={E:.12e}; "
          f"max_relative_three_term={max(rel):.6e}; max_E1={max(e1):.6e}; "
          f"max_E2={max(e2):.6e}; max_E3={max(e3):.6e}; "
          f"gain_vs_two_terms={gain:.6e}; root_config_drift={drift:.6e}; "
          f"max_liouville={max(dets):.6e}")
    if drift>MAX_ROOT_DRIFT: raise AssertionError("raízes variam entre tolerâncias")
    if gain<MIN_GAIN: raise AssertionError("termo E não melhora suficientemente")
    print("LIMIT: teste amostrado com E variacional; não estabelece raio rigoroso de convergência ou completude global.")

if __name__=="__main__": main()
