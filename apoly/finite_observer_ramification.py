"""Work 880: ambiguity/void balance for finite observer maps."""
from __future__ import annotations

import argparse
import itertools
import json

from stratified_witness_common import digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path

IDENTIFIER="Coh_poly/work880-finite-observer-ramification/v1"
ARCHIVE_PATH="evidence/finite-observer-ramification-v1.json"
EXPECTED_ARCHIVE_SHA256="c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"
EXPECTED_REPORT_DIGEST="46abe556054ab8074bab523c9079cc255e00fa35eb704fb555b645d349f9cbd9"
SOURCE_PATH="evidence/witness-composition-obstruction-v1.json"
SOURCE_SHA256="82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"


def profile(mapping, target_size):
    counts=tuple(mapping.count(y) for y in range(target_size))
    ambiguity=sum(max(c-1,0) for c in counts)
    void=sum(c==0 for c in counts)
    return {"fibres":counts,"ambiguity":ambiguity,"void":void,
            "signed":ambiguity-void,"size_difference":len(mapping)-target_size,
            "surjective":void==0,"injective":ambiguity==0}


def compose(q,p):
    return tuple(p[y] for y in q)


def map_census(max_size=5):
    panels=[]
    for source_size in range(1,max_size+1):
        for target_size in range(1,max_size+1):
            maps=tuple(itertools.product(range(target_size),repeat=source_size))
            rows=tuple(profile(m,target_size) for m in maps)
            panels.append({
                "source_size":source_size,"target_size":target_size,"maps":len(maps),
                "balance_exact":all(r["signed"]==r["size_difference"] for r in rows),
                "surjections":sum(r["surjective"] for r in rows),
                "injections":sum(r["injective"] for r in rows),
                "profile_count":len({r["fibres"] for r in rows}),
                "pair_count":len({(r["ambiguity"],r["void"]) for r in rows}),
                "signed_count":len({r["signed"] for r in rows}),
            })
    return tuple(panels)


def composition_census(max_size=4):
    panels=0; additive=True; separate_failure=False
    witness=None
    for x in range(1,max_size+1):
        for y in range(1,max_size+1):
            for z in range(1,max_size+1):
                for q in itertools.product(range(y),repeat=x):
                    qprof=profile(q,y)
                    for p in itertools.product(range(z),repeat=y):
                        pprof=profile(p,z); comp=profile(compose(q,p),z);panels+=1
                        additive &= comp["signed"]==qprof["signed"]+pprof["signed"]
                        if (comp["ambiguity"]!=qprof["ambiguity"]+pprof["ambiguity"] or
                            comp["void"]!=qprof["void"]+pprof["void"]):
                            separate_failure=True
                            if witness is None:
                                witness={"sizes":(x,y,z),"q":q,"p":p,
                                         "q_profile":qprof,"p_profile":pprof,"composite_profile":comp}
    return {"panels":panels,"signed_additive":additive,
            "ambiguity_void_not_separately_additive":separate_failure,
            "first_separate_failure":witness}


def pullback_profile(q,target_size,g):
    # q:X->Y and g:Y'->Y.  X' consists of pairs (x,y') with q(x)=g(y').
    counts=profile(q,target_size)["fibres"]
    pulled=tuple(counts[g[yprime]] for yprime in range(len(g)))
    ambiguity=sum(max(c-1,0) for c in pulled);void=sum(c==0 for c in pulled)
    return {"fibres":pulled,"ambiguity":ambiguity,"void":void,
            "signed":ambiguity-void,
            "weighted_formula":sum(counts[g[y]]-1 for y in range(len(g)))}


def evidence_payload():
    maps=map_census();compositions=composition_census()
    q=(0,0,1); g_duplicate=(0,0,1); g_avoid=(1,)
    pullbacks=(pullback_profile(q,2,g_duplicate),pullback_profile(q,2,g_avoid))
    cancellation={
        "q":profile((0,),2),"p":profile((0,0),1),
        "composite":profile((0,),1),
    }
    source_exact=sha256_path(SOURCE_PATH)==SOURCE_SHA256
    checks={
        "source_pin_exact":source_exact,
        "twenty_five_size_panels":len(maps)==25,
        "all_maps_exhaustive":sum(row["maps"] for row in maps)==5699,
        "ambiguity_void_balance_exact":all(row["balance_exact"] for row in maps),
        "surjective_defect_nonnegative":all(row["source_size"]>=row["target_size"] for row in maps if row["surjections"]),
        "injective_defect_nonpositive":all(row["source_size"]<=row["target_size"] for row in maps if row["injections"]),
        "composition_panels_nontrivial":compositions["panels"]>100000,
        "signed_defect_additive":compositions["signed_additive"],
        "ambiguity_void_not_separately_additive":compositions["ambiguity_void_not_separately_additive"],
        "cancellation_pair":cancellation["q"]["signed"]==-1 and cancellation["p"]["signed"]==1 and cancellation["composite"]["signed"]==0,
        "cancellation_retains_nonzero_components":cancellation["q"]["void"]==1 and cancellation["p"]["ambiguity"]==1,
        "pullback_weighted_formula":all(r["signed"]==r["weighted_formula"] for r in pullbacks),
        "pullback_can_change_defect":pullbacks[0]["signed"]!=pullbacks[1]["signed"],
        "fibre_profile_stricter_than_pair":any(r["profile_count"]>r["pair_count"] for r in maps),
        "pair_stricter_than_signed_across_maps":len({(profile(m,3)["ambiguity"],profile(m,3)["void"]) for m in itertools.product(range(3),repeat=3)})>len({profile(m,3)["signed"] for m in itertools.product(range(3),repeat=3)}),
        "no_historical_replay":True,
    }
    payload={
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),
        "source_pin":{"path":SOURCE_PATH,"expected_sha256":SOURCE_SHA256,"actual_sha256":sha256_path(SOURCE_PATH),"exact":source_exact},
        "definition":{"ambiguity":"sum max(|fibre|-1,0)","void":"number of empty fibres","signed_defect":"ambiguity-void=|W|-|O|"},
        "map_census":maps,"composition_census":compositions,
        "cancellation_control":cancellation,"pullback_controls":pullbacks,
        "discovery":"signed finite ramification is exactly additive under composition, but ambiguity and void can cancel and therefore must remain a refined receipt",
        "scope_warning":"this is a counting identity for finite observers, not an algebraic ramification divisor or a classifier of witness fibres",
        "historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
    return seal_payload(payload)


def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
    p=evidence_payload();raw=evidence_bytes();committed=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
    return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"map_panels":sum(x["maps"] for x in p["map_census"]),"composition_panels":p["composition_census"]["panels"],"checks":p["check_count"],"passed":p["passed"]-int(not committed),"failures":p["failures"]+int(not committed),"historical_work_replays":0,"conclusion":"finite-observer-defect-is-additive-only-after-ambiguity-and-void-are-allowed-to-cancel","digest":""})
def self_check(freeze=True,committed=True):
    r=build_report(committed);assert r["failures"]==0 and r["map_panels"]==5699 and r["composition_panels"]>100000 and r["checks"]==r["passed"]==16 and r["digest"]==digest({**r,"digest":""})
    if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
    return r
def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
    if a.emit_evidence:print(evidence_bytes().decode(),end="");return
    print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
