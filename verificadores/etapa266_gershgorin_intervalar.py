#!/usr/bin/env python3
"""Etapa 266 — cotas de Gershgorin com aritmética intervalar ponta a ponta."""
import unittest
import mpmath as mp
from etapa264_hessiana_intervalar import hessian_interval
iv=mp.iv
iv.dps=40
def gershgorin_row_lower_bounds(matrix):
    bounds=[]
    for i in range(4):
        radius=iv.mpf(0)
        for j in range(4):
            if i!=j: radius += abs(matrix[i][j])
        bounds.append(matrix[i][i]-radius)
    return bounds
def certified_positive_from_gershgorin(matrix):
    bounds=gershgorin_row_lower_bounds(matrix)
    return all(bool(q.a>0) for q in bounds),bounds
class Etapa266DirectedGershgorinTests(unittest.TestCase):
    def test_identity_reference_has_unit_gershgorin_bound(self):
        matrix=hessian_interval(0,0,(0,0,0,0,0,0,0,0))
        ok,bounds=certified_positive_from_gershgorin(matrix)
        self.assertTrue(ok)
        for q in bounds:
            self.assertTrue(bool(q.a<=1)); self.assertTrue(bool(q.b>=1))
    def test_small_local_box_gets_positive_gershgorin_certificate(self):
        matrix=hessian_interval(-0.01,0.01,(-0.1,0.1,-0.1,0.1,-0.1,0.1,-0.1,0.1))
        ok,bounds=certified_positive_from_gershgorin(matrix)
        self.assertTrue(ok,[(str(q.a),str(q.b)) for q in bounds])
    def test_temporal_amplitude_box_from_stage265_is_certified(self):
        matrix=hessian_interval(-0.1,0.1,(-1,1,-1,1,-1,1,-1,1))
        ok,bounds=certified_positive_from_gershgorin(matrix)
        self.assertTrue(ok,[(str(q.a),str(q.b)) for q in bounds])
        self.assertTrue(all(bool(q.a>0) for q in bounds))
    def test_hessian_enclosures_are_symmetric(self):
        matrix=hessian_interval(-0.02,0.02,(-0.2,0.2,-0.2,0.2,-0.2,0.2,-0.2,0.2))
        for i in range(4):
            for j in range(4):
                self.assertTrue(bool(matrix[i][j].a==matrix[j][i].a))
                self.assertTrue(bool(matrix[i][j].b==matrix[j][i].b))
    def test_interval_operations_remain_interval_valued(self):
        matrix=hessian_interval(-0.02,0.02,(-0.2,0.2,-0.2,0.2,-0.2,0.2,-0.2,0.2))
        bounds=gershgorin_row_lower_bounds(matrix)
        self.assertTrue(all(hasattr(q,"_mpi_") for q in bounds))
        self.assertTrue(all(bool(q.a<=q.b) for q in bounds))
if __name__=="__main__":
    print("Etapa 266 — Gershgorin intervalar")
    for name,interval,box in (
        ("referência",(0,0),(0,0,0,0,0,0,0,0)),
        ("local",(-0.01,0.01),(-0.1,0.1,-0.1,0.1,-0.1,0.1,-0.1,0.1)),
        ("caixa-etapa265",(-0.1,0.1),(-1,1,-1,1,-1,1,-1,1)),
        ("ampla-inconclusiva",(-1,1),(-2,2,-2,2,-2,2,-2,2))):
        matrix=hessian_interval(*interval,box)
        ok,bounds=certified_positive_from_gershgorin(matrix)
        print(f"{name}: certificado={ok}; limites={[str(q) for q in bounds]}")
    unittest.main(verbosity=2)
