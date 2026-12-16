#!/usr/bin/env python3
"""Local slope/curvature audit for damped Mathieu growth versus amplitude."""
import numpy as np

CASES=((0.01,3,0.4974182129),(0.03,3,0.7120788574))
OFFSETS=np.linspace(-1.5e-4,1.5e-4,13)
RESOLUTIONS=((3201,1024),(6401,2048))
WINDOW=0.16
DET_TOL=5e-10

def growth(eps,gamma,order,points,steps):
    center=2*np.sqrt(1-gamma*gamma)/order
    freqs=np.linspace(center-WINDOW,center+WINDOW,points)
    period=2*np.pi/freqs; h=period/steps
    a=np.ones(points); b=np.zeros(points); c=np.zeros(points); d=np.ones(points)
    for j in range(steps):
        phase=freqs*(j+0.5)*h
        nu2=1-gamma*gamma+eps*np.cos(phase)
        if np.any(nu2<=0): raise AssertionError("non-positive transformed frequency")
        nu=np.sqrt(nu2); cs=np.cos(nu*h); sn=np.sin(nu*h)
        p,q,r,s=cs,sn/nu,-nu*sn,cs
        a,b,c,d=p*a+q*c,p*b+q*d,r*a+s*c,r*b+s*d
    tr=a+d; mu_y=np.zeros(points); mask=np.abs(tr)>2
    radius=0.5*(np.abs(tr[mask])+np.sqrt(tr[mask]**2-4))
    mu_y[mask]=np.log(radius)/period[mask]
    mu=mu_y-gamma
    det=float(np.max(np.abs(a*d-b*c-1)))
    return float(np.max(mu)),det

def main():
    for gamma,order,center in CASES:
        eps=center+OFFSETS
        estimates=[]
        for points,steps in RESOLUTIONS:
            vals=[]
            for e in eps:
                mu,det=growth(float(e),gamma,order,points,steps)
                if det>DET_TOL: raise AssertionError(f"determinant error {det}")
                vals.append(mu)
            vals=np.asarray(vals)
            slope,intercept=np.polyfit(eps,vals,1)
            residual=vals-(slope*eps+intercept)
            ss=np.sum(residual**2); total=np.sum((vals-np.mean(vals))**2)
            r2=1-ss/total if total else 1.0
            curvature=np.polyfit(eps,vals,2)[0]*2
            sec=np.diff(vals,2)/(eps[1]-eps[0])**2
            print(f"FIT gamma={gamma:.3f}; points={points}; steps={steps}; slope={slope:.12e}; curvature={curvature:.12e}; r2={r2:.12f}; max_abs_residual={np.max(np.abs(residual)):.12e}; second_diff_min={np.min(sec):.12e}; second_diff_max={np.max(sec):.12e}")
            estimates.append((slope,curvature,r2))
        ds=abs(estimates[1][0]-estimates[0][0])
        dc=abs(estimates[1][1]-estimates[0][1])
        print(f"RESOLUTION gamma={gamma:.3f}; slope_abs_difference={ds:.12e}; curvature_abs_difference={dc:.12e}")
        if estimates[0][0]<=0 or estimates[1][0]<=0: raise AssertionError("non-positive fitted local slope")
    print("OK: local slope and curvature audit completed.")
    print("LIMIT: polynomial fit over finite sampled interval; not a global derivative theorem.")

if __name__=="__main__": main()
