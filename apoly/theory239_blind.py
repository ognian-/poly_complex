#!/usr/bin/env python3
"""Freeze the pre-corpus Theory239 Hodge/atlas/skeptic packet."""
from __future__ import annotations

import argparse
import json

from theory239_common import ROOT, finalize_panel, load, seal, write_json


OBLIGATIONS = (
    ("HODGE-CYCLE-CLASS-PASSAGE", "restricted-image-only", "same named fibre, Q(2), executable Chow-to-Hodge map, and comparison square", "one selected rational target class outside the cycle image or one failed square"),
    ("HODGE-GLOBAL-CYCLE-SPAN", "very-general-split-locus-only", "an effective algebraic cycle family beyond the separated-variable locus", "rank loss or a Hodge direction outside the transported cycle image"),
    ("HODGE-FILTERED-PERIOD", "unchanged-open", "filtered Betti/de Rham/nearby comparison with monodromy and Tate normalization", "one failed filtration, Gauss--Manin, monodromy, or provenance square"),
)

TRIGGERS = (
    {"id":"FAMILY-VHS", "inputs":["UnorderedRank343LocalSystem","PrimitiveSplitOcticVHS_Q(2)","EquivariantCycleClass"], "output":"HorizontalPrimitiveCycleSubVHS", "residual":"family-level filtered comparison"},
    {"id":"COLLISION-SPECIALIZATION", "inputs":["SplitOcticRootCollision","RelativeChowSpecialization","A1VanishingLine","LMHS"], "output":"MonodromyEquivariantSpecializationSquare", "residual":"algebraic specialization naturality"},
    {"id":"ORLOV-CHOW", "inputs":["GradedPlaneWindow","OrlovGeneralTypeSOD","ExceptionalProjection","PrimitiveCh2","FlatRank343Cycles"], "output":"SameObjectOrlovChowCycleClassDiagram", "residual":"family-level convention-correct comparison"},
    {"id":"FILTERED-REGULATOR", "inputs":["AdmissibleHigherChowComplex","MixedHodgeCDGA","IntegralFilteredChainMap","NearbyCompatibility"], "output":"FilteredRegulatorNormalFunction", "residual":"genuine higher-cycle data"},
    {"id":"WALL-EFFECTIVITY", "inputs":["SplitFamilyCycleTheorem","RelativeChowClosure","FullOcticCorrespondence","HorizontalProjector"], "output":"ControlledWallCycleTransport", "residual":"proper flat effective correspondence"},
)

HOSTILES = (
    "equal rank on different carriers",
    "rank-343 target without same-fibre membership",
    "ordered labelled basis silently descended through nontrivial S8^3 monodromy",
    "Hermite rank restoration called algebraic cycle specialization",
    "identical coefficient matrix or Gram form called objectwise Orlov equivalence",
    "relative precycle with nonzero horizontal boundary called a regulator",
    "Q, Z, C, and R/Z coefficients silently merged",
    "Hodge filtration, monodromy weight filtration, and grading window identified",
    "compatible local sections or filled horns called geometric effectivity",
)


def build(write=False):
    parent = load("benchmark-clients/manifest-v16.json")
    result = seal({
        "schema":"Theory239-blind-Hodge-atlas-skeptic-v1", "baseline_commit":"8889d785c",
        "blind_input_registry_digest":parent["digest"], "corpus_forbidden":True,
        "current_exact_theorem":{
            "carrier":"smooth separated-variable octic fourfolds in P5",
            "cycles":343, "addressed_planes":512,
            "gram":"64(I7+J7)^tensor3", "determinant":"2^2499",
            "family":"all smooth split fibres for independence; very-general split fibres for target-rank equality",
            "descent":"rank-343 S8^3-equivariant local system, not a global labelled basis",
            "authority":"exact cycle lattice plus source-scoped Hodge target rank",
        },
        "obligations":[{"id":i,"status":s,"required":r,"cheapest_falsifier":f} for i,s,r,f in OBLIGATIONS],
        "missing_interfaces":["HorizontalPrimitiveCycleSubVHS","MonodromyEquivariantSpecializationSquare","SameObjectOrlovChowCycleClassDiagram","FilteredRegulatorNormalFunction","ControlledWallCycleTransport"],
        "deep_triggers":list(TRIGGERS), "hostile_controls":list(HOSTILES),
        "other_benchmark_sentinels":{
            "categorical-kahler":"unchanged; no native all-cut arrow or spherical-monad cuts",
            "discrete-lie":"unchanged; no action/coefficient-preserving adapter from the Hodge local system",
            "condensed-perfectoid":"unchanged; no perfectoid descent, untilt, or Sen packet",
        },
        "nonclaims":["rank equality alone proves span","very-general split span extends to full octic moduli","a local system is an effective cycle family","nearby-cycle rank repair is algebraic specialization","the classical Hodge conjecture is discharged"],
        "automatic_promotions":0,
    })
    checks={
        "three_obligations":len(result["obligations"])==3,
        "five_missing_interfaces":len(result["missing_interfaces"])==5,
        "five_triggers":len(result["deep_triggers"])==5,
        "nine_hostiles":len(result["hostile_controls"])==9,
        "all_other_sentinels_unchanged":all(value.startswith("unchanged") for value in result["other_benchmark_sentinels"].values()),
        "corpus_forbidden":result["corpus_forbidden"],
        "parent_v16":parent["registry_version"]==16,
        "zero_promotions":result["automatic_promotions"]==0,
    }
    panel=finalize_panel({"schema":"Theory239-blind-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory239-blind.json",result);write_json(ROOT/"theory239-blind-computation-panel.json",panel)
        lines=["# Theory 239 blind Hodge/atlas/skeptic packet","","Corpus exposure was forbidden. All three Hodge obligations remain open.","","| obligation | blind status | required native input |","|---|---|---|"]
        lines += [f"| `{i}` | {s} | {r} |" for i,s,r,_ in OBLIGATIONS]
        lines += ["","The five deep triggers are family VHS descent, algebraic collision specialization, same-object Orlov--Chow comparison, a filtered higher-Chow regulator, and effective wall transport.",""]
        (ROOT/"theory239-blind.md").write_text("\n".join(lines))
    return panel,result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    panel,result=build(args.write);print(json.dumps({"failures":panel["failures"],"triggers":len(result["deep_triggers"]),"obligations":len(result["obligations"])},indent=2));raise SystemExit(bool(panel["failures"]))
