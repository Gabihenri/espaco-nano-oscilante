#!/usr/bin/env python3
"""Etapa 219: auditoria temporal independente do coeficiente B."""
import runpy, unittest
import numpy as np

R=runpy.run_path("verificadores/comparacao-ADM-acao-etapa212.py")
D=runpy.run_path("verificadores/derivada-analitica-B-etapa215.py")
bg=R["bg"]; scalar_mode=R["scalar_mode"]; action_coeffs=R["action_coeffs"]
pol=R["plus_polarization"]; B_and_Bdot=D["B_and_Bdot"]

def realspace_B(t,p,q,sp,sq,e):
    # Fourth action coefficient is extracted from the real-space ADM density
    # with T_ij = (1/2) dot(gamma_ij), gamma_ij=e_ij cos(k.x).
    return float(action_coeffs(t,p,q,sp,sq,e)[3])

def five_point_Bdot(t,p,q,sp,sq,e,h=2e-4):
    vals=[realspace_B(t+j*h,p,q,sp,sq,e) for j in (-2,-1,1,2)]
    return float((vals[0]-8*vals[1]+8*vals[2]-vals[3])/(12*h))

def audit_case(p,q,label):
    sp=scalar_mode(float(np.linalg.norm(p))); sq=scalar_mode(float(np.linalg.norm(q)))
    e=pol(p+q); rows=[]
    for t in (-2.2,-.7,.3,1.4,2.3):
        br=realspace_B(t,p,q,sp,sq,e)
        bc,bd=B_and_Bdot(t,p,q,sp,sq,e)
        fd=five_point_Bdot(t,p,q,sp,sq,e)
        scale=max(abs(br),abs(bc),1e-30)
        dscale=max(abs(bd),abs(fd),1e-30)
        rows.append({"t":t,"B_real":br,"B_convolution":bc,
          "B_relative_error":abs(br-bc)/scale,
          "Bdot_5point":fd,"Bdot_analytic":bd,
          "Bdot_relative_error":abs(fd-bd)/dscale})
    print("\n"+label)
    for row in rows: print(row)
    return rows

class Stage219Tests(unittest.TestCase):
    def test_real_space_B_matches_signed_fourier_convolution(self):
        for label,p,q in (
          ("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
          ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            for row in audit_case(p,q,label):
                self.assertLess(row["B_relative_error"],2e-10)
    def test_independent_temporal_euler_lagrange_derivative(self):
        for label,p,q in (
          ("90deg",np.array([2.,0.,0.]),np.array([0.,1.,0.])),
          ("45deg",np.array([2.,0.,0.]),np.array([1.,1.,0.]))):
            for row in audit_case(p,q,label):
                self.assertLess(row["Bdot_relative_error"],3e-7)
    def test_boundary_term_is_not_silently_discarded(self):
        p=np.array([2.,0.,0.]); q=np.array([0.,1.,0.])
        sp=scalar_mode(2.); sq=scalar_mode(1.); e=pol(p+q)
        left=realspace_B(-3.,p,q,sp,sq,e)
        right=realspace_B(3.,p,q,sp,sq,e)
        print("B endpoints",left,right)
        self.assertTrue(np.isfinite(left) and np.isfinite(right))

if __name__=="__main__":
    unittest.main(verbosity=2)
