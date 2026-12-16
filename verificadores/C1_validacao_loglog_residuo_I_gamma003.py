#!/usr/bin/env python3
"""Deriva I (termo comum s^6) da dobra C1 e valida a expansão em seis termos."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root, brentq

GAMMA=0.03
K=4.0*math.pi*GAMMA
TWO_PI=2.0*math.pi
GUESS=np.array([0.712075729483391,0.638124856774669])
CONFIGS=((2.3e-13,2.3e-14,5000),(5.75e-14,5.75e-15,8000),(1e-13,1e-14,11000))
DELTAS=(1e-4,1.4e-4,2e-4,2.8e-4,4e-4,5.6e-4,8e-4,1.1e-3,1.5e-3,2e-3)
MAX_POINT_DRIFT=2e-9
MAX_COEFF_DRIFT=2e-3
MAX_ROOT_DRIFT=2e-9
MAX_LIOUVILLE=2e-10

# Derivatives F_(i,j), i derivatives in epsilon and j in omega, total <= 6.
INDICES=[(i,j) for total in range(8) for i in range(4)
         for j in range(8) if i+j==total]
INDEX_SET=set(INDICES)

def choose(n,k):
    return math.comb(n,k)

def exp_inverse_derivatives(omega,order=7):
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
            for j in range(8):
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
    z=math.exp(-K/omega); zp=exp_inverse_derivatives(omega,7)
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
    # Extrai numericamente [s^7] F(ec+s^2, oc+x(s)) por convolução
    # de Taylor. O coeficiente de I em x=...+I*s^6 é linear e igual
    # a sigma*C*F_02; usar sigma=+1 basta após dividir a identidade.
    def coeff_s7(i_value,branch):
        x=[0.0]*8
        x[1]=branch*c; x[2]=d; x[3]=branch*e; x[4]=g; x[5]=branch*h; x[6]=i_value
        # potências truncadas de x(s)
        powers=[[0.0]*8 for _ in range(8)]; powers[0][0]=1.0
        for n in range(1,8):
            for a in range(1,8):
                for b in range(8-a):
                    powers[n][a+b]+=powers[n-1][b]*x[a]
        total=0.0
        for (ei,oj),der in f.items():
            if ei>3 or oj>7 or 2*ei+oj>7: continue
            total += der/(math.factorial(ei)*math.factorial(oj))*powers[oj][7-2*ei]
        return total
    branch_values=[]
    for branch in (-1,1):
        n_i=coeff_s7(0.0,branch)
        denom=coeff_s7(1.0,branch)-n_i
        expected=branch*c*f[(0,2)]
        if abs(denom-expected)>2e-7*max(1.0,abs(denom)):
            raise AssertionError(f"coeficiente de I inconsistente no ramo {branch}: {denom} vs {expected}")
        branch_values.append(-n_i/denom)
    ivalue=float(np.mean(branch_values))
    branch_spread=abs(branch_values[0]-branch_values[1])/max(1.0,abs(ivalue))
    if branch_spread>2e-7:
        raise AssertionError(f"I não coincide entre ramos: {branch_values}")
    print(f"COEFF epsc={point[0]:.15f}; Omegac={point[1]:.15f}; "
          f"C={c:.12e}; D={d:.12e}; E={e:.12e}; G={g:.12e}; H={h:.12e}; I={ivalue:.12e}; I_minus={branch_values[0]:.12e}; I_plus={branch_values[1]:.12e}; "
          f"F_omega6={f[(0,6)]:.8e}; F_eps_omega4={f[(1,4)]:.8e}; "
          f"F_eps2_omega2={f[(2,2)]:.8e}; F_eps3={f[(3,0)]:.8e}; "
          f"Liouville={liouville:.3e}")
    return point,(c,d,e,g,h,ivalue),liouville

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
    ec,oc=point; c,d,e,g,h,i=coef; s=math.sqrt(delta); eps=ec+delta
    p1=oc+branch*c*s
    p2=p1+d*delta
    p3=p2+branch*e*s**3
    p4=p3+g*delta**2
    p5=p4+branch*h*s**5
    p6=p5+i*s**6
    rt,at,sub=cfg
    def fn(w): return f_trace(eps,w,cfg)[0]
    radius=max(.15*c*s,2e-9)
    for _ in range(14):
        lo,hi=p6-radius,p6+radius
        if fn(lo)*fn(hi)<0:
            w=brentq(fn,lo,hi,xtol=5e-15,rtol=1e-14,maxiter=120); break
        radius*=2
    else: raise AssertionError(f"bracket ausente δ={delta} ramo={branch}")
    fv,liouville=f_trace(eps,w,cfg)
    if abs(fv)>2e-12 or liouville>2e-11: raise AssertionError("resíduo/Liouville")
    err4=abs(w-p4); err5=abs(w-p5); err6=abs(w-p6)
    rel5=err5/(c*s); rel6=err6/(c*s)
    print(f"ROOT delta={delta:.7e}; branch={branch:+d}; "
          f"rel4={err4/(c*s):.6e}; rel5={rel5:.6e}; rel6={rel6:.6e}; F={fv:.2e}; "
          f"Liouville={liouville:.2e}")
    return w,err4,err5,err6,rel5,rel6,liouville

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
    roots=[]; e4=[]; e5=[]; e6=[]; rel5=[]; rel6=[]; dets=[]
    records=[]
    for config_index,cfg in enumerate(CONFIGS):
        row=[]
        for delta in DELTAS:
            for branch in (-1,1):
                w,a,b,c,d,e,fv=direct_root(delta,branch,cfg,point,coef)
                row.append(w); e4.append(a); e5.append(b); e6.append(c); rel5.append(d); rel6.append(e); dets.append(fv)
                records.append((config_index,branch,delta,c,e))
        roots.append(row)
    root_drift=float(np.max(np.ptp(np.asarray(roots),axis=0)))
    gain=max(e5)/max(e6)
    print(f"SUMMARY configs={len(CONFIGS)}; deltas={len(DELTAS)}; roots={len(rel6)}; "
          f"critical_point_drift={drift:.6e}; coefficient_relative_drift={coeff_drift:.6e}; "
          f"H={coef[4]:.12e}; I={coef[5]:.12e}; max_relative_five_term={max(rel5):.6e}; max_relative_six_term={max(rel6):.6e}; "
          f"max_error_four_terms={max(e4):.6e}; max_error_five_terms={max(e5):.6e}; max_error_six_terms={max(e6):.6e}; "
          f"gain_six_vs_five={gain:.6e}; root_config_drift={root_drift:.6e}; "
          f"max_liouville={max(dets):.6e}")
    if root_drift>MAX_ROOT_DRIFT: raise AssertionError("raízes variam entre configurações")
    if gain<1.05: raise AssertionError("termo I não melhora o erro máximo suficientemente")
    # Ajustes log-log por configuração e ramo; excluir os menores deltas
    # da regressão principal para reduzir contaminação por tolerância numérica.
    fit_rows=[]
    for config_index in range(len(CONFIGS)):
        for branch in (-1,1):
            subset=[r for r in records if r[0]==config_index and r[1]==branch and r[2]>=1e-4]
            xs=np.log(np.array([r[2] for r in subset]))
            abs_err=np.array([r[3] for r in subset])
            rel_err=np.array([r[4] for r in subset])
            if len(subset)<6 or np.any(abs_err<=0) or np.any(rel_err<=0):
                raise AssertionError("dados insuficientes ou erro nulo para regressão log-log")
            slope_abs=float(np.polyfit(xs,np.log(abs_err),1)[0])
            slope_rel=float(np.polyfit(xs,np.log(rel_err),1)[0])
            # Janelas sobrepostas: 1e-4..5.6e-4 e 2.8e-4..2e-3.
            low=[r for r in subset if r[2]<=5.6e-4]
            high=[r for r in subset if r[2]>=2.8e-4]
            low_a=float(np.polyfit(np.log([r[2] for r in low]),np.log([r[3] for r in low]),1)[0])
            high_a=float(np.polyfit(np.log([r[2] for r in high]),np.log([r[3] for r in high]),1)[0])
            low_r=float(np.polyfit(np.log([r[2] for r in low]),np.log([r[4] for r in low]),1)[0])
            high_r=float(np.polyfit(np.log([r[2] for r in high]),np.log([r[4] for r in high]),1)[0])
            fit_rows.append((slope_abs,slope_rel,low_a,high_a,low_r,high_r))
            print(f"LOGLOG config={config_index+1}; branch={branch:+d}; n={len(subset)}; "
                  f"abs_slope={slope_abs:.6f}; rel_slope={slope_rel:.6f}; "
                  f"abs_low={low_a:.6f}; abs_high={high_a:.6f}; "
                  f"rel_low={low_r:.6f}; rel_high={high_r:.6f}")
    arr=np.asarray(fit_rows)
    print(f"LOGLOG_SUMMARY groups={len(fit_rows)}; abs_slope_min={arr[:,0].min():.6f}; "
          f"abs_slope_max={arr[:,0].max():.6f}; rel_slope_min={arr[:,1].min():.6f}; "
          f"rel_slope_max={arr[:,1].max():.6f}; max_abs_window_shift={np.max(np.abs(arr[:,2]-arr[:,3])):.6f}; "
          f"max_rel_window_shift={np.max(np.abs(arr[:,4]-arr[:,5])):.6f}")
    print("LIMIT: inclinações log-log empíricas em faixa finita; compatibilidade não constitui prova dos limites delta->0.")
    print("LIMIT: I derivado por sensibilidades variacionais até ordem sete e testado em malha finita; "
          "sem prova intervalar, raio rigoroso de convergência ou completude global.")

if __name__=="__main__": main()
