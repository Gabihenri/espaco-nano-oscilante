#!/usr/bin/env python3
"""Etapa 213: diagnóstico por blocos da discrepância ADM-ação."""
import runpy, unittest, numpy as np
from scipy.interpolate import CubicSpline

BASE=runpy.run_path("verificadores/comparacao-ADM-acao-etapa212.py")
bg=BASE["bg"]; compare=BASE["compare"]; scalar_mode=BASE["scalar_mode"]
geom_source=BASE["geom_source"]; action_coeffs=BASE["action_coeffs"]
plus=BASE["plus_polarization"]; fields=BASE["scalar_fields"]
N=BASE["N"]; Xg=BASE["Xg"]; Yg=BASE["Yg"]; kap=BASE["kap"]
p90=np.array([2.,0.,0.]); q90=np.array([0.,1.,0.])
p45=np.array([2.,0.,0.]); q45=np.array([1.,1.,0.])

def audit(p,q,dt=.02):
    sp=scalar_mode(np.linalg.norm(p)); sq=scalar_mode(np.linalg.norm(q))
    e=plus(p+q); ts=np.arange(-3,3+dt/2,dt)
    gp=np.array([geom_source(t,p,q,sp,sq,e) for t in ts])
    ac=np.array([action_coeffs(t,p,q,sp,sq,e) for t in ts])
    aa=np.array([bg(t)[2] for t in ts])
    # The four action pieces after conversion to tensor-equation source.
    direct=8*kap*ac[:,0]/aa**3
    shift=8*kap*ac[:,1]/aa**3
    grav_static=8*kap*ac[:,2]/aa**3
    grav_velocity=-8*kap*CubicSpline(ts,ac[:,3]).derivative()(ts)/aa**3
    # Test all natural block assignments, without fitting a coefficient.
    candidates={
      "Lie_vs_shift":(gp[:,0],shift),
      "Lie_vs_shift_plus_static_gravity":(gp[:,0],shift+grav_static),
      "extrinsic_vs_velocity_gravity":(gp[:,1],grav_velocity),
      "extrinsic_vs_static_plus_velocity":(gp[:,1],grav_static+grav_velocity),
      "Lie_plus_extrinsic_vs_all_nondirect":(gp[:,0]+gp[:,1],shift+grav_static+grav_velocity),
      "total":(gp.sum(axis=1),direct+shift+grav_static+grav_velocity),
    }
    out={}
    for name,(x,y) in candidates.items():
        scale=max(float(np.max(np.abs(y))),1e-30)
        out[name]=float(np.max(np.abs(x-y))/scale)
    # Refine temporal sampling to distinguish algebraic mismatch from d/dt interpolation.
    if dt>.01001:
        fine=audit(p,q,dt/2)
        out["dt_refinement_total_change"]=float(abs(fine["total"]-out["total"]))
        out["dt_refinement_velocity_change"]=float(abs(fine["extrinsic_vs_velocity_gravity"]-out["extrinsic_vs_velocity_gravity"]))
    return out

class Stage213Tests(unittest.TestCase):
    def test_report_block_diagnostics(self):
        for name,p,q in (("90deg",p90,q90),("45deg",p45,q45)):
            result=audit(p,q,.02)
            print(name,result)
            self.assertTrue(all(np.isfinite(v) for v in result.values()))
    def test_matter_direct_remains_control(self):
        for p,q in ((p90,q90),(p45,q45)):
            r=compare(p,q,.02)
            self.assertLess(r["direct_kernel_error"],1e-9)

if __name__=="__main__":
    unittest.main(verbosity=2)
