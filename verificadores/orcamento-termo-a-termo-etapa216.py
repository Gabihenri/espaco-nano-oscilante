#!/usr/bin/env python3
"""Etapa 216: orçamento termo a termo do resíduo ADM–ação."""
import runpy, unittest
import numpy as np

G=runpy.run_path("verificadores/kernels-Fourier-ADM-acao-etapa214.py")
D=runpy.run_path("verificadores/derivada-analitica-B-etapa215.py")
bg=G["bg"]; scalar_mode=G["scalar_mode"]; pol=G["pol"]
geometry_kernel=G["geometry_kernel"]; action_kernel=G["action_kernel"]
B_and_Bdot=D["B_and_Bdot"]; kap=G["kap"]

def budget(p,q,dt=.01):
    sp=scalar_mode(np.linalg.norm(p)); sq=scalar_mode(np.linalg.norm(q))
    e=pol(p+q); ts=np.arange(-3,3+dt/2,dt)
    geo=[]; act=[]; bd=[]
    for t in ts:
        geo.append(geometry_kernel(t,p,q,sp,sq,e))
        act.append(action_kernel(t,p,q,sp,sq,e))
        bd.append(B_and_Bdot(t,p,q,sp,sq,e)[1])
    geo=np.asarray(geo); act=np.asarray(act); bd=np.asarray(bd)
    aa=np.asarray([bg(t)[2] for t in ts])
    # Geometry kernels are already the three source terms (Lie, extrinsic, matter).
    gs=geo
    # Action kernels are A_direct, A_shift, A_grav, B; convert each to source units.
    fac=8*kap/aa**3
    ac=np.column_stack([fac*act[:,0],fac*act[:,1],fac*act[:,2],-fac*bd])
    total_g=gs.sum(axis=1)
    total_a=ac.sum(axis=1)
    # Direct matter / direct action is a separately established normalization control.
    direct_delta=gs[:,2]-ac[:,0]
    residual=total_g-total_a
    non_direct_delta=(gs[:,0]+gs[:,1])-(ac[:,1]+ac[:,2]+ac[:,3])
    scale=max(np.max(np.abs(total_g)),1e-30)
    return {
      "time":ts,"geometry":gs,"action":ac,
      "total_geometry":total_g,"total_action":total_a,
      "direct_delta":direct_delta,"residual":residual,
      "non_direct_delta":non_direct_delta,"scale":scale
    }

def report(label,p,q):
    r=budget(p,q)
    names_g=["Lie shift","produtos extrínsecos","matéria anisotrópica"]
    names_a=["vértice direto","matéria–shift","gravitação A","gravitação -dB/dt"]
    print("\n"+label)
    for i,n in enumerate(names_g):
        print("G",n,"max|.|",f"{np.max(np.abs(r['geometry'][:,i])):.9e}")
    for i,n in enumerate(names_a):
        print("A",n,"max|.|",f"{np.max(np.abs(r['action'][:,i])):.9e}")
    print("direct mismatch / scale",np.max(np.abs(r["direct_delta"]))/r["scale"])
    print("non-direct residual / scale",np.max(np.abs(r["non_direct_delta"]))/r["scale"])
    print("total residual / scale",np.max(np.abs(r["residual"]))/r["scale"])
    print("closure error",np.max(np.abs(r["residual"]-r["non_direct_delta"])))
    return r

class Stage216Tests(unittest.TestCase):
    def test_decomposition_closes_exactly(self):
        for p,q in ((np.array([2.,0.,0.]),np.array([0.,1.,0.])),
                    (np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=budget(p,q)
            self.assertLess(np.max(np.abs(r["residual"]-r["non_direct_delta"])),1e-18)
    def test_direct_vertex_is_independent_control(self):
        for p,q in ((np.array([2.,0.,0.]),np.array([0.,1.,0.])),
                    (np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=budget(p,q)
            self.assertLess(np.max(np.abs(r["direct_delta"]))/r["scale"],1e-10)
    def test_non_direct_residual_is_reported_not_tuned(self):
        for label,p,q in (("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
                          ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=report(label,p,q)
            self.assertTrue(np.isfinite(r["residual"]).all())
            self.assertGreater(np.max(np.abs(r["non_direct_delta"])),0.)

if __name__=="__main__":
    unittest.main(verbosity=2)
