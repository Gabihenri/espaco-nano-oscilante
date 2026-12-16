#!/usr/bin/env python3
"""Etapa 307 — diagnóstico quantitativo dos gaps e escolhas adaptativas em s=21."""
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
PHASES=(0,1,2,3,4)
RESULTS={}

def width(value):
    return value[1]-value[0]

def traced_cover_phase(t0,t1,scale,phase,root_index,max_depth=DEPTH):
    """Replica a recursão e registra folhas, caixas e decisões locais."""
    if phase not in range(5):
        raise ValueError("fase deve estar entre 0 e 4")
    from flint import ctx
    ctx.dps=stage.PRECISION
    initial=tuple(v*Fraction(scale) for v in stage.arbmod.AMPLITUDES)
    leaves=[]
    unresolved=[]
    node_depths=Counter()
    split_coordinates=Counter()
    split_decisions=[]
    calls=[0]
    original=stage.arbmod.certify_cell
    def counted(*args,**kwargs):
        calls[0]+=1
        return original(*args,**kwargs)
    stage.arbmod.certify_cell=counted
    try:
        def visit(a,b,box,depth,evaluation=None,path=()):
            node_depths[depth]+=1
            ok,bounds=evaluation if evaluation is not None else stage.arbmod.certify_cell(a,b,box)
            if ok:
                lows=[v.lower() for v in bounds]
                leaves.append({
                    "depth":depth,
                    "path":path,
                    "time_width":b-a,
                    "box_widths":tuple(width(box[i:i+2]) for i in range(0,len(box),2)),
                    "min_certified_lower":min(lows),
                    "max_certified_lower":max(lows),
                })
                return
            if depth>=max_depth:
                unresolved.append({"depth":depth,"path":path,
                    "time_width":b-a,
                    "box_widths":tuple(width(box[i:i+2]) for i in range(0,len(box),2))})
                return
            coords=sorted((phase+root_index+depth+j)%5 for j in range(3))
            candidates=[]
            for coordinate in coords:
                children=stage.adaptive.split_candidate(a,b,box,coordinate)
                evaluated=[stage.arbmod.certify_cell(*child) for child in children]
                score=min(min(v.lower() for v in child_bounds)
                          for child_ok,child_bounds in evaluated)
                candidates.append((score,coordinate,children,evaluated))
            ranked=sorted(candidates,key=lambda item:(item[0],-item[1]),reverse=True)
            _,chosen_coordinate,chosen,evaluations=ranked[0]
            split_coordinates[chosen_coordinate]+=1
            split_decisions.append({
                "depth":depth,"path":path,"chosen":chosen_coordinate,
                "candidate_scores":tuple((c[1],c[0]) for c in ranked),
                "winner_gap":(ranked[0][0]-ranked[1][0]) if len(ranked)>1 else None,
            })
            for child_index,(child,result) in enumerate(zip(chosen,evaluations)):
                visit(*child,depth+1,evaluation=result,path=path+(child_index,))
        visit(Fraction(t0),Fraction(t1),initial,0)
    finally:
        stage.arbmod.certify_cell=original
    return {
        "complete":not unresolved,
        "certified":len(leaves),
        "unresolved":len(unresolved),
        "max_depth_reached":max(node_depths,default=0),
        "node_depth_histogram":dict(sorted(node_depths.items())),
        "leaf_depth_histogram":dict(sorted(Counter(x["depth"] for x in leaves).items())),
        "split_coordinate_counts":dict(sorted(split_coordinates.items())),
        "certify_calls":calls[0],
        "leaves":leaves,
        "unresolved_rows":unresolved,
        "split_decisions":split_decisions,
    }

def audit(phase):
    rows=[]
    for i,(a,b) in enumerate(stage.arbmod.partition(-1,1,stage.NCELLS)):
        baseline,baseline_calls=stage.count_calls(
            lambda a=a,b=b,i=i:stage.cover_phase(a,b,stage.SCALE,phase,i,max_depth=DEPTH))
        traced=traced_cover_phase(a,b,stage.SCALE,phase,i,max_depth=DEPTH)
        for key in ("complete","certified","unresolved"):
            if baseline[key]!=(traced[key] if key!="complete" else traced["complete"]):
                raise AssertionError(f"divergência fase={phase}, raiz={i}, campo={key}")
        traced_minimum=min((leaf["min_certified_lower"] for leaf in traced["leaves"]),default=None)
        if baseline["minimum"] != traced_minimum:
            raise AssertionError(f"divergência do mínimo fase={phase}, raiz={i}: baseline={baseline['minimum']}, traced={traced_minimum}")
        if baseline_calls!=traced["certify_calls"]:
            raise AssertionError(f"divergência de chamadas fase={phase}, raiz={i}")
        traced["baseline_minimum"]=baseline["minimum"]
        traced["traced_minimum"]=traced_minimum
        rows.append(traced)
    nodes=Counter()
    leaves_by_depth=Counter()
    split_hist=Counter()
    terminal_before=0
    terminal_at_limit=0
    leaf_widths=[]
    winner_gaps=[]
    for row in rows:
        nodes.update(row["node_depth_histogram"])
        leaves_by_depth.update(row["leaf_depth_histogram"])
        split_hist.update(row["split_coordinate_counts"])
        terminal_before+=sum(x["depth"]<DEPTH for x in row["leaves"])
        terminal_at_limit+=sum(x["depth"]==DEPTH for x in row["leaves"])
        leaf_widths.extend((x["depth"],x["time_width"],x["box_widths"]) for x in row["leaves"])
        winner_gaps.extend(x["winner_gap"] for x in row["split_decisions"])
    return {
        "roots":len(rows),"covered":sum(r["complete"] for r in rows),
        "certified":sum(r["certified"] for r in rows),
        "unresolved":sum(r["unresolved"] for r in rows),
        "calls":sum(r["certify_calls"] for r in rows),
        "max_depth":max(r["max_depth_reached"] for r in rows),
        "nodes":dict(sorted(nodes.items())),
        "leaves_by_depth":dict(sorted(leaves_by_depth.items())),
        "splits":dict(sorted(split_hist.items())),
        "terminal_before_limit":terminal_before,
        "terminal_at_limit":terminal_at_limit,
        "leaf_widths":leaf_widths,
        "winner_gaps":winner_gaps,
        "baseline_minimum":min((r["baseline_minimum"] for r in rows if r["baseline_minimum"] is not None),default=None),
        "traced_minimum":min((r["traced_minimum"] for r in rows if r["traced_minimum"] is not None),default=None),
        "per_root":rows,
    }

def run():
    for phase in PHASES:
        result=audit(phase)
        RESULTS[phase]=result
        print(f"fase={phase}; cobertura={result['covered']}/16; folhas={result['certified']}; "
              f"inconclusivas={result['unresolved']}; chamadas={result['calls']}; "
              f"profundidade={result['max_depth']}; termina_antes={result['terminal_before_limit']}; "
              f"termina_no_limite={result['terminal_at_limit']}; "
              f"folhas_por_profundidade={result['leaves_by_depth']}; "
              f"divisoes={result['splits']}")
        for i,row in enumerate(result["per_root"]):
            early=sum(x["depth"]<DEPTH for x in row["leaves"])
            at_limit=sum(x["depth"]==DEPTH for x in row["leaves"])
            print(f"fase={phase}; macrocélula={i}; profundidade={row['max_depth_reached']}; "
                  f"folhas={row['certified']}; inconclusivas={row['unresolved']}; "
                  f"termina_antes={early}; termina_no_limite={at_limit}; "
                  f"histograma={row['leaf_depth_histogram']}")
        # Quantis são apresentados como frações exatas, sem conversão flutuante.
        all_leaves=[x for row in result["per_root"] for x in row["leaves"]]
        min_time=min((x["time_width"] for x in all_leaves),default=None)
        max_time=max((x["time_width"] for x in all_leaves),default=None)
        amplitude_widths=[w for row in result["per_root"] for leaf in row["leaves"] for w in leaf["box_widths"]]
        amplitude_stats=[]
        for coordinate in range(4):
            values=[leaf["box_widths"][coordinate] for row in result["per_root"] for leaf in row["leaves"]]
            amplitude_stats.append((min(values),max(values)))
        print(f"fase={phase}; largura_temporal_min={min_time}; largura_temporal_max={max_time}; "
              f"larguras_amplitudes_min_max={amplitude_stats}; "
              f"minimo_baseline={result['baseline_minimum']}; minimo_tracado={result['traced_minimum']}; "
              f"decisoes_de_divisao={len(result['winner_gaps'])}")
        decisions=[d for row in result["per_root"] for d in row["split_decisions"]]
        chosen=Counter(d["chosen"] for d in decisions)
        candidate_appearances=Counter(c[0] for d in decisions for c in d["candidate_scores"])
        by_depth={}
        for d in decisions:
            by_depth.setdefault(d["depth"],[]).append(d["winner_gap"])
        print(f"fase={phase}; coordenadas_escolhidas={dict(sorted(chosen.items()))}; "
              f"presencas_candidatas={dict(sorted(candidate_appearances.items()))}")
        for depth,gaps in sorted(by_depth.items()):
            ordered=sorted(gaps)
            exact_ties=sum(1 for gap in gaps if gap.is_zero())
            print(f"fase={phase}; profundidade_decisao={depth}; n={len(gaps)}; "
                  f"gap_min={ordered[0]}; gap_mediana_inferior={ordered[(len(ordered)-1)//2]}; "
                  f"gap_max={ordered[-1]}; empates_exatos={exact_ties}")
        all_gaps=[d["winner_gap"] for d in decisions]
        ordered_all=sorted(all_gaps)
        print(f"fase={phase}; gaps_total={len(all_gaps)}; "
              f"gap_min_global={ordered_all[0] if ordered_all else None}; "
              f"gap_mediana_inferior_global={ordered_all[(len(ordered_all)-1)//2] if ordered_all else None}; "
              f"gap_max_global={ordered_all[-1] if ordered_all else None}; "
              f"empates_exatos_global={sum(1 for gap in all_gaps if gap.is_zero())}")

class Etapa307Tests(unittest.TestCase):
    def test_all_phases_and_roots_are_present(self):
        self.assertEqual(set(RESULTS),set(PHASES))
        for r in RESULTS.values():
            self.assertEqual(r["roots"],16)
            self.assertEqual(len(r["per_root"]),16)
    def test_leaf_accounting_and_baseline_agreement(self):
        for r in RESULTS.values():
            self.assertEqual(r["certified"]+r["unresolved"],
                             sum(r["leaves_by_depth"].values())+r["unresolved"])
            self.assertEqual(r["covered"]+sum(x["unresolved"] for x in r["per_root"]),16)
    def test_termination_classes_partition_certified_leaves(self):
        for r in RESULTS.values():
            self.assertEqual(r["terminal_before_limit"]+r["terminal_at_limit"],
                             r["certified"])
    def test_widths_are_positive_and_exact(self):
        for r in RESULTS.values():
            for row in r["per_root"]:
                for leaf in row["leaves"]:
                    self.assertGreater(leaf["time_width"],0)
                    self.assertTrue(all(w>0 for w in leaf["box_widths"]))
    def test_split_coordinates_are_valid(self):
        for r in RESULTS.values():
            self.assertTrue(set(r["splits"]).issubset(set(range(5))))
    def test_all_split_decisions_have_three_candidates_and_nonnegative_gap(self):
        for r in RESULTS.values():
            for row in r["per_root"]:
                for decision in row["split_decisions"]:
                    self.assertEqual(len(decision["candidate_scores"]),3)
                    self.assertGreaterEqual(decision["winner_gap"],0)

    def test_baseline_and_traced_global_minimum_match(self):
        for r in RESULTS.values():
            self.assertEqual(r["baseline_minimum"],r["traced_minimum"])

if __name__=="__main__":
    print("Etapa 307 — gaps e escolhas adaptativas; s=21; cinco fases; limite 10")
    run()
    unittest.main(verbosity=2)

# Aciona a execução controlada da Etapa 306 após inclusão do workflow.

# Execução da auditoria quantitativa acionada após inclusão do workflow.
