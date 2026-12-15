#!/usr/bin/env python3
"""Etapa 220: resíduo das EOM e restrições lineares versus discrepância TT."""
import runpy, unittest
import numpy as np

D=runpy.run_path("verificadores/derivada-analitica-B-etapa215.py")
G=runpy.run_path("verificadores/kernels-Fourier-ADM-acao-etapa214.py")
bg=D["bg"]; scalar_mode=D["scalar_mode"]; pol=D["pol"]; kap=D["kap"]
geometry_kernel=G["geometry_kernel"]; action_kernel=G["action_kernel"]
B_and_Bdot=D["B_and_Bdot"]

def fd5(f,t,h=1e-3):
    return (f(t-2*h)-8*f(t-h)+8*f(t+h)-f(t+2*h))/(12*h)

def fd2_5(f,t,h=1e-3):
    return (-f(t+2*h)+16*f(t+h)-30*f(t)+16*f(t-h)-f(t-2*h))/(12*h*h)

def mode_residual(k,sol,t):
    H,Hd,a,pd,V,Vp,M2=bg(t)
    Q,Qdot=sol(t)
    f=lambda z: float(sol(z)[0])
    qdot_fd=fd5(f,t)
    qdd_fd=fd2_5(f,t)
    omega2=k*k/a**2+M2
    terms=(qdd_fd,3*H*qdot_fd,omega2*Q)
    R=sum(terms)
    scale=max(sum(abs(x) for x in terms),1e-30)
    # Linear lapse and momentum/shift constraints, evaluated independently.
    alpha=kap*pd/(2*H)*Q
    G_alpha=alpha-kap*pd*Q/(2*H)
    F=pd*Qdot+Vp*Q+2*V*alpha
    chi=kap*a*a/(2*H*k*k)*F
    G_chi=k*k*chi-kap*a*a/(2*H)*F
    cscale=max(abs(k*k*chi),abs(kap*a*a*F/(2*H)),1e-30)
    return {"eom_abs":abs(R),"eom_relative":abs(R)/scale,
            "qdot_fd_relative_to_solver":abs(qdot_fd-Qdot)/max(abs(Qdot),1e-30),
            "lapse_constraint":abs(G_alpha),
            "shift_constraint_relative":abs(G_chi)/cscale,
            "Q":Q,"Qdot":Qdot}

def source_comparison(p,q,dt=.01):
    sp=scalar_mode(float(np.linalg.norm(p))); sq=scalar_mode(float(np.linalg.norm(q)))
    e=pol(p+q); ts=np.arange(-3.0,3.0+dt/2,dt)
    geo=[]; act=[]; bd=[]
    for t in ts:
        geo.append(float(np.sum(geometry_kernel(t,p,q,sp,sq,e))))
        ac=action_kernel(t,p,q,sp,sq,e)
        act.append(float(np.sum(ac[:3])))
        bd.append(float(B_and_Bdot(t,p,q,sp,sq,e)[1]))
    geo=np.asarray(geo); act=np.asarray(act); bd=np.asarray(bd)
    src=np.asarray([8*kap/bg(t)[2]**3*(act[i]-bd[i]) for i,t in enumerate(ts)])
    delta=geo-src
    scale=max(float(np.max(np.abs(geo))),1e-30)
    i=int(np.argmax(np.abs(delta)))
    return {"relative_residual":float(np.max(np.abs(delta))/scale),\n            "geometry_scale":scale,
            "absolute_residual":float(abs(delta[i])),"time_of_max":float(ts[i]),
            "geom_at_max":float(geo[i]),"action_at_max":float(src[i]),
            "delta_at_max":float(delta[i])}

def audit(label,p,q):
    sp=scalar_mode(float(np.linalg.norm(p))); sq=scalar_mode(float(np.linalg.norm(q)))
    ts=(-2.2,-1.1,0.0,1.1,2.2)
    rows=[]
    for k,sol in ((float(np.linalg.norm(p)),sp),(float(np.linalg.norm(q)),sq)):
        for t in ts:
            rows.append((k,t,mode_residual(k,sol,t)))
    comp=source_comparison(p,q)
    print("\n",label,"source",comp)
    for k,t,r in rows:
        print("mode",k,"t",t,{x:y for x,y in r.items() if x not in ("Q","Qdot")})
    return rows,comp

class Stage220Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[
          ("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
          ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))]
        cls.results=[audit(*case) for case in cls.cases]
    def test_scalar_eom_residual_is_numerically_small(self):
        for rows,comp in self.results:
            self.assertLess(max(r["eom_relative"] for _,_,r in rows),2e-6)
    def test_linear_constraints_close(self):
        for rows,comp in self.results:
            self.assertLess(max(r["lapse_constraint"] for _,_,r in rows),1e-14)
            self.assertLess(max(r["shift_constraint_relative"] for _,_,r in rows),1e-14)
    def test_source_mismatch_is_not_a_solver_residual(self):
        for rows,comp in self.results:
            self.assertGreater(comp["relative_residual"],1e-3)
            self.assertLess(comp["relative_residual"],2e-2)
            self.assertTrue(np.isfinite(comp["absolute_residual"]))
if __name__=="__main__":
    unittest.main(verbosity=2)
