#!/usr/bin/env python3
"""Etapa 217: confronto pareado dos blocos não diretos ADM e ação."""
import runpy, unittest
import numpy as np
G=runpy.run_path("verificadores/kernels-Fourier-ADM-acao-etapa214.py")
D=runpy.run_path("verificadores/derivada-analitica-B-etapa215.py")
bg=G["bg"]; scalar_mode=G["scalar_mode"]; pol=G["pol"]; kap=G["kap"]
geometry_kernel=G["geometry_kernel"]; action_kernel=G["action_kernel"]
B_and_Bdot=D["B_and_Bdot"]

def paired(p,q,dt=.01):
    sp=scalar_mode(np.linalg.norm(p)); sq=scalar_mode(np.linalg.norm(q))
    e=pol(p+q); ts=np.arange(-3,3+dt/2,dt)
    geo=[]; act=[]; bdot=[]
    for t in ts:
        geo.append(geometry_kernel(t,p,q,sp,sq,e))
        act.append(action_kernel(t,p,q,sp,sq,e))
        bdot.append(B_and_Bdot(t,p,q,sp,sq,e)[1])
    geo=np.asarray(geo); act=np.asarray(act); bdot=np.asarray(bdot)
    a=np.asarray([bg(t)[2] for t in ts])
    fac=8*kap/a**3
    # Put all terms in the same canonical tensor-source units.
    G_lie,G_ext,G_mat=geo.T
    A_dir=fac*act[:,0]
    A_shift=fac*act[:,1]
    A_grav=fac*act[:,2]
    minus_Bdot=-fac*bdot
    d_direct=G_mat-A_dir
    d_lie=G_lie-A_shift
    d_ext=G_ext-(A_grav+minus_Bdot)
    d_total=(G_lie+G_ext+G_mat)-(A_dir+A_shift+A_grav+minus_Bdot)
    scale=max(float(np.max(np.abs(G_lie+G_ext+G_mat))),1e-30)
    def stats(x):
        i=int(np.argmax(np.abs(x)))
        return {"max_abs":float(abs(x[i])),"time":float(ts[i]),
                "signed_at_max":float(x[i]),"relative_to_geom_scale":float(abs(x[i])/scale)}
    return {"time":ts,"scale":scale,"terms":{"G_lie":G_lie,"G_ext":G_ext,"G_mat":G_mat,
      "A_dir":A_dir,"A_shift":A_shift,"A_grav":A_grav,"minus_Bdot":minus_Bdot},
      "d_direct":d_direct,"d_lie":d_lie,"d_ext":d_ext,"d_total":d_total,
      "stats":{"direct":stats(d_direct),"Lie_minus_shift":stats(d_lie),
       "extrinsic_minus_gravity":stats(d_ext),"total":stats(d_total)},
      "closure":float(np.max(np.abs(d_total-(d_direct+d_lie+d_ext))))}

def show(label,p,q):
    r=paired(p,q)
    print("\n"+label)
    for k,v in r["stats"].items(): print(k,v)
    print("closure",r["closure"])
    # Simultaneous signed decomposition at the time of the total maximum.
    i=int(np.argmax(np.abs(r["d_total"])))
    print("at_total_peak",{"t":float(r["time"][i]),"d_direct":float(r["d_direct"][i]),
      "d_lie":float(r["d_lie"][i]),"d_ext":float(r["d_ext"][i]),
      "d_total":float(r["d_total"][i])})
    return r

class Stage217Tests(unittest.TestCase):
    def test_paired_decomposition_closes(self):
        for p,q in ((np.array([2.,0.,0.]),np.array([0.,1.,0.])),
                    (np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=paired(p,q)
            self.assertLess(r["closure"],1e-18)
    def test_direct_pair_remains_machine_precision(self):
        for p,q in ((np.array([2.,0.,0.]),np.array([0.,1.,0.])),
                    (np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=paired(p,q)
            self.assertLess(r["stats"]["direct"]["relative_to_geom_scale"],1e-10)
    def test_pairwise_residuals_are_reported_without_cancellation_tuning(self):
        for label,p,q in (("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
                          ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            r=show(label,p,q)
            self.assertTrue(np.isfinite(r["d_total"]).all())
            self.assertGreater(r["stats"]["Lie_minus_shift"]["max_abs"],0.)
            self.assertGreater(r["stats"]["extrinsic_minus_gravity"]["max_abs"],0.)

if __name__=="__main__":
    unittest.main(verbosity=2)
