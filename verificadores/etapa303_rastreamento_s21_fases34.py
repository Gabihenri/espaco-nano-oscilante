#!/usr/bin/env python3
"""Etapa 303 — rastreamento da árvore adaptativa e confronto com cover_phase."""
import importlib.util
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
spec=importlib.util.spec_from_file_location("etapa283",ROOT/"etapa283_fase_ciclica.py")
stage=importlib.util.module_from_spec(spec)
sys.modules["etapa283"]=stage
spec.loader.exec_module(stage)
stage.SCALE=21
DEPTH=10
PHASES=(3,4)
RESULTS={}

def traced_cover_phase(t0,t1,scale,phase,root_index,max_depth=DEPTH):
    """Replica instrumentada da recursão; mantém o mesmo critério de seleção."""
    if phase not in range(5):
        raise ValueError("fase deve estar entre 0 e 4")
    from flint import ctx
    ctx.dps=stage.PRECISION
    initial=tuple(v*Fraction(scale) for v in stage.arbmod.AMPLITUDES)
    certified=[]
    unresolved=[]
    node_depths=Counter()
    leaf_depths=Counter()
    split_coordinates=Counter()
    calls=[0]
    original=stage.arbmod.certify_cell
    def counted(*args,**kwargs):
        calls[0]+=1
        return original(*args,**kwargs)
    stage.arbmod.certify_cell=counted
    try:
        def visit(a,b,box,depth,evaluation=None):
            node_depths[depth]+=1
            ok,bounds=evaluation if evaluation is not None else stage.arbmod.certify_cell(a,b,box)
            if ok:
                certified.append(bounds)
                leaf_depths[depth]+=1
                return
            if depth>=max_depth:
                unresolved.append((a,b,box))
                leaf_depths[depth]+=1
                return
            coords=sorted((phase+root_index+depth+j)%5 for j in range(3))
            candidates=[]
            for coordinate in coords:
                children=stage.adaptive.split_candidate(a,b,box,coordinate)
                evaluated=[stage.arbmod.certify_cell(*child) for child in children]
                score=min(min(v.lower() for v in child_bounds)
                          for child_ok,child_bounds in evaluated)
                candidates.append((score,coordinate,children,evaluated))
            _,chosen_coordinate,chosen,evaluations=max(
                candidates,key=lambda item:(item[0],-item[1]))
            split_coordinates[chosen_coordinate]+=1
            for child,result in zip(chosen,evaluations):
                visit(*child,depth+1,evaluation=result)
        visit(Fraction(t0),Fraction(t1),initial,0)
    finally:
        stage.arbmod.certify_cell=original
    lowers=[v.lower() for bounds in certified for v in bounds]
    return {
        "complete":not unresolved,
        "certified":len(certified),
        "unresolved":len(unresolved),
        "minimum":min(lowers) if lowers else None,
        "max_depth_reached":max(node_depths,default=0),
        "node_depth_histogram":dict(sorted(node_depths.items())),
        "leaf_depth_histogram":dict(sorted(leaf_depths.items())),
        "split_coordinate_counts":dict(sorted(split_coordinates.items())),
        "certify_calls":calls[0],
    }

def audit(phase):
    rows=[]
    for i,(a,b) in enumerate(stage.arbmod.partition(-1,1,stage.NCELLS)):
        baseline,baseline_calls=stage.count_calls(
            lambda a=a,b=b,i=i:stage.cover_phase(a,b,stage.SCALE,phase,i,max_depth=DEPTH))
        traced=traced_cover_phase(a,b,stage.SCALE,phase,i,max_depth=DEPTH)
        for key in ("complete","certified","unresolved","minimum"):
            if baseline[key]!=traced[key]:
                raise AssertionError(
                    f"divergência fase={phase}, raiz={i}, campo={key}: "
                    f"{baseline[key]} != {traced[key]}")
        if baseline_calls!=traced["certify_calls"]:
            raise AssertionError(
                f"divergência de chamadas fase={phase}, raiz={i}: "
                f"{baseline_calls} != {traced['certify_calls']}")
        rows.append(traced)
    node_hist=Counter()
    leaf_hist=Counter()
    split_hist=Counter()
    for row in rows:
        node_hist.update(row["node_depth_histogram"])
        leaf_hist.update(row["leaf_depth_histogram"])
        split_hist.update(row["split_coordinate_counts"])
    return {
        "roots":len(rows),
        "covered":sum(r["complete"] for r in rows),
        "pending_roots":[i for i,r in enumerate(rows) if not r["complete"]],
        "certified":sum(r["certified"] for r in rows),
        "unresolved":sum(r["unresolved"] for r in rows),
        "minimum":min((r["minimum"] for r in rows if r["minimum"] is not None),default=None),
        "certify_calls":sum(r["certify_calls"] for r in rows),
        "max_depth_reached":max(r["max_depth_reached"] for r in rows),
        "node_depth_histogram":dict(sorted(node_hist.items())),
        "leaf_depth_histogram":dict(sorted(leaf_hist.items())),
        "split_coordinate_counts":dict(sorted(split_hist.items())),
        "per_root":[{k:r[k] for k in ("max_depth_reached","certified","unresolved",
          "certify_calls","node_depth_histogram","leaf_depth_histogram",
          "split_coordinate_counts")} for r in rows],
    }

def run():
    for phase in PHASES:
        result=audit(phase)
        RESULTS[phase]=result
        print(f"fase={phase}; raízes={result['roots']}; cobertura={result['covered']}/16; "
              f"certificadas={result['certified']}; inconclusivas={result['unresolved']}; "
              f"chamadas={result['certify_calls']}; profundidade_real={result['max_depth_reached']}; "
              f"nós_por_profundidade={result['node_depth_histogram']}; "
              f"folhas_por_profundidade={result['leaf_depth_histogram']}; "
              f"divisões_por_coordenada={result['split_coordinate_counts']}")
        for i,row in enumerate(result["per_root"]):
            print(f"fase={phase}; macrocélula={i}; profundidade={row['max_depth_reached']}; "
                  f"folhas_certificadas={row['certified']}; inconclusivas={row['unresolved']}; "
                  f"chamadas={row['certify_calls']}; folhas={row['leaf_depth_histogram']}")

class Etapa302Tests(unittest.TestCase):
    def test_selected_phases_are_audited(self):
        self.assertEqual(set(RESULTS),set(PHASES))
    def test_trace_matches_original_cover_phase(self):
        for result in RESULTS.values():
            self.assertEqual(result["covered"]+len(result["pending_roots"]),16)
            self.assertEqual(result["covered"],16)
            self.assertEqual(result["unresolved"],0)
    def test_depth_histograms_are_consistent(self):
        for result in RESULTS.values():
            self.assertLessEqual(result["max_depth_reached"],DEPTH)
            self.assertEqual(sum(result["node_depth_histogram"].values()),
                             sum(result["leaf_depth_histogram"].values())+
                             sum(result["split_coordinate_counts"].values()))
            self.assertEqual(sum(result["leaf_depth_histogram"].values()),
                             result["certified"]+result["unresolved"])
    def test_every_root_has_a_trace(self):
        for result in RESULTS.values():
            self.assertEqual(len(result["per_root"]),16)
            self.assertTrue(all(r["max_depth_reached"]<=DEPTH for r in result["per_root"]))
    def test_split_coordinates_are_valid(self):
        for result in RESULTS.values():
            self.assertTrue(set(result["split_coordinate_counts"]).issubset(set(range(5))))

if __name__=="__main__":
    print("Etapa 303 — rastreamento da árvore adaptativa; s=21; fases 3 e 4; limite 10")
    run()
    unittest.main(verbosity=2)

# Execução acionada por commit posterior à inclusão do workflow Etapa 303.

# Revisão de acionamento do workflow Etapa 303.

# Acionamento da CI após correção do caminho do verificador no workflow.
