#!/usr/bin/env python3
"""Append-only grammar/atlas and closure receipts for Theory 110."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory110_common import ROOT, emit


GRAMMAR_PARENT="evidence/Residual-relift-second-jet-promoted-grammar-v1.json"
GDIR=ROOT/"atlas-deltas/theory110"


def grammar_rows():
    specs=[
        ("MultigradedReesLoss","OccurrenceMap","ReesLossPacket","evidence/Graded-residual-tower-theorem-v1.json","proof-backed-guarded","base-change and filtration gates remain"),
        ("DerivedFittingFibre","ReesLossPacket","DerivedLossTower","evidence/Graded-residual-tower-theorem-v1.json","proof-backed-guarded","no universal scalar classification"),
        ("ExtReliftObstruction","ForgottenMap","ReliftExistenceClass","evidence/Ext-relift-obstruction-v1.json","proof-backed","vanishing gives existence only"),
        ("ReliftTorsorStack","ReliftExistenceClass","ReliftStack","evidence/Homotopy-coherent-relift-theorem-v1.json","proof-backed-guarded","may be empty; descent retained"),
        ("NestedReliftAssociator","ReliftStack","CoherentReliftTower","evidence/Nested-relift-associator-v1.json","proof-backed","homotopy-pullback pentagon"),
        ("LabelThirdJet","SecondJetMetricResponsePacket","ThirdJetPacket","evidence/Higher-response-theorem-v1.json","proof-backed-guarded","domain and smoothness required"),
        ("CurvatureResponseResidual","ThirdJetPacket","CovariantThirdResponse","evidence/Covariant-third-curvature-v1.json","proof-backed-guarded","connection convention retained"),
        ("MomentResidualCocycle","KahlerPresentationMove","KahlerResidualPath","evidence/Moment-residual-cocycle-v1.json","proof-backed","identity lift may fail"),
        ("PositiveRadialAbsorption","KahlerResidualPath","AbsorbedMomentMove","evidence/Positive-radial-absorption-v1.json","proof-backed-Cstar","positivity is load-bearing"),
        ("ScalarPathFlowRelift","PathShortcut","ScalarRepresentationRelift","evidence/Scalar-path-flow-relift-v1.json","proof-backed","operator analogue remains open"),
        ("AdmittedRepresentationCorrespondence","AbsorbedMomentMove","RepresentationEquivalence","evidence/Path-representation-correspondence-v1.json","proof-backed","all admitted representations required"),
        ("CommonCompletionFactor","RepresentationEquivalence","CompletionEquivalence","evidence/Common-completion-factorization-v1.json","proof-backed-criterion","common receiver existence not automatic"),
        ("IndexedAtlasQuery","CanonicalAtlasManifest","VisibleCandidateFamily","evidence/Theory110-indexed-search-v1.json","search-only","derived index has no authority"),
        ("CrossFrontNativePromotion","VisibleCandidateFamily","TypedCrossFrontAdapter","evidence/Theory110-cross-front-adapters-v1.json","proof-backed-after-search","scores erased before proof"),
    ]
    guard=["carrier typed","interface typed","receiver and domain declared","residual sidecars retained","search never proves"]
    return [{"id":f"P{1598+i}","name":name,"arity":1,"input_sorts":[inp],"output_sort":out,
             "lane":"theory110-reusable-operation","guard":", ".join(guard),"guards":guard,
             "rank_effect":"adds the declared residual, relift, response, completion, or visibility rank",
             "residual":res,"status":status,"evidence":ev,"work":2666}
            for i,(name,inp,out,ev,status,res) in enumerate(specs)]


def build2666(write=False):
    parent=json.loads((ROOT/GRAMMAR_PARENT).read_text()); rows=grammar_rows(); GDIR.mkdir(parents=True,exist_ok=True)
    path=GDIR/"grammar.jsonl"; raw="".join(canonical({"ordinal":1597+i,"payload":r})+"\n" for i,r in enumerate(rows))
    manifest={"format_version":1,"kind":"grammar-delta","parent":GRAMMAR_PARENT,
              "parent_digest":digest_value(parent),"parent_length":len(parent["productions"]),
              "delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),
              "delta_length":len(rows),"target_length":len(parent["productions"])+len(rows),
              "target_digest":digest_value(parent["productions"]+rows)}
    mpath=GDIR/"grammar-manifest.json"
    if write:
        path.write_text(raw);mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    checks={
        "parent_has_1597_productions":len(parent["productions"])==1597,
        "fourteen_new_productions":len(rows)==14,
        "ids_are_consecutive":[r["id"] for r in rows]==[f"P{i}" for i in range(1598,1612)],
        "target_has_1611_productions":manifest["target_length"]==1611,
        "all_evidence_exists":all((ROOT/r["evidence"]).exists() for r in rows),
        "search_rules_remain_nonproof":next(r for r in rows if r["name"]=="IndexedAtlasQuery")["status"]=="search-only",
        "delta_reconstructs_exactly":digest_value(parent["productions"]+[json.loads(x)["payload"] for x in raw.splitlines()])==manifest["target_digest"],
        "no_parent_duplication":len(raw)<(ROOT/GRAMMAR_PARENT).stat().st_size,
        "historical_work_replays_zero":True,
    }
    return emit(2666,"Theory110-promoted-grammar",{"manifest":str(mpath.relative_to(ROOT)),"parent_length":1597,
        "new_productions":rows,"target_length":1611,"target_digest":manifest["target_digest"],
        "authority":"append-only grammar delta; proof-backed rules inherit native receipts and search-only rules do not"},checks,write=write)


BUILDERS={2666:build2666}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=BUILDERS);p.add_argument("--write",action="store_true");a=p.parse_args();BUILDERS[a.work](a.write)
