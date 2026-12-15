#!/usr/bin/env python3
"""Etapa 215: derivada analítica do coeficiente B e resíduo ADM-ação."""
import runpy, unittest, math
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import approx_fprime

S=runpy.run_path("verificadores/kernels-Fourier-ADM-acao-etapa214.py")
B=S["B"]; bg=B["bg"]; kap=B["kap"]; scalar_mode=B["scalar_mode"]
pol=B["plus_polarization"]; geometry_kernel=S["geometry_kernel"]; action_kernel=S["action_kernel"]
signed_modes=S["signed_modes"]

def mode_data(v,sol,t):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    amp,adot=sol(t)
    z=t
    th=np.tanh(z); sech=1/np.cosh(z)
    pdd=-pd*th
    Vpp=((3*.2*1.+1)*(1-2*th**2)+3*.3*1.*th)
    addot=-3*H*adot-(np.linalg.norm(v)**2/a**2+M2)*amp
    alpha=kap*pd/(2*H)*amp
    alphad=kap/2*((pdd/H-pd*Hd/H**2)*amp+pd/H*adot)
    k2=float(v@v)
    pref=kap*a*a/(2*H*k2)
    F=pd*adot+Vp*amp+2*V*alpha
    Fd=pdd*adot+pd*addot+Vpp*pd*amp+Vp*adot+2*Vp*pd*alpha+2*V*alphad
    chi=pref*F
    chid=pref*(Fd+(2*H-Hd/H)*F)
    return amp,adot,alpha,alphad,chi,chid

def B_and_Bdot(t,p,q,sp,sq,e):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    modes=[]
    for v,sol in ((p,sp),(q,sq)):
        amp,adot,alpha,alphad,chi,chid=mode_data(v,sol,t)
        for sign in (1.,-1.):
            modes.append((sign*np.asarray(v,dtype=float),alpha/2,alphad/2,chi/2,chid/2))
    k=np.asarray(p)+np.asarray(q)
    Bv=0.; Bdot=0.
    for g in (k,-k):
        G=e/2
        T=G/2
        for r,ar,ard,cr,crd in modes:
            for s,ass,assd,cs,csd in modes:
                if np.linalg.norm(g+r+s)>1e-9: continue
                Ss=np.outer(s,s)*cs/a**2
                tr=np.einsum("ij,ji",T,Ss)
                # dS/dt includes chi-dot and a^-2 redshift.
                trd=np.einsum("ij,ji",T,np.outer(s,s)*(csd-2*H*cs)/a**2)
                base=-a**3/kap*ar*tr
                deriv=-a**3/kap*((3*H*ar+ard)*tr+ar*trd)
                Bv+=base
                Bdot+=deriv
    return Bv,Bdot

def residual_report(p,q,dt=.01):
    sp=scalar_mode(np.linalg.norm(p)); sq=scalar_mode(np.linalg.norm(q))
    e=pol(p+q); ts=np.arange(-3,3+dt/2,dt)
    geom=[]; A=[]; Bs=[]; Bd=[]; Bspl=[]
    for t in ts:
        g=geometry_kernel(t,p,q,sp,sq,e).sum()
        aa=action_kernel(t,p,q,sp,sq,e)
        bv,bd=B_and_Bdot(t,p,q,sp,sq,e)
        geom.append(g); A.append(np.sum(aa[:3])); Bs.append(bv); Bd.append(bd)
    geom=np.asarray(geom); A=np.asarray(A); Bs=np.asarray(Bs); Bd=np.asarray(Bd)
    Bspl=CubicSpline(ts,Bs).derivative()(ts)
    scale=np.max(np.abs(geom))
    src_analytic=np.array([8*kap/bg(t)[2]**3*(A[i]-Bd[i]) for i,t in enumerate(ts)])
    src_spline=np.array([8*kap/bg(t)[2]**3*(A[i]-Bspl[i]) for i,t in enumerate(ts)])
    diff=geom-src_analytic
    return {
      "max_abs_geom":float(np.max(np.abs(geom))),
      "max_abs_residual":float(np.max(np.abs(diff))),
      "relative_residual":float(np.max(np.abs(diff))/max(scale,1e-30)),
      "max_abs_Bdot_vs_spline":float(np.max(np.abs(Bd-Bspl))),
      "relative_Bdot_vs_spline":float(np.max(np.abs(Bd-Bspl))/max(np.max(np.abs(Bd)),1e-30)),
      "B_endpoint_values":[float(Bs[0]),float(Bs[-1])]
    }

class Stage215Tests(unittest.TestCase):
    def test_analytic_Bdot_matches_five_point_derivative(self):
        p=np.array([2.,0.,0.]); q=np.array([0.,1.,0.])
        sp=scalar_mode(np.linalg.norm(p)); sq=scalar_mode(np.linalg.norm(q))
        e=pol(p+q); t=.371; h=2e-4
        _,d=B_and_Bdot(t,p,q,sp,sq,e)
        vals=[B_and_Bdot(t+j*h,p,q,sp,sq,e)[0] for j in (-2,-1,1,2)]
        fd=(vals[0]-8*vals[1]+8*vals[2]-vals[3])/(12*h)
        self.assertLess(abs(d-fd)/max(abs(d),1e-30),2e-7)

    def test_report_both_triads_without_forcing_identity(self):
        for label,p,q in (
          ("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
          ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=residual_report(p,q,.01)
            print(label,r)
            self.assertTrue(np.isfinite(r["relative_residual"]))
            self.assertLess(r["relative_Bdot_vs_spline"],.02)

if __name__=="__main__":
    unittest.main(verbosity=2)
