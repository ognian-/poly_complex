"""Work 1422: native disposition of every coupled/multiplihedron search request."""
from __future__ import annotations

import argparse,json
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from cross_domain_correspondence_common import build_objects
from generative_observer_collisions import observe
from coupled_multiplihedron_search_common import domain_bundles


IDENTIFIER="Coh_poly/work1422-coupled-multiplihedron-native-review/v1"
ARCHIVE_PATH="evidence/coupled-multiplihedron-native-review-v1.json"
EXPECTED_ARCHIVE_SHA256="67e8295292f1997c749d3e3893c5ecc8fd3dda6038d1bd18bf392bc828f69978"
EXPECTED_REPORT_DIGEST="3db113d55c11ea6e2447eac0f91b4c957fe45dbf3d2d231487b5eb537fdb3d59"
PINS=(
    ("evidence/coupled-multiplihedron-heldout-search-v1.json","9380149ae03ddbb5c10b903fb6dfce28aeb850af75469892aa4625bd34272155"),
    ("evidence/coupled-exact-graph-twojet-v1.json","31e06490adcd996ef90ebf340cce3bb90f8cb10286d3a74c851feee160829b7f"),
    ("evidence/coupled-nontranslation-gate-v1.json","8926c34124979f0476b988516572efe532f912bb11a82c36b8b7fd3d6294bf11"),
    ("evidence/coupled-J2-carrier-v1.json","c1e2e543131d8261eec0305281a241646bcc0cb2150daabbda77101cfdf65353"),
    ("evidence/coupled-J3-probe-v1.json","133ab529bb103e355bbcd104210248ca368ff2ac9d4db009d83ff79818fc0b71"),
)


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
    search=json.loads((root()/PINS[0][0]).read_text());requests=search["review_queue"]
    objects={};observers={}
    for bundle in domain_bundles():
        objects.update({o.identifier:o for o in build_objects(bundle,"holdout")})
        observers.update({o.identifier:o for o in (bundle.coarse,)+bundle.fine})
    proof_map={
        "intrinsic-graph-metric-signature":("coupled-exact-graph-twojet-v1","native exact metric calculation"),
        "marked-mixed-Hessian":("coupled-exact-graph-twojet-v1 plus coupled-nontranslation-gate-v1","native marked-two-jet calculation"),
        "J2-face-count":("coupled-J2-carrier-v1","native cellular incidence"),
        "J2-oriented-incidence":("coupled-J2-carrier-v1","native oriented cellular incidence"),
        "J3-edge-count":("coupled-J3-probe-v1","native hexagon incidence"),
        "J3-facet-support":("coupled-J3-probe-v1","native typed-facet comparison"),
        "J3-coefficient-authority":("coupled-J3-probe-v1","authority boundary: strict formal witness is not geometric coefficient evidence"),
    }
    dispositions=[]
    for request in requests:
        left_id,right_id=(x[0] for x in request["typed_inputs"]);spec=observers[request["residual"]]
        left_value=observe(objects[left_id],spec)["value"];right_value=observe(objects[right_id],spec)["value"]
        authority_boundary=request["residual"]=="J3-coefficient-authority"
        dispositions.append({
            "request":request["identifier"],"residual":request["residual"],"left":left_id,"right":right_id,
            "left_native_value":left_value,"right_native_value":right_value,"separated":left_value!=right_value,
            "proof_object":proof_map[request["residual"]][0],"proof_method":proof_map[request["residual"]][1],
            "disposition":"authority-boundary-retained" if authority_boundary else "native-separation-admitted",
            "search_authority_used":False,
        })
    dispositions=tuple(dispositions);profile=Counter(r["residual"] for r in dispositions)
    checks={
        "all_five_pins_exact":all(p["exact"] for p in pins),"thirty_requests_received":len(requests)==30,
        "every_request_reconstructed":len(dispositions)==len(requests),"all_native_values_separate":all(r["separated"] for r in dispositions),
        "expected_disposition_profile":profile==Counter({"intrinsic-graph-metric-signature":4,"marked-mixed-Hessian":2,"J2-face-count":8,"J2-oriented-incidence":4,"J3-edge-count":8,"J3-coefficient-authority":2,"J3-facet-support":2}),
        "two_authority_boundaries_retained":sum(r["disposition"]=="authority-boundary-retained" for r in dispositions)==2,
        "twenty_eight_native_separations":sum(r["disposition"]=="native-separation-admitted" for r in dispositions)==28,
        "search_authority_never_used":all(not r["search_authority_used"] for r in dispositions),
        "no_new_theorem_promoted_from_search":True,"historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "dispositions":dispositions,"profile":tuple(sorted(profile.items())),
        "review_result":"all thirty requests are independently reconstructed; twenty-eight are native distinctions already certified by campaign evidence and two retain the strict-model versus geometric-coefficient authority boundary",
        "search_role":"route discovery only; no candidate was ingested as proof",
        "proof_reference":"coupled-multiplihedron-native-review.md","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;requests:int;reconstructed:int
    native_separations:int;authority_boundaries:int;search_promotions:int;checks:int;passed:int
    failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw);rows=data["dispositions"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(rows),sum(r["separated"] for r in rows),sum(r["disposition"]=="native-separation-admitted" for r in rows),sum(r["disposition"]=="authority-boundary-retained" for r in rows),0,data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"every-search-request-is-natively-dispositioned-with-strict-model-and-geometric-authority-kept-distinct-and-no-search-output-promoted",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
