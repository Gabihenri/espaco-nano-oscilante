#!/usr/bin/env python3
"""Diagnostica o piso numérico do resíduo após I usando dispersão entre configurações."""
import math
import numpy as np
from scipy.optimize import brentq
import C1_validacao_loglog_residuo_I_gamma003 as base

# Valores homologados; aqui não são recalculados para isolar a localização das raízes.
POINT=(0.71207572948338,0.638124856774670)
COEF=(0.05725133012512,-0.08995695476375,0.09524954217961,
      -0.08270241182835,0.06866250048427,0.01911903351928)
CONFIGS=(
    (2.3e-13,2.3e-14,5000),
    (5.75e-14,5.75e-15,8000),
    (1.0e-13,1.0e-14,11000),
)
DELTAS=(1e-4,1.4e-4,2e-4,2.8e-4,4e-4,5.6e-4,8e-4,1.1e-3,1.5e-3,2e-3)
THRESHOLDS=(10.0,20.0,50.0)

def six_term_center(delta,branch):
    c,d,e,g,h,i=COEF
    s=math.sqrt(delta)
    return (POINT[1]+branch*c*s+d*s*s+branch*e*s**3
            +g*s**4+branch*h*s**5+i*s**6)

def solve_one(delta,branch,cfg):
    center=six_term_center(delta,branch)
    eps=POINT[0]+delta
    def f(w):
        return base.f_trace(eps,w,cfg)[0]
    radius=max(0.15*COEF[0]*math.sqrt(delta),2e-9)
    for _ in range(14):
        lo,hi=center-radius,center+radius
        if f(lo)*f(hi)<0:
            root=brentq(f,lo,hi,xtol=5e-15,rtol=1e-14,maxiter=120)
            residual=abs(root-center)
            fv,det=base.f_trace(eps,root,cfg)
            if abs(fv)>2e-12 or det>2e-11:
                raise AssertionError("raiz direta não satisfez resíduos")
            return root,residual,det
        radius*=2
    raise AssertionError(f"bracket ausente: delta={delta} branch={branch}")

def slope(xs,ys):
    return float(np.polyfit(np.log(xs),np.log(ys),1)[0])

def main():
    data={}
    max_det=0.0
    for delta in DELTAS:
        for branch in (-1,1):
            roots=[]; errors=[]
            for cfg in CONFIGS:
                root,err,det=solve_one(delta,branch,cfg)
                roots.append(root); errors.append(err); max_det=max(max_det,det)
            spread=max(roots)-min(roots)
            median_error=float(np.median(errors))
            ratio=median_error/max(spread,1e-300)
            data[(delta,branch)]=(spread,median_error,ratio,errors)
            print(f"FLOOR delta={delta:.7e}; branch={branch:+d}; "
                  f"root_spread={spread:.6e}; median_abs_residual={median_error:.6e}; "
                  f"signal_to_spread={ratio:.6e}")
    for threshold in THRESHOLDS:
        print(f"THRESHOLD ratio>{threshold:g}")
        for branch in (-1,1):
            selected=[(d,data[(d,branch)]) for d in DELTAS
                      if data[(d,branch)][2]>threshold]
            if len(selected)<3:
                print(f"FIT branch={branch:+d}; n={len(selected)}; insufficient")
                continue
            xs=[item[0] for item in selected]
            # Ajuste do erro mediano entre configurações, após exigir separação do piso.
            ys=[item[1][1] for item in selected]
            print(f"FIT branch={branch:+d}; n={len(selected)}; "
                  f"delta_min={min(xs):.7e}; delta_max={max(xs):.7e}; "
                  f"abs_slope={slope(xs,ys):.6f}; rel_slope={slope(xs,[y/math.sqrt(x) for x,y in zip(xs,ys)]):.6f}")
    print(f"SUMMARY roots={len(DELTAS)*2*len(CONFIGS)}; max_liouville={max_det:.6e}")
    print("LIMIT: dispersão entre três configurações é estimador operacional, não limite rigoroso do erro numérico.")
    print("LIMIT: cortes signal_to_spread são diagnósticos de sensibilidade; não provam assintoticidade.")

if __name__=="__main__":
    main()
