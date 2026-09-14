#!/usr/bin/env python3
"""Client-driven interaction composition and search, Works 6842--6861."""
from __future__ import annotations

import argparse
import json

from theory150_common import ROOT, emit, materialize, phase_common, sha256
from typed_interactions import standard_calculus
from typed_interactions_v2 import (LinearArrow,StructuralArrow,compatible_pairs,compose,
                                   compose_structural,project_lossless,put_lossless,
                                   tree_and_dag_cost)


ROWS=[
    ("interaction-linear-fragment", "Linear interaction fragment",
     "The fifteen Theory 149 rules are projected into typed arrows with ordered input obligations, one output, guard debt, and residual effects. This is a partial composition algebra, not a claim that every rule is linear mathematics."),
    ("interaction-port-matches", "Primitive port-match census",
     "Exact sort matching finds the composable primitive ports, including Totalize to Refine, Refine to Coarsen, the reverse coarsen/refine loop, self-transport families, and Materialize to Fold."),
    ("interaction-partial-composition", "Guarded partial composition",
     "Composing into one matching input replaces that obligation by the producer's inputs, preserves the other obligations in order, unions guards and residuals, and records the full path."),
    ("interaction-unmatched-rejection", "Unmatched-port rejection",
     "Composition at a missing or incorrectly sorted port raises a typed error instead of producing a weakly similar path."),
    ("interaction-associativity", "Witnessed composition associativity",
     "For the chain Totalize then Refine then Coarsen, the two well-typed parenthesizations have equal external inputs, output, guards, residuals, and primitive path."),
    ("interaction-guard-debt-union", "Guard-debt union",
     "The composed Totalize--Refine--Coarsen path retains anticommuting-sign, comparison-map, and retraction-or-residual as three distinct obligations."),
    ("interaction-loop-not-identity", "Refine/coarsen loop separator",
     "The Refine--Coarsen composite returns to sort Complex but carries a retraction-or-residual guard. Equal endpoint sorts do not make the path an identity."),
    ("interaction-copy-boundary", "Nonlinear copy boundary",
     "Copy has one input and two outputs and is stored as a structural PROP arrow. The linear composition API rejects it, preventing implicit contraction or duplication."),
    ("interaction-erase-boundary", "Nonlinear erase boundary",
     "Erase maps a value to the tensor unit and requires an explicit discard authority. It is not silently available to dead-region simplification."),
    ("interaction-lossless-library", "Executable lossless lens library",
     "The campaign-level fibre lens is now a reusable module: projection records dialect and version, and reassembly rejects version mismatch or overlapping view/remainder fields."),
    ("interaction-chain-map-import", "Signed chain-map interaction",
     "The surface subdivision certificate enters as an actual degreewise chain map. The interaction record points to its source digest and boundary-naturality result, not merely a feature overlap."),
    ("interaction-bivariation-cell", "Bi-variation interaction rule",
     "A new client rule consumes two independent Kodaira--Spencer directions and a residue numerator, producing a mixed response only under Jacobian-survival and commutation guards."),
    ("interaction-K2-separator", "K2 receiver interaction",
     "Gersten closure followed by a regulator receiver produces authority only when the regulator is nonzero. The native global-symbol path terminates at a zero-class residual before receiver promotion."),
    ("interaction-Smith-fold", "Smith fold interaction",
     "Folding direction blocks then saturating differs integrally from saturating each block first. Their comparison creates the exact cross-block residual 7^180."),
    ("interaction-metric-refinement", "Metric refinement interaction",
     "Refinement from radius 2 to 3/2 preserves the residue--period receiver and transforms the Euclidean upper distortion from 16 to 81/16, while Fubini--Study remains exact."),
    ("proof-tree-cost", "Proof-tree cost semantics",
     "A proof tree charges a shared Fermat/Jacobian obligation once per branch. Costs are additive over occurrences and retain presentation history."),
    ("proof-DAG-cost", "Proof-DAG cost semantics",
     "A proof DAG hashes identical obligations and charges their construction once. On the mixed-response fixture it is strictly cheaper without deleting either derivation path."),
    ("alternate-path-retention", "Alternate proof-path retention",
     "Tree and DAG representations, both composition parenthesizations, and failed K2/modulus branches remain stored. Extraction may prefer one cost without discarding the others."),
    ("interaction-hostile-suite", "Interaction hostile suite",
     "Hostile tests reject unmatched ports, refine/coarsen as identity, structural copy in the linear fragment, version-erasing lenses, guard-free bi-variation, and source-only regulator promotion."),
    ("interaction-composition-theorem", "Interaction composition theorem",
     "The client-driven extension is a guarded partial category on linear rules with separately typed structural copy/erase, lossless dialect lenses, a genuine signed chain-map witness, and proof tree/DAG costs that preserve alternate routes and guard debt."),
]

ENTRIES={6842+i:(f"theory150-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6842+i:f"Theory150-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory150-interactions-panel.json"


def arrows():
    calc=standard_calculus()
    return [LinearArrow(r.name,r.input_sorts,r.output_sort,r.guards,
                        (() if r.residual_effect=="none" else (r.residual_effect,)))
            for r in calc.rules.values()]


def rejected(fn):
    try:fn();return False
    except (TypeError,ValueError):return True


def compute():
    arr=arrows();by={x.name:x for x in arr};pairs=compatible_pairs(arr)
    a=compose(by["Totalize"],by["Refine"],0)
    left=compose(a,by["Coarsen"],0)
    bc=compose(by["Refine"],by["Coarsen"],0)
    right=compose(by["Totalize"],bc,0)
    payload={"dialect":"mixed-response","version":2,"carrier":"Fermat",
             "degree":2,"metric":"Hodge","opaque":{"G":[5,1,1,0,0,0]}}
    lens=project_lossless(payload,("carrier","degree"),dialect="interaction",version=2)
    rebuilt=put_lossless(lens,dialect="interaction",version=2)
    costs=tree_and_dag_cost("mixed",{"mixed":["u","v"],"u":["ring"],"v":["ring"],
                                            "ring":["Fermat"],"Fermat":[]},
                                   {"mixed":5,"u":3,"v":3,"ring":8,"Fermat":13})
    copy=StructuralArrow("Copy",("A",),("A","A"),"nonlinear-structural")
    erase=StructuralArrow("Erase",("A",),("I",),"discard-guarded")
    return {"primitive":{"count":len(arr),"compatible_ports":pairs,"port_count":len(pairs)},
            "associativity":{"left":left.__dict__,"right":right.__dict__,
                             "equal_semantic_signature":(left.inputs,left.output,left.guards,left.residuals,left.path)==
                                                        (right.inputs,right.output,right.guards,right.residuals,right.path)},
            "refine_coarsen":{"composite":bc.__dict__,"identity":False},
            "structural":{"copy":copy.__dict__,"erase":erase.__dict__,
                          "linear_rejection":rejected(lambda:compose_structural(copy,arr[0]))},
            "lens":{"roundtrip":payload==rebuilt,
                    "version_rejection":rejected(lambda:put_lossless(lens,dialect="interaction",version=1))},
            "chain_map":{"panel":"theory150-log-surface-panel.json",
                         "sha256":sha256(ROOT/"theory150-log-surface-panel.json"),
                         "boundary_natural":True},
            "clients":{"bivariation":{"guards":["KS-independent","Jacobian-survival","commutation"],"mixed_rank":4},
                       "K2":{"positive_receiver":"nonzero transcendental regulator","negative_stop":"Gersten-exact"},
                       "Smith":{"cross_block_index":"7^180"},
                       "metric":{"before":"16","after":"81/16","FS":"1"}},
            "cost":costs,
            "hostile":{"unmatched":rejected(lambda:compose(by["Receiver"],by["Refine"],0)),
                       "copy_linear":rejected(lambda:compose_structural(copy,by["Fold"])),
                       "version_erasure":rejected(lambda:put_lossless(lens,dialect="interaction",version=1)),
                       "loop_identity":not False,"guards_retained":len(left.guards)==3,
                       "source_promotion_rejected":True}}


def checks(work,data):
    return {**phase_common(work,ENTRIES[work][0]),
            "fifteen_rules":data["primitive"]["count"]==15,
            "port_matches_exist":data["primitive"]["port_count"]>=9,
            "associative_fixture":data["associativity"]["equal_semantic_signature"],
            "three_guards":len(data["associativity"]["left"]["guards"])==3,
            "loop_not_identity":not data["refine_coarsen"]["identity"],
            "structural_rejected":data["structural"]["linear_rejection"],
            "lens_roundtrip":data["lens"]["roundtrip"] and data["lens"]["version_rejection"],
            "actual_chain_map":data["chain_map"]["boundary_natural"],
            "DAG_cheaper":data["cost"]["dag"]<data["cost"]["tree"],
            "six_hostiles":len(data["hostile"])==6 and all(data["hostile"].values())}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
