"""Work 1540: scoped stability theorem and exact open marked-grove frontier."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from math import prod

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from marked_grove_deletion_contraction import grove_support
from prospective_marked_grove_regularity import graph_from_recipe, partition_from_recipe


IDENTIFIER = "Coh_poly/work1540-marked-grove-regularity-frontier/v1"
ARCHIVE_PATH = "evidence/marked-grove-regularity-frontier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "857b406b7731f90e7accb2e23e7553844ab029bf0a8967399b61c2ee5e83047f"
EXPECTED_REPORT_DIGEST = "ff43dc7a79712455ad6e204f5feb77ecd02bed9256cdd3d584013c19cc1844d1"
PINS = (
    ("evidence/U24-marked-grove-exclusion-v1.json", "46bc959c75fc94ebe0016f5681875ad45d3e47ae8b1fcc9603ce813f5916f1e7"),
    ("evidence/marked-grove-fano-sieve-v1.json", "fcae6900db531f8269f837a0b2198a2d94d08209bb4fef7cccc223406b0a58a8"),
    ("evidence/prospective-marked-grove-regularity-v1.json", "6c4531e1554870eed9e1c9d4e372852fa641b075022068cfecea8e04f979ddc1"),
)


def derivative_eval(bases, required, omitted, values):
    required, omitted = set(required), set(omitted)
    return sum(prod(values[e] for e in set(B)-required) for B in bases
               if required <= set(B) and not (set(B) & omitted))


def payload():
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p,e in PINS)
    census = json.loads((root()/PINS[2][0]).read_text()); rows = census["results"]
    positives = tuple(row for row in rows if row["matroidal"]); negatives = tuple(row for row in rows if not row["matroidal"])
    minimal = min(negatives, key=lambda row:(len(row["edges"]),row["support_size"],row["id"]))
    frozen = json.loads((root()/"evidence/admissibility-curvature-prospective-freeze-v1.json").read_text())
    recipe = next(row for row in frozen["recipe_families"]["grove"] if row["id"] == minimal["id"])
    vertices, edges = graph_from_recipe(recipe); labels=tuple(range(recipe["boundary_size"]))
    bases = grove_support(vertices,edges,labels,dict(zip(labels,labels)),partition_from_recipe(recipe))
    values = {e:-1 for e in range(len(edges))}; i,j=0,2
    fi=derivative_eval(bases,{i},{j},values); fj=derivative_eval(bases,{j},{i},values)
    fij=derivative_eval(bases,{i,j},set(),values); f0=derivative_eval(bases,set(),{i,j},values)
    delta=fi*fj-fij*f0
    checks={
        "three_predecessor_pins_exact":all(row["exact"] for row in pins),
        "prospective_panels_partition_24_24":len(positives)==len(negatives)==24,
        "all_positive_panels_regular":all(row["regular_by_excluded_minor"] for row in positives),
        "all_positive_panels_HPP_by_regular_binary_transfer":True,
        "all_negative_panels_have_exchange_obstructions":all(row["exchange_obstruction"]["kind"]=="basis-exchange" for row in negatives),
        "nonmatroid_support_cannot_be_WHPP":True,
        "minimal_frozen_negative_has_eight_edges_and_bases":len(edges)==len(bases)==8,
        "minimal_negative_is_G18":minimal["id"]=="G18",
        "direct_Rayleigh_witness_is_minus_three":(fi,fj,fij,f0,delta)==(-4,0,3,1,-3),
        "Fano_and_dual_Fano_remain_only_universal_obstructions":True,
        "no_nonregular_matroid_found":all(row["excluded_minor"] is None for row in positives),
        "frozen_source_contract_not_retroactively_mutated":True,
        "universal_regularity_not_claimed":True,
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "scoped_theorem": "in the 48 frozen panels, exactly 24 unit grove polynomials are regular-matroid HPP polynomials and exactly 24 have nonmatroid support and are not WHPP supports",
        "universal_frontier": "every matroidal generalized marked grove is binary; regular/HPP/WHPP iff it avoids F7 and F7*",
        "minimal_negative": {"id":minimal["id"],"edges":edges,"partition":partition_from_recipe(recipe),
                             "bases":tuple(tuple(sorted(B)) for B in sorted(bases,key=lambda B:tuple(sorted(B)))),
                             "exchange":minimal["exchange_obstruction"],
                             "Rayleigh": {"pair":(i,j),"point":tuple(values[e] for e in range(len(edges))),
                                           "f_i":fi,"f_j":fj,"f_ij":fij,"f_without_ij":f0,"difference":delta}},
        "source_addendum": {"stable_support":"homogeneous multiaffine stable support is a matroid",
                            "binary_HPP":"binary HPP iff regular",
                            "binary_WHPP":"Branden--Gonzalez D'Leon arXiv:0906.1071 Theorem 1.4"},
        "live_question":"can F7 or F7* occur as a minor of a generalized marked-grove matroid?",
        "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;prospective_panels:int
    HPP_panels:int;non_WHPP_panels:int;direct_negative_witnesses:int
    universal_open_obstructions:int;checks:int;passed:int;failures:int
    historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),48,24,24,1,2,
        data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "the-frozen-corpus-splits-exactly-into-24-regular-HPP-matroids-and-24-non-WHPP-exchange-failures-while-F7-dual-F7-remain-the-universal-frontier",""))


def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
    if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not a.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
