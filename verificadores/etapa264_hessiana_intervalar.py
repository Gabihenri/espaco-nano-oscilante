#!/usr/bin/env python3
"""Etapa 264 — avaliação intervalar da Hessiana truncada QQQ+hQQ."""
import importlib.util
import unittest
from pathlib import Path
import mpmath as mp
import sympy as sp

iv=mp.iv
iv.dps=40
root=Path(__file__).parent
spec=importlib.util.spec_from_file_location("nano_model",root/"avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.py")
model=importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
spec2=importlib.util.spec_from_file_location("interval_bg",root/"etapa262_fundo_intervalar.py")
bgmod=importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(bgmod)

def _eval(expr, values):
    symbols=tuple(sorted(expr.free_symbols,key=str))
    if not symbols:
        return iv.mpf(str(expr))
    fn=sp.lambdify(symbols,expr,modules=[{"sqrt":iv.sqrt,"mpf":iv.mpf,"mpc":iv.mpc},"mpmath"])
    return fn(*(values[s] for s in symbols))

def _geometry(data,bg):
    values={model.a:bg["a"],model.pd:bg["pd"],model.H:bg["H"],model.kappa:iv.mpf(1)}
    return {key:_eval(data[key],values) for key in ("m","g1","g2","b")}

def hessian_interval(t0,t1,box):
    if len(box)!=8:
        raise ValueError("a caixa exige oito extremos")
    bg=bgmod.background_interval(t0,t1)
    x,y,z,h=[iv.mpf([box[2*i],box[2*i+1]]) for i in range(4)]
    A=bg["pd"]/(2*bg["H"])
    Wpot=bg["Vphi"]+bg["V"]*bg["pd"]/bg["H"]
    Qp=iv.mpf(1)/50*x
    Qq=-iv.mpf(3)/200*y
    Qr=iv.mpf(1)/100*z
    amps={model.a:bg["a"],model.H:bg["H"],model.kappa:iv.mpf(1),
          model.pd:bg["pd"],model.Vphi:bg["Vphi"],model.V:bg["V"],
          model.Vpp:bg["Vpp"],model.Vppp:bg["Vppp"],
          model.Acoef[0]:A,model.Acoef[1]:A,model.Acoef[2]:A,
          model.Qp:Qp,model.Qq:Qq,model.Qr:Qr}
    Ws=[[_eval(model.Wscalar[i,j],amps) for j in range(3)] for i in range(3)]
    gp=_geometry(model.geo_pq,bg)
    gq=_geometry(model.geo_qp,bg)
    Kp=bg["a"]**2/(2*bg["H"]*4)
    Kq=bg["a"]**2/(2*bg["H"])
    Wsub={model.Ap:A,model.Aq:A,model.Kp:Kp,model.Kq:Kq,
          model.Wp:Wpot,model.Wq:Wpot,
          model.m1:gp["m"],model.m2:gq["m"],
          model.g11:gp["g1"],model.g12:gq["g1"],
          model.g21:gp["g2"],model.g22:gq["g2"],
          model.b1:gp["b"],model.b2:gq["b"],
          model.pd:bg["pd"],model.hr:iv.mpf(1)/125*h,
          model.Qp:Qp,model.Qq:Qq}
    Wh=[[_eval(model.Whqq[i,j],Wsub) for j in range(4)] for i in range(4)]
    out=[]
    for i in range(4):
        row=[]
        for j in range(4):
            free=bg["a"]**3 if i==j and i<3 else (bg["a"]**3/16 if i==j==3 else iv.mpf(0))
            scalar=Ws[i][j] if i<3 and j<3 else iv.mpf(0)
            scale=(4 if i==3 else 1)*(4 if j==3 else 1)
            row.append(scale*(free+(scalar+Wh[i][j])/iv.sqrt(2)))
        out.append(row)
    return out

class Etapa264IntervalHessianTests(unittest.TestCase):
    def test_reference_identity_is_enclosed(self):
        mat=hessian_interval(0,0,(0,0,0,0,0,0,0,0))
        for i in range(4):
            for j in range(4):
                target=1 if i==j else 0
                self.assertTrue(bool(mat[i][j].a<=target))
                self.assertTrue(bool(mat[i][j].b>=target),(i,j,mat[i][j]))
    def test_temporal_cell_contains_reference_matrix(self):
        mat=hessian_interval(-mp.mpf("0.01"),mp.mpf("0.01"),(-1,1,-1,1,-1,1,-1,1))
        for i in range(4):
            for j in range(4):
                target=1 if i==j else 0
                self.assertTrue(bool(mat[i][j].a<=target))
                self.assertTrue(bool(mat[i][j].b>=target))
    def test_enclosure_contains_independent_point_evaluations(self):
        box=(-1,1,-1,1,-1,1,-1,1)
        enclosure=hessian_interval(-0.01,0.01,box)
        for tval,amps in ((-0.005,(0.5,-0.3,0.7,-0.8)),
                          (0.0,(-1.0,1.0,-0.5,0.25)),
                          (0.007,(0.2,0.4,-0.9,0.6))):
            _,raw,_,_=model.hessian_at_independent_amplitudes(tval,amps)
            scales=(1.0,1.0,1.0,4.0)
            for i in range(4):
                for j in range(4):
                    point=iv.mpf(str(float(raw[i,j])*scales[i]*scales[j]))
                    self.assertTrue(bool(enclosure[i][j].a<=point),
                                    (tval,amps,i,j,enclosure[i][j],point))
                    self.assertTrue(bool(enclosure[i][j].b>=point),
                                    (tval,amps,i,j,enclosure[i][j],point))
    def test_matrix_entries_are_ordered_intervals(self):
        mat=hessian_interval(-1,1,(-2,2,-2,2,-2,2,-2,2))
        for row in mat:
            for entry in row:
                self.assertTrue(bool(entry.a<=entry.b))
    def test_rejects_malformed_amplitude_box(self):
        with self.assertRaises(ValueError):
            hessian_interval(0,0,(0,1,0,1))
if __name__=="__main__":
    print("Etapa 264 — avaliação intervalar da Hessiana truncada")
    unittest.main(verbosity=2)
