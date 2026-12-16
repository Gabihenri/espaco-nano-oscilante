#!/usr/bin/env python3
"""Etapa 265 — diagnóstico de larguras e cotas de Gershgorin intervalares."""
import unittest
import mpmath as mp
from etapa264_hessiana_intervalar import hessian_interval

iv=mp.iv
iv.dps=40

def _bounds(q):
    return mp.mpf(q._mpi_[0]),mp.mpf(q._mpi_[1])

def _width(q):
    lo,hi=_bounds(q)
    return hi-lo

def _abs_upper(q):
    lo,hi=_bounds(q)
    return max(abs(lo),abs(hi))

def matrix_metrics(mat):
    widths=[[_width(mat[i][j]) for j in range(4)] for i in range(4)]
    max_width=max(v for row in widths for v in row)
    gersh=[]
    for i in range(4):
        diag=_bounds(mat[i][i])[0]
        radius=sum(_abs_upper(mat[i][j]) for j in range(4) if j!=i)
        gersh.append(diag-radius)
    return {"max_entry_width":max_width,"gershgorin_lower":min(gersh),
            "entry_widths":widths}

def amplitude_boxes(lo,hi,axis):
    mid=(lo+hi)/2
    boxes=[]
    for side in (0,1):
        b=[lo,hi]*4
        b[2*axis:2*axis+2]=[lo,mid] if side==0 else [mid,hi]
        boxes.append(tuple(b))
    return boxes

def temporal_partition(t0,t1,n):
    edges=[t0+(t1-t0)*i/n for i in range(n+1)]
    return list(zip(edges,edges[1:]))

class Etapa265SubdivisionTests(unittest.TestCase):
    def test_temporal_subdivision_does_not_worsen_max_width(self):
        box=(-1,1,-1,1,-1,1,-1,1)
        broad=matrix_metrics(hessian_interval(-0.1,0.1,box))
        refined=[matrix_metrics(hessian_interval(a,b,box))
                 for a,b in temporal_partition(-0.1,0.1,4)]
        self.assertLessEqual(max(m["max_entry_width"] for m in refined),
                             broad["max_entry_width"]+mp.mpf("1e-30"))

    def test_amplitude_subdivision_covers_parent_enclosure(self):
        parent=(-1,1,-1,1,-1,1,-1,1)
        parent_mat=hessian_interval(-0.02,0.02,parent)
        children=amplitude_boxes(-1,1,0)
        child_mats=[hessian_interval(-0.02,0.02,b) for b in children]
        for i in range(4):
            for j in range(4):
                plo,phi=_bounds(parent_mat[i][j])
                for child in child_mats:
                    clo,chi=_bounds(child[i][j])
                    self.assertTrue(plo<=clo and chi<=phi,(i,j,plo,phi,clo,chi))

    def test_metrics_are_finite_and_gershgorin_is_reported(self):
        mat=hessian_interval(-0.01,0.01,(-0.5,0.5,-0.5,0.5,-0.5,0.5,-0.5,0.5))
        metrics=matrix_metrics(mat)
        self.assertGreaterEqual(metrics["max_entry_width"],0)
        self.assertEqual(len(metrics["entry_widths"]),4)
        self.assertTrue(mp.isfinite(metrics["gershgorin_lower"]))

if __name__=="__main__":
    print("Etapa 265 — subdivisão intervalar e diagnóstico espectral")
    box=(-1,1,-1,1,-1,1,-1,1)
    for n in (1,2,4,8):
        values=[matrix_metrics(hessian_interval(a,b,box))
                for a,b in temporal_partition(-0.1,0.1,n)]
        print(f"células={n}; largura máxima={max(v['max_entry_width'] for v in values)}; "
              f"menor Gershgorin={min(v['gershgorin_lower'] for v in values)}")
    unittest.main(verbosity=2)
