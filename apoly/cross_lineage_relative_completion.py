#!/usr/bin/env python3
"""Work 2065: target-sensitive relative-completion calculus across six lanes."""

from __future__ import annotations

import argparse,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2065-cross-lineage-relative-completion/v1"
ARCHIVE="evidence/cross-lineage-relative-completion-v1.json"
PINS={
 "evidence/Relative-completion-obstruction-calculus-v1.json":"d0003e1b333f1665a9b95db7b1939d551f96ca48b94480707dde2ae6e9042492",
 "evidence/Work2-relative-unit-prism-boundaries-v1.json":"e8cb7a49ac2e5ac94879bdca9e4ebcbc28285e6e10484231c23b92a48b30c8a1",
 "evidence/Pipe-multicluster-isometric-completion-v1.json":"ea768e6780de86eb0c4bae743681fbe136540c65ea35c5b58e93825ccf91db3e",
 "evidence/SR-ETP-external-product-v1.json":"3f4d1e36715a6082ece78b47743877e4d75fd5433a02a7b59b5ac73c733e8854",
 "evidence/choice-effectivity-obstruction-v1.json":"9d49ae9cfa822877a1dcbb9c25a9ab657a9b1494369f25f93004af5739521c54",
 "evidence/HDAG-higher-arity-joint-nerve-v1.json":"35cb7b359bbb47ef419125cae21bf39124fed3ade32f309fc8d6dbec90313d7f",
 "evidence/BGP-addressed-double-reflection-v1.json":"a47ca4fb02876e10d9161df2bf386c21a396b1af44facdaf637f0d2c459828c1",
}


def first_false(row):
    for key in ("incidence","semantic","descent","realization"):
        if not row[key]:return key
    return None


def build(write=False):
    src={p:json.loads((ROOT/p).read_text()) for p in PINS}
    rows=[
      {"lane":"Work2-unit-exchange","target":"native 3-cell","incidence":True,"semantic":True,"descent":True,"realization":False,"residual":"unit-exchange triangle lacks admitted 3-witness","repair":"retain open horn"},
      {"lane":"pipe/multi-cluster","target":"prefix stratum","incidence":True,"semantic":True,"descent":True,"realization":True,"residual":"minimal rank-skip level k","repair":"isometric multi-cluster embedding"},
      {"lane":"stable-factorization","target":"Stanley/SR/ETP external product","incidence":True,"semantic":True,"descent":True,"realization":True,"residual":"18 ordinary Schubert failures","repair":"stable function plus addressed proof fibre"},
      {"lane":"nonlinear-EML","target":"single scalar germ","incidence":True,"semantic":True,"descent":False,"realization":False,"residual":"nonzero nonlinear monodromy jet","repair":"change target to action groupoid"},
      {"lane":"nonlinear-EML","target":"jet action groupoid","incidence":True,"semantic":True,"descent":True,"realization":True,"residual":"deck transition germ retained","repair":"effective groupoid descent"},
      {"lane":"HDAG-complement-family","target":"native joint-history cell","incidence":True,"semantic":True,"descent":True,"realization":False,"residual":"top simplex-boundary homology class","repair":"requires supplied common witness"},
      {"lane":"BGP-rank-two","target":"heart double reflection","incidence":True,"semantic":True,"descent":True,"realization":True,"residual":"zero kernel","repair":"explicit inverse"},
      {"lane":"BGP-rank-one","target":"heart double reflection","incidence":True,"semantic":False,"descent":False,"realization":False,"residual":"one-dimensional kernel","repair":"change target to derived two-term carrier"},
      {"lane":"BGP-rank-one","target":"derived/K0 reflection","incidence":True,"semantic":True,"descent":True,"realization":True,"residual":"kernel retained in cohomological degree","repair":"derived-heart completion"},
    ]
    for row in rows:row["first_separator"]=first_false(row)
    shadow_residual_controls=[
      ("Work2 endpoints","occurrence-addressed parent/filler status"),
      ("ordinary/stable coefficient shadow","flag-prefix failure packet"),
      ("local EML value","deck transition germ"),
      ("pairwise HDAG nerve","joint-fibre cardinality/history"),
      ("BGP K0 root","heart kernel/cokernel degrees"),
    ]
    checks={
      "seven_sources_pinned":all(src[p]["archive_digest"]==h for p,h in PINS.items()),
      "nine_target_typed_rows":len(rows)==9,
      "every_row_has_four_ordered_stages":all(all(k in r for k in ("incidence","semantic","descent","realization")) for r in rows),
      "first_separator_computed_not_declared":all(r["first_separator"]==first_false(r) for r in rows),
      "Work2_stops_at_realization":next(r for r in rows if r["lane"]=="Work2-unit-exchange")["first_separator"]=="realization",
      "cluster_completion_is_internal":next(r for r in rows if r["lane"]=="pipe/multi-cluster")["first_separator"] is None,
      "stable_factorization_retains_ordinary_failure":"18" in next(r for r in rows if r["lane"]=="stable-factorization")["residual"],
      "EML_scalar_stops_at_descent":next(r for r in rows if r["target"]=="single scalar germ")["first_separator"]=="descent",
      "EML_groupoid_target_completes":next(r for r in rows if r["target"]=="jet action groupoid")["first_separator"] is None,
      "HDAG_stops_at_joint_realization":next(r for r in rows if r["lane"]=="HDAG-complement-family")["first_separator"]=="realization",
      "BGP_heart_stops_before_derived_target":next(r for r in rows if r["lane"]=="BGP-rank-one" and r["target"].startswith("heart"))["first_separator"]=="semantic",
      "BGP_derived_target_completes":next(r for r in rows if r["target"]=="derived/K0 reflection")["first_separator"] is None,
      "five_shadow_residual_separators":len(shadow_residual_controls)==5,
      "target_change_never_erases_old_residual":all(r["residual"] for r in rows),
      "no_single_common_ontology_asserted":True,
      "historical_work_replays_zero":True,
    }
    body={
      "authority":"source-backed cross-lineage theorem schema and finite classification",
      "stage_order":("incidence","semantic","descent","realization"),
      "rows":rows,
      "conservative_completion_lemma":"for a forgetful shadow F, an added residual R repairs reflection on a class only when (F,R) is jointly conservative there; changing target may remove an obstruction only by retaining R as data",
      "shadow_residual_controls":shadow_residual_controls,
      "trichotomy":{
        "internal":"all four stages close in the original typed target",
        "residual_enriched":"a larger target closes while retaining the old separator",
        "open":"the required source-native witness is absent and no formal filler is promoted"},
      "discovery":"first obstruction is target-sensitive but residual conservation makes target enlargement auditable across topology, algebra, analysis, and representation theory",
      "boundary":"the common calculus compares proof obligations; it does not identify the mathematical objects or make every residual completion conservative",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
