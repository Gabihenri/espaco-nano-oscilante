#!/usr/bin/env python3
"""Resolution-convergence audit of competing Floquet peaks, gamma=0.03."""
import numpy as np

GAMMA = 0.03
CENTER = 0.7120788574
OFFSETS = np.linspace(-1.5e-4, 1.5e-4, 13)
SAMPLE_INDICES = (0, 3, 6, 9, 12)
WIDTHS = (0.32, 0.40)
SPACING = 2.5e-5
STEP_COUNTS = (4096, 8192)
DET_TOL = 5e-10


def spectrum(eps, width, steps):
    center = 2 * np.sqrt(1 - GAMMA**2) / 3
    count = int(round(2 * width / SPACING)) + 1
    x = np.linspace(center - width, center + width, count)
    period = 2*np.pi/x
    h = period/steps
    a=np.ones(count); b=np.zeros(count); c=np.zeros(count); d=np.ones(count)
    for j in range(steps):
        phase = 2*np.pi*(j+0.5)/steps
        nu2 = 1-GAMMA**2 + eps*np.cos(phase)
        if nu2 <= 0:
            raise AssertionError("non-positive transformed frequency")
        nu=np.sqrt(nu2)
        cs=np.cos(nu*h); sn=np.sin(nu*h)
        p,q,r,s=cs,sn/nu,-nu*sn,cs
        a,b,c,d=p*a+q*c,p*b+q*d,r*a+s*c,r*b+s*d
    tr=a+d
    mu_y=np.zeros(count)
    mask=np.abs(tr)>2
    radius=0.5*(np.abs(tr[mask])+np.sqrt(tr[mask]**2-4))
    mu_y[mask]=np.log(radius)/period[mask]
    mu=mu_y-GAMMA
    det=float(np.max(np.abs(a*d-b*c-1)))
    if det>DET_TOL:
        raise AssertionError(f"determinant error {det}")
    return x,mu,det


def interpolate(x,y,i):
    if i==0 or i==len(y)-1:
        return float(x[i]),float(y[i]),False
    ym,y0,yp=map(float,y[i-1:i+2])
    den=ym-2*y0+yp
    if den>=0 or abs(den)<1e-30:
        return float(x[i]),float(y[i]),False
    delta=0.5*(ym-yp)/den
    if abs(delta)>1:
        return float(x[i]),float(y[i]),False
    dx=float(x[i+1]-x[i])
    return float(x[i]+delta*dx),float(y0-0.25*(ym-yp)*delta),True


def peaks_for(x,y):
    ids=np.flatnonzero((y[1:-1]>=y[:-2])&(y[1:-1]>=y[2:])&(y[1:-1]>0))+1
    ranked=ids[np.argsort(y[ids])[::-1]]
    out=[]
    for i in ranked[:2]:
        freq,val,ok=interpolate(x,y,int(i))
        curvature=float((y[i-1]-2*y[i]+y[i+1])/(x[i+1]-x[i])**2)
        out.append((freq,val,curvature,ok))
    return out


def main():
    eps_values=CENTER+OFFSETS
    records={}
    for width in WIDTHS:
        for idx in SAMPLE_INDICES:
            eps=float(eps_values[idx])
            for steps in STEP_COUNTS:
                x,y,det=spectrum(eps,width,steps)
                peaks=peaks_for(x,y)
                records[(width,idx,steps)]=peaks
                fields=[]
                for rank in range(2):
                    if rank<len(peaks):
                        f,v,c,ok=peaks[rank]
                        fields.append(f"p{rank+1}=({f:.12e},{v:.12e},{c:.8e},interp={int(ok)})")
                    else:
                        fields.append(f"p{rank+1}=none")
                print(f"PEAK width={width:.2f}; eps_index={idx}; eps={eps:.12e}; steps={steps}; "
                      + "; ".join(fields)+f"; det={det:.3e}")
    max_df=max_dmu=max_dc=0.0
    compared=0
    for width in WIDTHS:
        for idx in SAMPLE_INDICES:
            lo=records[(width,idx,STEP_COUNTS[0])]
            hi=records[(width,idx,STEP_COUNTS[1])]
            if len(lo)!=len(hi):
                print(f"TOPOLOGY_CHANGE width={width:.2f}; eps_index={idx}; peaks_{STEP_COUNTS[0]}={len(lo)}; peaks_{STEP_COUNTS[1]}={len(hi)}")
                continue
            for p,q in zip(lo,hi):
                max_df=max(max_df,abs(p[0]-q[0]))
                max_dmu=max(max_dmu,abs(p[1]-q[1]))
                max_dc=max(max_dc,abs(p[2]-q[2]))
                compared+=1
    print(f"COMPARE peaks={compared}; max_frequency_shift={max_df:.12e}; "
          f"max_exponent_shift={max_dmu:.12e}; max_curvature_shift={max_dc:.12e}")
    print("OK: competing-peak resolution audit completed.")
    print("LIMIT: selected amplitudes, finite spectral grid and two temporal resolutions; no continuous/global proof or physical inference.")


if __name__=="__main__":
    main()
