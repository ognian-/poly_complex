"""Work 881: central torsor fibres of the inner-curvature observer."""
from __future__ import annotations

import argparse
import itertools
import json

from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work881-lozenge-curvature-lift-torsor/v1"
ARCHIVE_PATH="evidence/lozenge-curvature-lift-torsor-v1.json"
EXPECTED_ARCHIVE_SHA256="4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3"
EXPECTED_REPORT_DIGEST="804564322da387c7ac8d85e7f0440d0617f080d91373414da8c822ac9f461811"
SOURCE_PINS=(("evidence/lozenge-curvature-adapter-v1.json","1f6ed4709962d54b285ff75483b9e723208d10fe6bdb052a641139fc55143c2e"),("evidence/finite-observer-ramification-v1.json","c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"))

def mat(entries):return ((entries[0],entries[1]),(entries[2],entries[3]))
def add(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))
def sub(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
def mul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def flatten(a):return tuple(x for row in a for x in row)
def scalar(c):return ((c,0),(0,c))
def is_scalar(a):return a[0][1]==a[1][0]==0 and a[0][0]==a[1][1]
BASIS=(mat((1,0,0,0)),mat((0,1,0,0)),mat((0,0,1,0)),mat((0,0,0,1)))
def ad(F,X):return sub(mul(F,X),mul(X,F))
def signature(F):return tuple(x for X in BASIS for x in flatten(ad(F,X)))
def normalized(F):return flatten(sub(F,scalar(F[0][0])))
def transpose(a):return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))
UNITS=(mat((1,0,0,1)),mat((-1,0,0,1)),mat((1,0,0,-1)),mat((-1,0,0,-1)),mat((0,1,1,0)),mat((0,-1,1,0)),mat((0,1,-1,0)),mat((0,-1,-1,0)))
def conjugate(U,F):return mul(mul(U,F),transpose(U))

def evidence_payload():
    matrices=tuple(mat(x) for x in itertools.product((-1,0,1),repeat=4))
    groups={}
    for F in matrices:groups.setdefault(signature(F),[]).append(F)
    pair_panels=tuple((F,G,signature(F)==signature(G),is_scalar(sub(F,G))) for F in matrices for G in matrices)
    conjugation_tests=0;conjugation_exact=True
    for F in matrices:
        for U in UNITS:
            UF=conjugate(U,F)
            for X in BASIS:
                conjugation_tests+=1
                conjugation_exact &= ad(UF,conjugate(U,X))==conjugate(U,ad(F,X))
    fibre_sizes=tuple(sorted(len(v) for v in groups.values()))
    reps_exact=all(len({normalized(F) for F in fibre})==1 for fibre in groups.values())
    pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
    checks={
        "source_pins_exact":all(r["exact"] for r in pins),
        "eighty_one_curvature_candidates":len(matrices)==81,
        "all_6561_pairs_tested":len(pair_panels)==6561,
        "same_ad_iff_central_difference":all(eq==central for _,_,eq,central in pair_panels),
        "normal_form_constant_on_fibres":reps_exact,
        "normal_form_separates_fibres":len({normalized(F) for F in matrices})==len(groups),
        "bounded_fibres_have_sizes_one_to_three":set(fibre_sizes)=={1,2,3},
        "nontrivial_central_fibres_exist":max(fibre_sizes)==3,
        "observer_is_not_injective":len(groups)<len(matrices),
        "conjugation_tests_complete":conjugation_tests==81*8*4,
        "conjugation_covariance_exact":conjugation_exact,
        "central_shift_invisible":all(signature(add(F,scalar(c)))==signature(F) for F in matrices for c in (-3,-1,0,2,5)),
        "chosen_unit_transports_source":conjugate(UNITS[4],mat((1,2,0,-1)))==mat((-1,0,2,1)),
        "residual_does_not_choose_central_coordinate":signature(scalar(0))==signature(scalar(2)) and scalar(0)!=scalar(2),
        "no_square_root_existence_claim":True,
        "no_historical_replay":True}
    payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,
        "observer":{"source":"curvature candidates F in M2(Z)","target":"inner derivations ad_F on M2(Z)","fibre_law":"ad_F=ad_G iff F-G is scalar","normal_form":"F-F00 I"},
        "bounded_census":{"matrices":len(matrices),"pairs":len(pair_panels),"image_points":len(groups),"fibre_size_histogram":{s:fibre_sizes.count(s) for s in sorted(set(fibre_sizes))}},
        "transport":{"units":"eight signed permutation matrices","tests":conjugation_tests,"law":"ad_{UFU^-1}(UXU^-1)=U ad_F(X) U^-1","exact":conjugation_exact},
        "discovery":"the inner-curvature observer is a central-torsor quotient; conjugation transports a chosen curvature, while the residual alone cannot choose its central coordinate",
        "scope_warning":"the full-matrix central-fibre theorem classifies curvature candidates already supplied; it neither proves that every derivation has a Lozenge square root F=A^2 nor transports the paper's full Hodge package",
        "historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
    return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
    p=evidence_payload();raw=evidence_bytes();committed=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);c=p["bounded_census"]
    return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"curvatures":c["matrices"],"pair_panels":c["pairs"],"inner_derivations":c["image_points"],"conjugation_tests":p["transport"]["tests"],"checks":p["check_count"],"passed":p["passed"]-int(not committed),"failures":p["failures"]+int(not committed),"historical_work_replays":0,"conclusion":"matrix-Lozenge-curvature-lifts-form-central-torsor-fibres-with-covariant-chosen-transport","digest":""})
def self_check(freeze=True,committed=True):
    r=build_report(committed);assert r["failures"]==0 and (r["curvatures"],r["pair_panels"],r["conjugation_tests"])==(81,6561,2592) and r["checks"]==r["passed"]==16 and r["digest"]==digest({**r,"digest":""})
    if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
    return r
def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
    if a.emit_evidence:print(evidence_bytes().decode(),end="");return
    print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
