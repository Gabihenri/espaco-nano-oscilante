#!/usr/bin/env python3
"""Valida raízes C1 em precisão estendida; integra corretamente em u=Omega*t."""
import mpmath as mp

GAMMA_TEXT="0.03"
EPS_C_TEXT="0.71207572948338"
OMEGA_C_TEXT="0.638124856774670"
C_TEXT="0.05725133012512"
D_TEXT="-0.08995695476375"
E_TEXT="0.09524954217961"
G_TEXT="-0.08270241182835"
H_TEXT="0.06866250048427"
I_TEXT="0.01911903351928"
DELTAS=("4e-4","5.6e-4","8e-4","1.1e-3","1.5e-3","2e-3")
PRECISIONS=(40,60)
TOL="1e-28"
DEGREE=20

def constants():
    return tuple(mp.mpf(x) for x in
        (GAMMA_TEXT,EPS_C_TEXT,OMEGA_C_TEXT,C_TEXT,D_TEXT,E_TEXT,G_TEXT,H_TEXT,I_TEXT))

def monodromy_trace(eps,omega):
    gamma,_,_,_,_,_,_,_,_=constants()
    period=2*mp.pi
    def rhs(t,y):
        c=mp.cos(t)
        a=-(1+eps*c)/omega
        b=-2*gamma/omega
        return (y[1]/omega, a*y[0]+b*y[1], y[3]/omega, a*y[2]+b*y[3])
    y0=(mp.mpf(1),mp.mpf(0),mp.mpf(0),mp.mpf(1))
    sol=mp.odefun(rhs,mp.mpf(0),y0,tol=mp.mpf(TOL),degree=DEGREE)
    y=sol(period)
    det=y[0]*y[3]-y[2]*y[1]
    z=mp.exp(-4*mp.pi*gamma/omega)
    return y[0]+y[3]+1+z,det-z

def center(delta,branch):
    gamma,ec,oc,c,d,e,g,h,i=constants()
    s=mp.sqrt(delta)
    return oc+branch*c*s+d*s**2+branch*e*s**3+g*s**4+branch*h*s**5+i*s**6

def root_at(delta,branch):
    x0=center(delta,branch)
    # Secante simétrica em torno da previsão assintótica; mantém-se no ramo local.
    step=mp.mpf("1e-7")
    def f(w):
        return monodromy_trace(mp.mpf(EPS_C_TEXT)+delta,w)[0]
    # A previsão assintótica localiza cada ramo; auditamos F explicitamente abaixo.
    # Mais passos evitam rejeição prematura em raízes numericamente rasas.
    root=mp.findroot(f,(x0-step,x0+step),solver="secant",
                     tol=mp.mpf("1e-28"),verify=False,maxsteps=60)
    residual,liouville=monodromy_trace(mp.mpf(EPS_C_TEXT)+delta,root)
    if abs(residual)>mp.mpf("1e-28"):
        raise AssertionError(f"neutrality residual too large: {mp.nstr(residual,8)}")
    if abs(liouville)>mp.mpf("1e-28"):
        raise AssertionError(f"Liouville residual too large: {mp.nstr(liouville,8)}")
    return root,abs(root-x0),abs(residual),abs(liouville)

def main():
    records={}
    for precision in PRECISIONS:
        mp.mp.dps=precision
        print(f"PRECISION dps={precision}; tol={TOL}; degree={DEGREE}")
        for delta_text in DELTAS:
            delta=mp.mpf(delta_text)
            for branch in (-1,1):
                root,error,residual,liouville=root_at(delta,branch)
                records[(delta_text,branch,precision)]=root
                print("ROOT delta={} branch={:+d} omega={} abs_error={} F={} liouville={}".format(
                    delta_text,branch,mp.nstr(root,precision-5),
                    mp.nstr(error,8),mp.nstr(residual,5),mp.nstr(liouville,5)))
    max_drift=mp.mpf(0)
    max_abs_error=mp.mpf(0)
    for delta_text in DELTAS:
        for branch in (-1,1):
            a=records[(delta_text,branch,PRECISIONS[0])]
            b=records[(delta_text,branch,PRECISIONS[1])]
            drift=abs(a-b)
            max_drift=max(max_drift,drift)
            max_abs_error=max(max_abs_error,abs(b-center(mp.mpf(delta_text),branch)))
    print(f"SUMMARY roots={len(DELTAS)*2}; max_precision_drift={mp.nstr(max_drift,8)}; max_six_term_error={mp.nstr(max_abs_error,8)}")
    # Inclinações log-log separadas por ramo, calculadas sobre os erros da
    # expansão de seis termos e normalizadas por C*sqrt(delta).
    mp.mp.dps=PRECISIONS[-1]
    gamma,ec,oc,c,d,e,g,h,i=constants()
    for branch in (-1,1):
        xs=[mp.log(mp.mpf(v)) for v in DELTAS]
        errs=[]
        for delta_text in DELTAS:
            root=records[(delta_text,branch,PRECISIONS[-1])]
            errs.append(abs(root-center(mp.mpf(delta_text),branch)))
        ys_abs=[mp.log(v) for v in errs]
        ys_rel=[mp.log(v/(c*mp.sqrt(mp.mpf(delta_text)))) for v,delta_text in zip(errs,DELTAS)]
        xbar=sum(xs)/len(xs)
        denom=sum((x-xbar)**2 for x in xs)
        def slope(ys):
            ybar=sum(ys)/len(ys)
            return sum((x-xbar)*(y-ybar) for x,y in zip(xs,ys))/denom
        print("SLOPE branch={:+d}; absolute={}; relative_normalized={}".format(
            branch,mp.nstr(slope(ys_abs),12),mp.nstr(slope(ys_rel),12)))
    print("LIMIT: precisão estendida e concordância entre dps não constituem prova intervalar nem bound rigoroso global; inclinações são ajustes em janela finita.")
    if max_drift>mp.mpf("1e-25"):
        raise AssertionError("precision drift exceeds acceptance threshold")

if __name__=="__main__":
    main()
