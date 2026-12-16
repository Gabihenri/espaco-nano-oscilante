#!/usr/bin/env python3
"""Audita a expansão C1 de cinco termos em malha densa e domínio ampliado."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root, brentq

GAMMA=0.03
K=4.0*math.pi*GAMMA
TWO_PI=2.0*math.pi
GUESS=np.array([0.712075729483391,0.638124856774669])
CONFIGS=((2.3e-13,2.3e-14,5000),(5.75e-14,5.75e-15,8000),(1e-13,1e-14,11000))
DELTAS=(1e-4,1.5e-4,2e-4,3e-4,4e-4,5e-4,6.5e-4,7.5e-4,9e-4,1e-3,1.2e-3,1.4e-3,1.6e-3,1.8e-3,2e-3)
MAX_POINT_DRIFT=2e-9
MAX_COEFF_DRIFT=2e-3
MAX_ROOT_DRIFT=2e-9
MAX_LIOUVILLE=2e-10

# Derivatives F_(i,j), i derivatives in epsilon and j in omega, total <= 6.
INDICES=[(i,j) for total in range(7) for i in range(4)
         for j in range(7) if i+j==total]
INDEX_SET=set(INDICES)

def choose(n,k):
    return math.comb(n,k)

def exp_inverse_derivatives(omega,order=6):
    # z=exp(-K/omega); z^(n)=z*P_n(1/omega).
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
            for j in range(7):
                if (i,j) in INDEX_SET:
                    derivs[(i,j)]=((-1.)**j*math.factorial(j))*base/(omega**(j+1))
        result=[]
        for i,j in INDICES:
            acc=np.zeros((2,2))
            for bi in range(i+1):
                for bj in range(j+1):
                    ai,aj=i-bi,j-bj
                    if (bi,bj) in derivs and (ai,aj) in mats:
                        acc += choose(i,bi)*choose(j,bj)*(derivs[(bi,bj)] @ mats[(ai,aj)])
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
    z=math.exp(-K/omega); zp=exp_inverse_derivatives(omega,6)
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
    if abs(f[(1,0)])<1e-4 or abs(f[(0,2)])<1e-2:
        raise AssertionError("dobra degenerada")
    if liouville>MAX_LIOUVILLE: raise AssertionError("Liouville")
    c=math.sqrt(-2*f[(1,0)]/f[(0,2)])
    d=-(f[(1,1)]+f[(0,3)]*c*c/6)/f[(0,2)]
    nE=(.5*f[(0,2)]*d*d+f[(1,1)]*d+.5*f[(2,0)]
        +.5*f[(1,2)]*c*c+.5*f[(0,3)]*c*c*d+f[(0,4)]*c**4/24)
    e=-nE/(f[(0,2)]*c)
    nG=(f[(0,2)]*d*e+.5*f[(0,3)]*(c*c*e+c*d*d)
        +f[(0,4)]*c**3*d/6+f[(0,5)]*c**5/120
        +f[(1,1)]*e+f[(1,2)]*c*d+f[(1,3)]*c**3/6+f[(2,1)]*c/2)
    g=-nG/(f[(0,2)]*c)
    nh=(c**6*f[(0,6)]/720+c**4*d*f[(0,5)]/24+c**4*f[(1,4)]/24
        +c**3*e*f[(0,4)]/6+c*c*d*d*f[(0,4)]/4+c*c*d*f[(1,3)]/2
        +c*c*g*f[(0,3)]/2+c*c*f[(2,2)]/4+c*d*e*f[(0,3)]
        +c*e*f[(1,2)]+d**3*f[(0,3)]/6+d*d*f[(1,2)]/2
        +d*g*f[(0,2)]+d*f[(2,1)]/2+e*e*f[(0,2)]/2
        +g*f[(1,1)]+f[(3,0)]/6)
    h=-nh/(c*f[(0,2)])
    print(f"COEFF epsc={point[0]:.15f}; Omegac={point[1]:.15f}; "
          f"C={c:.12e}; D={d:.12e}; E={e:.12e}; G={g:.12e}; H={h:.12e}; "
          f"F_omega6={f[(0,6)]:.8e}; F_eps_omega4={f[(1,4)]:.8e}; "
          f"F_eps2_omega2={f[(2,2)]:.8e}; F_eps3={f[(3,0)]:.8e}; "
          f"Liouville={liouville:.3e}")
    return point,(c,d,e,g,h),liouville

def f_trace(eps,omega,cfg):
    rt,at,sub=cfg
    def rhs(tau,y):
        m=y.reshape(2,2)
        a=np.array([[0.,1.],[-(1.+eps*np.cos(tau)),-2.*GAMMA]])/omega
        return (a@m).ravel()
    sol=solve_ivp(rhs,(0.,TWO_PI),np.eye(2).ravel(),method="DOP853",
                  rtol=rt,atol=at,max_step=TWO_PI/sub)
    if not sol.success: raise RuntimeError(sol.message)
    m=sol.y[:,-1].reshape(2,2)
    z=math.exp(-K/omega)
    return float(np.trace(m)+1+z),abs(float(np.linalg.det(m))-z)

def direct_root(delta,branch,cfg,point,coef):
    ec,oc=point; c,d,e,g,h=coef; s=math.sqrt(delta); eps=ec+delta
    p1=oc+branch*c*s
    p2=p1+d*delta
    p3=p2+branch*e*s**3
    p4=p3+g*delta**2
    p5=p4+branch*h*s**5
    rt,at,sub=cfg
    def fn(w): return f_trace(eps,w,cfg)[0]
    radius=max(.15*c*s,2e-9)
    for _ in range(14):
        lo,hi=p5-radius,p5+radius
        if fn(lo)*fn(hi)<0:
            w=brentq(fn,lo,hi,xtol=5e-15,rtol=1e-14,maxiter=120); break
        radius*=2
    else: raise AssertionError(f"bracket ausente δ={delta} ramo={branch}")
    fv,liouville=f_trace(eps,w,cfg)
    if abs(fv)>2e-12 or liouville>2e-11: raise AssertionError("resíduo/Liouville")
    err4=abs(w-p4); err5=abs(w-p5)
    rel5=err5/(c*s)
    print(f"ROOT delta={delta:.7e}; branch={branch:+d}; "
          f"rel4={err4/(c*s):.6e}; rel5={rel5:.6e}; F={fv:.2e}; "
          f"Liouville={liouville:.2e}")
    return w,err4,err5,rel5,liouville

def main():
    # A mesma malha da validação densa; análise por ramo e configuração.
    records={}
    coeff_records=[]
    guess=GUESS.copy()
    for ci,cfg in enumerate(CONFIGS):
        point,coef,liouville=coefficients(cfg,guess)
        coeff_records.append((point,coef,liouville))
        guess=point.copy()
        for branch in (-1,1):
            records[(ci,branch)]={"delta":[],"abs":[],"rel":[],"root":[],"det":[]}
            for delta in DELTAS:
                w,err4,err5,rel5,det=direct_root(delta,branch,cfg,point,coef)
                rec=records[(ci,branch)]
                rec["delta"].append(delta); rec["abs"].append(err5)
                rec["rel"].append(rel5); rec["root"].append(w); rec["det"].append(det)

    points=np.asarray([x[0] for x in coeff_records])
    coefs=np.asarray([x[1] for x in coeff_records])
    point_drift=float(np.max(np.ptp(points,axis=0)))
    coeff_drift=float(np.max(np.abs(coefs/coefs[-1]-1.0)))
    root_matrix=np.asarray([[records[(ci,b)]["root"][k]
                             for k in range(len(DELTAS)) for b in (-1,1)]
                            for ci in range(len(CONFIGS))])
    root_drift=float(np.max(np.ptp(root_matrix,axis=0)))
    max_det=max(max(records[(ci,b)]["det"]) for ci in range(len(CONFIGS)) for b in (-1,1))
    if point_drift>MAX_POINT_DRIFT: raise AssertionError("deriva do ponto crítico")
    if coeff_drift>MAX_COEFF_DRIFT: raise AssertionError("deriva dos coeficientes")
    if root_drift>MAX_ROOT_DRIFT: raise AssertionError("deriva das raízes")

    # Ajustes log-log: erro absoluto ~ delta^3 e erro relativo ~ delta^(5/2).
    # O ajuste principal usa δ >= 5e-4 para reduzir a influência do piso numérico.
    fit_floor=5e-4
    slopes={}
    for ci in range(len(CONFIGS)):
        for branch in (-1,1):
            rec=records[(ci,branch)]
            x=np.asarray(rec["delta"]); ea=np.asarray(rec["abs"]); er=np.asarray(rec["rel"])
            mask=x>=fit_floor
            slope_abs=float(np.polyfit(np.log(x[mask]),np.log(ea[mask]),1)[0])
            slope_rel=float(np.polyfit(np.log(x[mask]),np.log(er[mask]),1)[0])
            slopes[(ci,branch)]=(slope_abs,slope_rel)
            print(f"SLOPE config={ci+1}; branch={branch:+d}; n={int(mask.sum())}; "
                  f"delta_min={fit_floor:.1e}; abs_exponent={slope_abs:.8f}; "
                  f"relative_exponent={slope_rel:.8f}; expected=(3,2.5)")

    # Dispersão entre configurações para localizar a região sensível ao piso numérico.
    stable_by_branch={}
    for branch in (-1,1):
        spread=[]
        for k,delta in enumerate(DELTAS):
            vals=np.asarray([records[(ci,branch)]["abs"][k] for ci in range(len(CONFIGS))])
            spread.append(float(np.ptp(vals)/max(float(np.mean(vals)),1e-300)))
        stable=[DELTAS[k] for k,v in enumerate(spread) if v<=0.30]
        stable_by_branch[branch]=min(stable) if stable else None
        print(f"SPREAD branch={branch:+d}; max_relative_config_spread={max(spread):.6e}; "
              f"first_delta_spread_le_30pct={stable_by_branch[branch]}")

    # Inclinações locais agregadas na faixa ajustada, sem impor monotonicidade ponto a ponto.
    local=[]
    for ci in range(len(CONFIGS)):
        for branch in (-1,1):
            rec=records[(ci,branch)]
            x=np.asarray(rec["delta"]); y=np.asarray(rec["rel"])
            mask=x>=fit_floor
            xx=np.log(x[mask]); yy=np.log(y[mask])
            local.extend(np.diff(yy)/np.diff(xx))
    print(f"SUMMARY configs={len(CONFIGS)}; deltas={len(DELTAS)}; roots={len(CONFIGS)*len(DELTAS)*2}; "
          f"point_drift={point_drift:.6e}; coefficient_relative_drift={coeff_drift:.6e}; "
          f"root_config_drift={root_drift:.6e}; max_liouville={max_det:.6e}; "
          f"local_relative_slope_median={float(np.median(local)):.8f}; "
          f"local_relative_slope_range=({min(local):.8f},{max(local):.8f})")
    # Critério de consistência da tendência global, não prova de assintótica.
    for key,(sa,sr) in slopes.items():
        if not (2.65<=sa<=3.35 and 2.15<=sr<=2.85):
            raise AssertionError(f"inclinação fora da banda operacional: {key} abs={sa} rel={sr}")
    print("LIMIT: regressões em malha finita; a faixa inferior pode ser afetada por cancelamento/erro numérico; "
          "não é prova intervalar, não demonstra raio de convergência nem completude global.")

if __name__=="__main__": main()
