#!/usr/bin/env python3
"""Deriva G por sensibilidades variacionais totais até quinta ordem."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root, brentq

GAMMA=0.03
K=4.0*math.pi*GAMMA
TWO_PI=2.0*math.pi
GUESS=np.array([0.712075729483376,0.638124856774670])
CONFIGS=((2.3e-13,2.3e-14,3500),(5.75e-14,5.75e-15,6000),(1e-13,1e-14,9000))
DELTAS=(1e-4,2e-4,3e-4,5e-4,7.5e-4,1e-3)
MAX_POINT_DRIFT=2e-9
MAX_COEFF_DRIFT=5e-4
MAX_ROOT_DRIFT=2e-9
MAX_LIOUVILLE=2e-10

# Multi-indices (i,j), total derivative order <= 5.
INDICES=[(i,j) for total in range(6) for i in range(3)
         for j in range(6) if i+j==total]
INDEX_SET=set(INDICES)

def choose(n,k):
    return math.comb(n,k)

def exp_inverse_derivatives(omega,order=5):
    # z=exp(-K/omega), z'=z*K/omega^2.
    p={0:1.0}; out=[1.0]
    for _ in range(order):
        q={}
        for power,coef in p.items():
            q[power+1]=q.get(power+1,0.0)-power*coef
            q[power+2]=q.get(power+2,0.0)+K*coef
        p=q
        out.append(sum(coef*omega**(-power) for power,coef in p.items()))
    return out

def integrate(eps,omega,cfg):
    rtol,atol,subdiv=cfg
    def rhs(tau,state):
        mats={idx:state[4*n:4*n+4].reshape(2,2)
              for n,idx in enumerate(INDICES)}
        b=np.array([[0.,1.],[-(1.+eps*np.cos(tau)),-2.*GAMMA]])
        be=np.array([[0.,0.],[-np.cos(tau),0.]])
        derivs={}
        for i,base in ((0,b),(1,be)):
            for j in range(6):
                if (i,j) in INDEX_SET:
                    derivs[(i,j)]=((-1.)**j*math.factorial(j))*base/(omega**(j+1))
        result=[]
        for i,j in INDICES:
            acc=np.zeros((2,2))
            for bi in range(i+1):
                for bj in range(j+1):
                    ai,aj=i-bi,j-bj
                    if (bi,bj) in derivs and (ai,aj) in mats:
                        acc += (choose(i,bi)*choose(j,bj)
                                *(derivs[(bi,bj)] @ mats[(ai,aj)]))
            result.extend(acc.ravel())
        return np.asarray(result)
    initial=[]
    for idx in INDICES:
        initial.extend((np.eye(2) if idx==(0,0) else np.zeros((2,2))).ravel())
    sol=solve_ivp(rhs,(0.,TWO_PI),np.asarray(initial),method="DOP853",
                  rtol=rtol,atol=atol,max_step=TWO_PI/subdiv)
    if not sol.success: raise RuntimeError(sol.message)
    mats={idx:sol.y[4*n:4*n+4,-1].reshape(2,2)
          for n,idx in enumerate(INDICES)}
    z=math.exp(-K/omega); zp=exp_inverse_derivatives(omega,5)
    f={}
    for i,j in INDICES:
        val=float(np.trace(mats[(i,j)]))
        if i==0 and j==0: val += 1.0+z
        elif i==0: val += z*zp[j]
        f[(i,j)]=val
    liouville=abs(float(np.linalg.det(mats[(0,0)]))-z)
    return f,liouville

def coefficients(cfg,guess):
    def equations(x):
        f,_=integrate(float(x[0]),float(x[1]),cfg)
        return np.array([f[(0,0)],1e-2*f[(0,1)]])
    sol=root(equations,guess,method="hybr",options={"xtol":1e-10,"maxfev":100})
    if not sol.success and np.linalg.norm(equations(sol.x),np.inf)>1e-10:
        raise AssertionError(sol.message)
    point=np.asarray(sol.x,float); f,liouville=integrate(*point,cfg)
    if abs(f[(0,0)])>5e-10 or abs(f[(0,1)])>5e-8:
        raise AssertionError("resíduo no ponto crítico")
    if liouville>MAX_LIOUVILLE: raise AssertionError("Liouville")
    fe=f[(1,0)]; fww=f[(0,2)]
    c=math.sqrt(-2*fe/fww)
    d=-(f[(1,1)]+f[(0,3)]*c*c/6)/fww
    nE=(.5*f[(0,2)]*d*d+f[(1,1)]*d+.5*f[(2,0]
        )+.5*f[(1,2)]*c*c+.5*f[(0,3)]*c*c*d+f[(0,4)]*c**4/24)
    e=-nE/(f[(0,2)]*c)
    nG=(f[(0,2)]*d*e
        +.5*f[(0,3)]*(c*c*e+c*d*d)
        +f[(0,4)]*c**3*d/6+f[(0,5)]*c**5/120
        +f[(1,1)]*e+f[(1,2)]*c*d
        +f[(1,3)]*c**3/6+f[(2,1)]*c/2)
    g=-nG/(f[(0,2)]*c)
    print(f"COEFF epsc={point[0]:.15f}; Omegac={point[1]:.15f}; "
          f"C={c:.12e}; D={d:.12e}; E={e:.12e}; G={g:.12e}; "
          f"F_omega5={f[(0,5)]:.9e}; F_eps_omega3={f[(1,3)]:.9e}; "
          f"F_eps2_omega={f[(2,1)]:.9e}; Liouville={liouville:.3e}")
    return point,(c,d,e,g),liouville

def f_trace(eps,omega,cfg):
    rt,at,subdiv=cfg
    def rhs(tau,y):
        m=y.reshape(2,2)
        a=np.array([[0.,1.],[-(1.+eps*np.cos(tau)),-2.*GAMMA]])/omega
        return (a@m).ravel()
    sol=solve_ivp(rhs,(0.,TWO_PI),np.eye(2).ravel(),method="DOP853",
                  rtol=rt,atol=at,max_step=TWO_PI/subdiv)
    if not sol.success: raise RuntimeError(sol.message)
    m=sol.y[:,-1].reshape(2,2)
    z=math.exp(-K/omega)
    return float(np.trace(m)+1+z),abs(float(np.linalg.det(m))-z)

def direct_root(delta,branch,cfg,point,coef):
    ec,oc=point; c,d,e,g=coef; eps=ec+delta; s=math.sqrt(delta)
    p1=oc+branch*c*s
    p2=p1+d*delta
    p3=p2+branch*e*s**3
    p4=p3+g*delta**2
    rt,at,sub=cfg
    def fn(w): return f_trace(eps,w,cfg)[0]
    radius=max(.15*c*s,2e-9)
    for _ in range(14):
        lo,hi=p4-radius,p4+radius
        if fn(lo)*fn(hi)<0:
            w=brentq(fn,lo,hi,xtol=5e-15,rtol=1e-14,maxiter=120); break
        radius*=2
    else: raise AssertionError(f"bracket ausente δ={delta} ramo={branch}")
    fv,liouville=f_trace(eps,w,cfg)
    if abs(fv)>2e-12 or liouville>2e-11: raise AssertionError("resíduo/Liouville")
    err3=abs(w-p3); err4=abs(w-p4)
    rel4=err4/(c*s)
    print(f"ROOT delta={delta:.7e}; branch={branch:+d}; rel3={err3/(c*s):.6e}; "
          f"rel4={rel4:.6e}; F={fv:.2e}; Liouville={liouville:.2e}")
    return w,err3,err4,rel4,liouville

def main():
    results=[]; guess=GUESS.copy()
    for cfg in CONFIGS:
        item=coefficients(cfg,guess); results.append(item); guess=item[0]
    points=np.array([r[0] for r in results])
    drift=float(np.max(np.ptp(points,axis=0)))
    coeffs=np.array([r[1] for r in results])
    coeff_drift=float(np.max(np.abs(coeffs/coeffs[-1]-1)))
    if drift>MAX_POINT_DRIFT: raise AssertionError(f"deriva ponto crítico {drift:.3e}")
    if coeff_drift>MAX_COEFF_DRIFT: raise AssertionError(f"deriva coeficientes {coeff_drift:.3e}")
    point=points[-1]; coef=coeffs[-1]
    roots=[]; e3=[]; e4=[]; rel4=[]; dets=[]
    for cfg in CONFIGS:
        row=[]
        for delta in DELTAS:
            for branch in (-1,1):
                w,a,b,c,d=direct_root(delta,branch,cfg,point,coef)
                row.append(w); e3.append(a); e4.append(b); rel4.append(c); dets.append(d)
        roots.append(row)
    root_drift=float(np.max(np.ptp(np.asarray(roots),axis=0)))
    gain=max(e3)/max(e4)
    print(f"SUMMARY configs={len(CONFIGS)}; deltas={len(DELTAS)}; roots={len(rel4)}; "
          f"critical_point_drift={drift:.6e}; coefficient_relative_drift={coeff_drift:.6e}; "
          f"G={coef[3]:.12e}; max_relative_four_term={max(rel4):.6e}; "
          f"max_error_three_terms={max(e3):.6e}; max_error_four_terms={max(e4):.6e}; "
          f"gain_vs_three_terms={gain:.6e}; root_config_drift={root_drift:.6e}; "
          f"max_liouville={max(dets):.6e}")
    if root_drift>MAX_ROOT_DRIFT: raise AssertionError("raízes variam entre configurações")
    if gain<1.2: raise AssertionError("termo G não melhora o erro máximo o suficiente")
    print("LIMIT: G derivado por sensibilidades variacionais e testado em malha finita; "
          "sem prova intervalar, raio rigoroso de convergência ou completude global.")

if __name__=="__main__": main()
