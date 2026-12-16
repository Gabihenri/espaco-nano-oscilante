#!/usr/bin/env python3
"""Etapa 275 — sensibilidade da cobertura conjunta à ordem de bisseção."""
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

from flint import ctx

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("etapa268", ROOT / "etapa268_auditoria_arb.py")
etapa268 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(etapa268)

BASE_SCHEDULE = (0, 1, 2, 3, 4)  # tempo, x, y, z, h

def split_box(box, coordinate):
    if len(box) != 8 or coordinate not in range(1, 5):
        raise ValueError("coordenada de amplitude deve estar entre 1 e 4")
    dim = coordinate - 1
    lo, hi = Fraction(box[2*dim]), Fraction(box[2*dim+1])
    mid = (lo + hi) / 2
    left, right = list(box), list(box)
    left[2*dim+1], right[2*dim] = mid, mid
    return tuple(left), tuple(right)

def split_time(t0, t1):
    t0, t1 = Fraction(t0), Fraction(t1)
    if t0 >= t1:
        raise ValueError("intervalo temporal precisa ter largura positiva")
    mid = (t0+t1)/2
    return (t0,mid),(mid,t1)

def ordered_cover(t0, t1, scale, schedule=BASE_SCHEDULE,
                  precision=70, max_depth=10):
    """Certifica folhas usando uma permutação fixa das cinco coordenadas."""
    schedule = tuple(schedule)
    if len(schedule) != 5 or set(schedule) != set(range(5)):
        raise ValueError("schedule deve ser uma permutação de 0,1,2,3,4")
    ctx.dps = precision
    s = Fraction(scale)
    initial = tuple(v*s for v in etapa268.AMPLITUDES)
    certified, unresolved = [], []

    def visit(a, b, box, depth):
        ok, bounds = etapa268.certify_cell(a, b, box)
        if ok:
            certified.append(bounds)
            return
        if depth >= max_depth:
            unresolved.append((a,b,box))
            return
        coordinate = schedule[depth % 5]
        if coordinate == 0:
            (a0,b0),(a1,b1) = split_time(a,b)
            visit(a0,b0,box,depth+1)
            visit(a1,b1,box,depth+1)
        else:
            left,right = split_box(box,coordinate)
            visit(a,b,left,depth+1)
            visit(a,b,right,depth+1)

    visit(Fraction(t0), Fraction(t1), initial, 0)
    lowers = [v for bounds in certified for v in bounds]
    return {
        "complete": not unresolved,
        "certified": len(certified),
        "unresolved": len(unresolved),
        "minimum": min(lowers) if lowers else None,
    }

def audit_schedule(scale, schedule, ncells=16, max_depth=10):
    rows = [ordered_cover(a,b,scale,schedule,max_depth=max_depth)
            for a,b in etapa268.partition(-1,1,ncells)]
    minima = [r["minimum"] for r in rows if r["minimum"] is not None]
    return {
        "schedule": tuple(schedule), "scale": scale,
        "covered": sum(r["complete"] for r in rows),
        "certified": sum(r["certified"] for r in rows),
        "unresolved": sum(r["unresolved"] for r in rows),
        "minimum": min(minima) if minima else None,
    }

class Etapa275ScheduleTests(unittest.TestCase):
    def test_base_schedule_contains_each_coordinate_once(self):
        self.assertEqual(set(BASE_SCHEDULE), set(range(5)))
        self.assertEqual(len(BASE_SCHEDULE), 5)

    def test_all_cyclic_rotations_are_valid_permutations(self):
        rotations = [BASE_SCHEDULE[i:] + BASE_SCHEDULE[:i] for i in range(5)]
        self.assertEqual(len({tuple(r) for r in rotations}), 5)
        self.assertTrue(all(set(r) == set(range(5)) for r in rotations))

    def test_amplitude_split_is_exact(self):
        box=(-2,2,-3,3,-4,4,-5,5)
        left,right=split_box(box,3)
        self.assertEqual(left[5],right[4])
        self.assertEqual(left[4],-4)
        self.assertEqual(left[5],0)
        self.assertEqual(right[4],0)
        self.assertEqual(right[5],4)

    def test_time_split_is_exact(self):
        (a,b),(c,d)=split_time(-1,1)
        self.assertEqual((a,b,c,d),(Fraction(-1),Fraction(0),Fraction(0),Fraction(1)))

    def test_invalid_schedule_is_rejected(self):
        with self.assertRaises(ValueError):
            ordered_cover(-1,1,8,schedule=(0,1,2,3,3),max_depth=0)

    def test_reference_box_certifies_without_subdivision(self):
        result=ordered_cover(0,0,4,max_depth=0)
        self.assertTrue(result["complete"])
        self.assertEqual(result["certified"],1)

    def test_unresolved_leaf_is_not_relabelled(self):
        result=ordered_cover(-1,1,16,max_depth=0)
        self.assertFalse(result["complete"])
        self.assertEqual(result["unresolved"],1)

if __name__ == "__main__":
    print("Etapa 275 — sensibilidade à ordem de bisseção")
    rotations = [BASE_SCHEDULE[i:] + BASE_SCHEDULE[:i] for i in range(5)]
    for scale in (12,16):
        for schedule in rotations:
            r = audit_schedule(scale,schedule,ncells=16,max_depth=10)
            print(f"s={scale}; ordem={''.join(map(str,schedule))}; "
                  f"macrocélulas={r['covered']}/16; folhas certificadas={r['certified']}; "
                  f"inconclusivas={r['unresolved']}; menor limite={r['minimum']}")
    unittest.main(verbosity=2)
