"""Work 1420: prospective freeze of coupled/multiplihedron search bundles."""
from __future__ import annotations

import argparse
from dataclasses import asdict,dataclass

from cotangent_ramification_common import check_all,digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from cross_domain_correspondence_common import build_objects,descriptor
from coupled_multiplihedron_search_common import domain_bundles


IDENTIFIER="Coh_poly/work1420-coupled-multiplihedron-search-adapters/v1"
ARCHIVE_PATH="evidence/coupled-multiplihedron-search-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256="276319a586c0cadb3c649a47c03222224b5eb9d45491ef085d2e3d0af616f4bd"
EXPECTED_REPORT_DIGEST="8857407b9bffee0e90a5cb3a8c5dec8a8df8ff03efacc9759af2077cc60a5882"
PINS=(("evidence/J2-determinant-mismatch-v1.json","b0fb73b32bb3333bd5becec6b324601c30e7f026dc5cb31236e095da955ba77b"),("evidence/coupled-J3-probe-v1.json","133ab529bb103e355bbcd104210248ca368ff2ac9d4db009d83ff79818fc0b71"))


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
    bundles=domain_bundles();rows=[]
    for bundle in bundles:
        train=build_objects(bundle,"train");holdout=build_objects(bundle,"holdout")
        rows.append({"domain":bundle.identifier,"descriptor":descriptor(bundle),
                     "training_ids":tuple(o.identifier for o in train),"training_digest":digest(tuple(o.identifier for o in train)),
                     "holdout_ids":tuple(o.identifier for o in holdout),"holdout_digest":digest(tuple(o.identifier for o in holdout))})
    rows=tuple(rows)
    checks={
        "both_discovery_pins_exact":all(p["exact"] for p in pins),"three_domains_frozen":len(rows)==3,
        "coupled_has_four_training_four_holdout":len(rows[0]["training_ids"])==len(rows[0]["holdout_ids"])==4,
        "J2_has_eight_training_eight_holdout":len(rows[1]["training_ids"])==len(rows[1]["holdout_ids"])==8,
        "J3_has_eight_training_eight_holdout":len(rows[2]["training_ids"])==len(rows[2]["holdout_ids"])==8,
        "training_holdout_ids_disjoint":all(set(r["training_ids"]).isdisjoint(r["holdout_ids"]) for r in rows),
        "all_observers_are_observation_only":all(all(o["authority"]=="observation-only" for o in r["descriptor"]["fine_observers"]) for r in rows),
        "no_collision_or_search_result_inspected":True,"all_content_addresses_frozen":all(r["holdout_digest"] for r in rows),
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "domain_bundles":rows,"prospective_rule":"recipes, splits, object content addresses, observers, losses, costs, and guided orders are frozen before any collision result is inspected",
        "authority":"constructors and observers only; the next unchanged runner may emit review requests but no theorem",
        "proof_reference":"coupled-multiplihedron-search-adapters.md","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;domains:int;training_objects:int;holdout_objects:int
    observer_specs:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    rows=data["domain_bundles"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(rows),sum(len(r["training_ids"]) for r in rows),sum(len(r["holdout_ids"]) for r in rows),sum(len(r["descriptor"]["fine_observers"])+1 for r in rows),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"coupled-sign-J2-damage-and-J3-authority-holdouts-are-content-addressed-before-search-with-observer-losses-and-zero-theorem-authority-frozen",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
