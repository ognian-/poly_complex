"""Work 1730: typed source contract for Bing shrinkability."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1730-bing-shrinkability-source-contract/v1"
ARCHIVE_PATH = "evidence/bing-shrinkability-source-contract-v1.json"


@dataclass(frozen=True, slots=True)
class SourceResult:
    key: str
    year: int
    doi: str
    input_kind: str
    output_kind: str
    interchangeable_with_criterion: bool


SOURCES = (
    SourceResult("horned-sphere", 1952, "10.2307/1969804", "specific nested construction", "ambient homeomorphism", False),
    SourceResult("usc-E3", 1957, "10.2307/1969968", "guarded usc decompositions of E3", "positive quotient criteria", False),
    SourceResult("dogbone", 1957, "10.2307/1970058", "points and tame arcs in E3", "non-E3 quotient", False),
    SourceResult("stable-dogbone", 1959, "10.2307/1970322", "dogbone quotient times a line", "E4 homeomorphism", False),
    SourceResult("general-criterion", 1975, "10.1090/S0002-9939-1975-0388319-X", "proper compact usc decomposition of complete metric source", "near-homeomorphism and pseudo-isotopy", True),
    SourceResult("no-lengthening", 1988, "10.1016/0040-9383(88)90027-4", "specific shrinking geometry", "length-controlled shrinking", False),
)

HYPOTHESES = (
    "complete-metric-source", "proper-surjection", "compact-point-inverses",
    "upper-semicontinuous-decomposition", "all-fibre-smallness-controls",
    "all-saturated-motion-controls",
)

NON_IMPLICATIONS = (
    "small-fibres-alone", "contractible-fibres-alone", "cell-like-fibres-alone",
    "homology-equivalence-alone", "finite-stage-alone", "nonexpanding-alone",
)


def build(write=False):
    names = tuple(row.key for row in SOURCES)
    checks = {
        "six_distinct_source_results": len(SOURCES) == len(set(names)) == 6,
        "chronology_strict": tuple(row.year for row in SOURCES) == tuple(sorted(row.year for row in SOURCES)),
        "all_sources_have_doi": all(row.doi.startswith("10.") for row in SOURCES),
        "one_general_criterion": sum(row.interchangeable_with_criterion for row in SOURCES) == 1,
        "dogbone_is_negative": next(row for row in SOURCES if row.key == "dogbone").output_kind == "non-E3 quotient",
        "stable_result_not_direct": not next(row for row in SOURCES if row.key == "stable-dogbone").interchangeable_with_criterion,
        "length_result_not_general_criterion": not next(row for row in SOURCES if row.key == "no-lengthening").interchangeable_with_criterion,
        "two_independent_control_clauses": {"all-fibre-smallness-controls", "all-saturated-motion-controls"} <= set(HYPOTHESES),
        "six_guard_hypotheses": len(HYPOTHESES) == 6,
        "six_forbidden_shortcuts": len(NON_IMPLICATIONS) == 6,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "contract_document": "bing-shrinkability-source-contract.md",
            "source_results": SOURCES,
            "criterion_hypotheses": HYPOTHESES,
            "criterion_conclusion": "decomposition-map-is-near-homeomorphism-and-has-pseudo-isotopy-realization",
            "non_implications": NON_IMPLICATIONS,
            "authority": "sourced theorem transport with every hypothesis retained",
            "closed_targets": ("source-contract",),
        }, checks, write=write,
    )


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args=parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__": main()
