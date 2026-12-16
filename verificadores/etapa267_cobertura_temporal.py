#!/usr/bin/env python3
"""Etapa 267 — cobertura temporal por caixas intervalares e Gershgorin."""
import unittest
import mpmath as mp
from etapa266_gershgorin_intervalar import certified_positive_from_gershgorin
from etapa264_hessiana_intervalar import hessian_interval

iv=mp.iv
iv.dps=40
AMPLITUDES=(-1,1,-1,1,-1,1,-1,1)

def temporal_cells(t0,t1,n):
    edges=[t0+(t1-t0)*i/n for i in range(n+1)]
    return list(zip(edges[:-1],edges[1:]))

def certify_partition(t0,t1,n):
    results=[]
    for left,right in temporal_cells(t0,t1,n):
        matrix=hessian_interval(left,right,AMPLITUDES)
        ok,bounds=certified_positive_from_gershgorin(matrix)
        results.append((left,right,ok,bounds))
    return results

class Etapa267TemporalCoverageTests(unittest.TestCase):
    def test_partition_is_ordered_and_covers_requested_interval(self):
        cells=temporal_cells(-1,1,16)
        self.assertEqual(cells[0][0],-1)
        self.assertEqual(cells[-1][1],1)
        for (a,b),(c,d) in zip(cells,cells[1:]):
            self.assertEqual(b,c)
            self.assertLess(a,b)

    def test_each_cell_in_16_way_partition_has_positive_certificate(self):
        results=certify_partition(-1,1,16)
        failures=[(a,b,[str(q.a) for q in bounds])
                  for a,b,ok,bounds in results if not ok]
        self.assertFalse(failures,failures)

    def test_refinement_does_not_drop_temporal_coverage(self):
        for n in (1,2,4,8,16):
            cells=temporal_cells(-1,1,n)
            self.assertEqual(len(cells),n)
            self.assertEqual(cells[0][0],-1)
            self.assertEqual(cells[-1][1],1)

if __name__=="__main__":
    print("Etapa 267 — cobertura temporal certificada")
    for n in (1,2,4,8,16):
        results=certify_partition(-1,1,n)
        failed=sum(not ok for _,_,ok,_ in results)
        lower=min(str(q.a) for _,_,_,bounds in results for q in bounds)
        print(f"células={n}; falhas={failed}; menor limite inferior={lower}")
    unittest.main(verbosity=2)
