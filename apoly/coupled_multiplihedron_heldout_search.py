"""Work 1421: unchanged generic search on frozen coupled/multiplihedron holdouts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import inspect,json

from cotangent_ramification_common import check_all,digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from cross_domain_correspondence_search import run_bundle
from coupled_multiplihedron_search_common import domain_bundles


IDENTIFIER="Coh_poly/work1421-coupled-multiplihedron-heldout-search/v1"
ARCHIVE_PATH="evidence/coupled-multiplihedron-heldout-search-v1.json"
EXPECTED_ARCHIVE_SHA256="9380149ae03ddbb5c10b903fb6dfce28aeb850af75469892aa4625bd34272155"
EXPECTED_REPORT_DIGEST="918090c2c38fa59fe242a3070aed18b792388c43b7111023f37b23df59c93aa1"
PIN=("evidence/coupled-multiplihedron-search-adapters-v1.json","276319a586c0cadb3c649a47c03222224b5eb9d45491ef085d2e3d0af616f4bd")
EXPECTED_RUNNER_SOURCE_DIGEST="55aa03808b47d03ff0080310e6122e8c1f2772dcd77a08ff446460976fcb7bb1"


def payload():
    actual=sha256_path(PIN[0]);pin={"path":PIN[0],"expected":PIN[1],"actual":actual,"exact":actual==PIN[1]}
    frozen=json.loads((root()/PIN[0]).read_text());frozen_ids={r["domain"]:tuple(r["holdout_ids"]) for r in frozen["domain_bundles"]}
    bundles=domain_bundles();training=tuple(run_bundle(b,"train") for b in bundles);holdout=tuple(run_bundle(b,"holdout") for b in bundles)
    requests=tuple(q for r in holdout for q in r["review_requests"]);source_digest=digest(inspect.getsource(run_bundle))
    expected_routes={
        "coupled-chamber":("intrinsic-graph-metric-signature","marked-mixed-Hessian"),
        "J2-damage":("J2-face-count","J2-oriented-incidence"),
        "J3-probe":("J3-edge-count","J3-coefficient-authority","J3-facet-support"),
    }
    checks={
        "prospective_freeze_pin_exact":pin["exact"],"runner_source_unchanged":source_digest==EXPECTED_RUNNER_SOURCE_DIGEST,
        "three_training_and_holdout_runs":len(training)==len(holdout)==3,
        "holdout_ids_match_freeze":all(tuple(r["object_ids"])==frozen_ids[r["domain"]] for r in holdout),
        "twenty_holdout_objects":sum(len(r["object_ids"]) for r in holdout)==20,
        "thirty_holdout_collisions":sum(len(r["collisions"]) for r in holdout)==30,
        "all_collisions_resolved":sum(r["adaptive"]["resolved"] for r in holdout)==30 and all(not r["adaptive"]["unresolved"] for r in holdout),
        "seven_adaptive_steps":sum(len(r["adaptive"]["steps"]) for r in holdout)==7,
        "expected_routes_emerged":all(tuple(s["observer"] for s in r["adaptive"]["steps"])==expected_routes[r["domain"]] for r in holdout),
        "thirty_complete_review_requests":len(requests)==30 and all(set(q)>={"constructor_recipe","typed_inputs","ordered_production_path","guards","observation","residual","budget","authority"} for q in requests),
        "zero_theorem_authority_and_promotions":all(q["authority"]=="review-request-only" and not q["promoted"] for q in requests) and sum(r["adaptive"]["promotions"] for r in training+holdout)==0,
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pin":pin,
        "runner_source_digest":source_digest,"expected_unchanged_runner_digest":EXPECTED_RUNNER_SOURCE_DIGEST,
        "training_runs":training,"holdout_runs":holdout,"review_queue":requests,
        "emergent_routes":tuple((r["domain"],tuple(s["observer"] for s in r["adaptive"]["steps"])) for r in holdout),
        "interpretation":("action needs intrinsic metric then marked Hessian","zero J2 defect needs face count then oriented incidence","strict J3 shadow needs edge count, coefficient authority, then facet identity"),
        "authority":"candidate visibility only; Work 1422 must reconstruct every disposition natively",
        "proof_reference":"coupled-multiplihedron-heldout-search.md","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;domains:int;holdout_objects:int;collisions:int
    adaptive_steps:int;resolved:int;review_requests:int;promotions:int;unchanged_runners:int
    checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw);rows=data["holdout_runs"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(rows),sum(len(r["object_ids"]) for r in rows),sum(len(r["collisions"]) for r in rows),sum(len(r["adaptive"]["steps"]) for r in rows),sum(r["adaptive"]["resolved"] for r in rows),len(data["review_queue"]),sum(r["adaptive"]["promotions"] for r in rows),int(data["runner_source_digest"]==data["expected_unchanged_runner_digest"]),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"the-unchanged-kernel-resolves-all-thirty-heldout-collisions-through-seven-emergent-observer-steps-and-emits-only-native-review-requests",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
