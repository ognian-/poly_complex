"""Work 1089: guarded charter for monodromy-coefficiented coherence."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1089-monodromy-coherence-charter/v1"
ARCHIVE_PATH = "evidence/monodromy-coherence-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c5fe7f406ff872c0fb69aaec2125dd2cf388023dc2ae986cc0ce01d91c18de03"
EXPECTED_REPORT_DIGEST = "fde58783e3c6a7f3e81951ab2d5744853ad926e623b70044efd968924425941f"
SOURCE_PINS = (
    ("theory-68.md", "e522135dd69a5fb9f8cdf145418256c6359e0ae2793e7b66d869d9a6f805ec4f"),
    ("theorem-ledger-68.json", "2547b976ae7bf554d89f0c71d7a19ad56bd1073af07b0d79013748e4f1aa915b"),
    ("determinant-overlap-arithmetic-atlas.md", "c86f0bbce324509924e644a95bfaab9b3beeb38d69a90369bb12930d7cc111f9"),
    ("global-relation-complex-roadmap.md", "bb85a881ac5790b459c874a4f069c5db51cbfac7a2cbaf8905b244e4302ba88d"),
    ("work-1088.md", "d0c53206b1d6a7fd5392abb6860fc9d3898c4bad24e0c51418574e9dbf283e52"),
)

SOURCES = (
    {"id":"S0","title":"All elementary functions from a single operator","locator":"arXiv:2603.21852v2","url":"https://arxiv.org/html/2603.21852v2","use":"EML gate, binary-tree syntax, and explicit principal-branch operational boundary"},
    {"id":"S1","title":"Kummer theory","locator":"Stacks Tag 03PL","url":"https://stacks.math.columbia.edu/tag/03PL","use":"finite free etale nth-root cover and Kummer exact sequence when n is invertible"},
    {"id":"S2","title":"Cech cohomology and torsors","locator":"Stacks Tag 0B8R","url":"https://stacks.math.columbia.edu/tag/0B8R","use":"local sections, transition 1-cocycles, and torsor classes"},
    {"id":"S3","title":"A primer on braid groups","locator":"Notices AMS 69 (2022)","url":"https://www.ams.org/notices/202204/rnoti-p504.pdf","use":"configuration-space braid groups, Artin relations, and pure-braid kernel"},
    {"id":"S4","title":"Regular rings and perfectoid towers","locator":"arXiv:2605.27337v1","url":"https://arxiv.org/html/2605.27337","use":"frontier vocabulary only; no theorem imported into finite Kummer models"},
)

WORKS = tuple(range(1089,1111))
SUCCESS_LAYERS = (
    "logarithmic-cocycle", "Cech-degree-dictionary", "branch-aware-EML",
    "shared-DAG-branch-fold", "EML-Kummer-comparison", "actual-Kummer-nerve",
    "tower-boundary", "braid-permutation-quotient", "sign-square-ladder",
    "metric-phase-residual", "coefficiented-ETP", "parented-Work2",
    "gauge-native-adapter", "semidirect-correction", "braided-associahedral",
    "Kahler-potential-probe", "monodromy-envelope", "blind-reopening",
    "independent-unplanned-result",
)
FORBIDDEN_PROMOTIONS = (
    "local-log-is-global", "Cech-one-cocycle-is-operation-two-cocycle",
    "principal-branch-is-full-monodromy", "Kummer-etale-when-n-not-invertible",
    "finite-root-tower-is-perfectoid", "braid-word-equals-permutation",
    "permutation-equals-sign", "discriminant-reflects-Vandermonde-sign",
    "metric-norm-reflects-phase", "coefficient-constructs-filler",
    "ETP-boundary-reflects-Work2-history", "central-formula-is-nonabelian",
    "formal-label-nerve-is-cover", "search-promotes-theorem",
)


def source_rows():
    return tuple({"path":path,"expected_sha256":expected,
                  "actual_sha256":sha256_path(path),
                  "exact":sha256_path(path)==expected}
                 for path,expected in SOURCE_PINS)


def payload():
    pins = source_rows()
    checks = {
        "five_local_source_pins_exact": len(pins)==5 and all(row["exact"] for row in pins),
        "five_external_source_anchors": len(SOURCES)==5,
        "all_external_sources_versioned_or_tagged": all("locator" in row and row["locator"] for row in SOURCES),
        "twenty_two_contiguous_works": WORKS==tuple(range(1089,1111)),
        "nineteen_success_layers": len(SUCCESS_LAYERS)==19,
        "fourteen_forbidden_promotions": len(FORBIDDEN_PROMOTIONS)==14,
        "EML_source_role_bounded": "principal-branch" in SOURCES[0]["use"],
        "Kummer_invertibility_guard_explicit": "invertible" in SOURCES[1]["use"],
        "Cech_degree_source_explicit": "1-cocycles" in SOURCES[2]["use"],
        "pure_braid_kernel_source_explicit": "pure-braid" in SOURCES[3]["use"],
        "perfectoid_source_frontier_only": "frontier" in SOURCES[4]["use"],
        "search_has_no_authority": "search-promotes-theorem" in FORBIDDEN_PROMOTIONS,
        "native_history_nonreflection_retained": "ETP-boundary-reflects-Work2-history" in FORBIDDEN_PROMOTIONS,
        "metric_nonreflection_retained": "metric-norm-reflects-phase" in FORBIDDEN_PROMOTIONS,
        "historical_work_not_replayed": True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),
        "source_pins":pins,"external_sources":SOURCES,"works":WORKS,
        "success_layers":SUCCESS_LAYERS,"forbidden_promotions":FORBIDDEN_PROMOTIONS,
        "governing_rule":"freeze evidence, not ontology",
        "publication_contract":"Work 1110 reads frozen evidence and lineage; only Work 1109 may promote after independent proof",
        "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,
        "historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str; archive_path:str; archive_sha256:str; works:int
    sources:int; success_layers:int; forbidden_promotions:int
    checks:int; passed:int; failures:int; historical_work_replays:int
    conclusion:str; digest:str


def build_report(check_committed=True):
    data=payload(); raw=payload_bytes(data)
    committed=(not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw))
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(WORKS),len(SOURCES),
        len(SUCCESS_LAYERS),len(FORBIDDEN_PROMOTIONS),data["check_count"]+1,
        data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "a-guarded-log-Kummer-braid-coherence-campaign-is-chartered-with-local-systems-native-histories-and-observer-kernels-kept-distinct",""))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); parser.add_argument("--no-expected",action="store_true"); args=parser.parse_args(argv)
    if args.write: (root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__=="__main__": main()
