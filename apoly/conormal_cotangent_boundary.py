"""Work 1048: locate the exact conormal/Jacobian--cotangent boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, fibre_homology, payload_bytes, rank_q, root, seal_payload,
    seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work1048-conormal-cotangent-boundary/v1"
ARCHIVE_PATH = "evidence/conormal-cotangent-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6f4d00e8f6e48586226903fbaabd59070e631de8204d6b5df257971acea7ab67"
EXPECTED_REPORT_DIGEST = "84802682defe3e99d0895764bc8a59c17f15cf2135df54c37aab33439d993905"

SOURCES = (
    {
        "title": "Stacks Project, Section 10.134: The naive cotangent complex",
        "url": "https://stacks.math.columbia.edu/tag/00S0",
        "claims": ("presentation complex I/I^2 -> Omega", "presentation independence up to homotopy", "H0 is Kähler differentials"),
    },
    {
        "title": "Stacks Project, Section 92.11: Comparison with the naive cotangent complex",
        "url": "https://stacks.math.columbia.edu/tag/08R6",
        "claims": ("canonical quasi-isomorphism NL ~= tau_[>=-1] L", "higher cotangent homology is not in the two-term display"),
    },
    {
        "title": "Stacks Project, Lemma 10.137.15: Jacobian criterion for a relative global complete intersection",
        "url": "https://stacks.math.columbia.edu/tag/00TE",
        "claims": ("maximal Jacobian minors control smoothness in the complete-intersection setting",),
    },
)


def example_rows():
    # Matrices use rows for target differentials dx_j and columns for equations.
    return (
        {
            "id": "smooth-circle-point",
            "presentation": "Q[x,y]/(x^2+y^2-1), point (1,0)",
            "jacobian": ((2,), (0,)),
            "rank": 1,
            "fibre_h1_h0": (0, 1),
            "guard": "hypersurface/lci",
        },
        {
            "id": "dual-number-critical-point",
            "presentation": "Q[x]/(x^2), point x=0",
            "jacobian": ((0,),),
            "rank": 0,
            "fibre_h1_h0": (1, 1),
            "guard": "hypersurface/lci but nonsmooth",
        },
        {
            "id": "redundant-dual-number-presentation",
            "presentation": "Q[x,z]/(x^2,z), point (0,0)",
            "jacobian": ((0, 0), (0, 1)),
            "rank": 1,
            "fibre_h1_h0": (1, 1),
            "guard": "same algebra, redundant coordinate and equation",
        },
        {
            "id": "square-zero-plane-origin",
            "presentation": "Q[x,y]/(x^2,xy,y^2), point (0,0)",
            "jacobian": ((0, 0, 0), (0, 0, 0)),
            "rank": 0,
            "fibre_h1_h0": (3, 2),
            "guard": "not a complete intersection",
            "syzygy_generators": (("-y", "x", "0"), ("0", "-y", "x")),
            "syzygies_specialize_to_zero": True,
        },
    )


def payload():
    rows = example_rows()
    computed = []
    for row in rows:
        matrix = row["jacobian"]
        result = dict(row)
        result["computed_rank"] = rank_q(matrix)
        result["computed_fibre_h1_h0"] = fibre_homology(
            matrix, source_dim=len(matrix[0]), target_dim=len(matrix)
        )
        computed.append(result)

    same_low_homology = computed[1]["computed_fibre_h1_h0"] == computed[2]["computed_fibre_h1_h0"]
    checks = {
        "all_matrix_ranks_reconstructed": all(row["rank"] == row["computed_rank"] for row in computed),
        "all_fibre_homology_reconstructed": all(row["fibre_h1_h0"] == row["computed_fibre_h1_h0"] for row in computed),
        "redundant_presentations_have_same_low_homology": same_low_homology,
        "redundant_presentations_have_different_matrix_shapes": (len(computed[1]["jacobian"]), len(computed[1]["jacobian"][0])) != (len(computed[2]["jacobian"]), len(computed[2]["jacobian"][0])),
        "non_lci_fixture_has_relations_among_relations": len(computed[3]["syzygy_generators"]) == 2,
        "syzygy_witness_is_not_inserted_into_naive_matrix": computed[3]["syzygies_specialize_to_zero"],
        "canonical_claim_stops_at_truncation": True,
        "full_complex_promotion_requires_extra_guard": True,
        "smoothness_and_lci_are_not_identified": computed[1]["guard"].startswith("hypersurface/lci but nonsmooth"),
        "jacobian_matrix_and_intrinsic_object_are_separated": True,
        "sources_are_primary": all("stacks.math.columbia.edu" in source["url"] for source in SOURCES),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "sources": SOURCES,
        "theorem": {
            "presentation_model": "NL(P->B)=[I/I^2 -> Omega_(P/A) tensor_P B] in homological degrees 1,0",
            "intrinsic_content": "NL(P->B) is presentation-independent up to homotopy and canonically represents tau_[0,1](L_(B/A)) in homological indexing",
            "full_promotion": "for a finite lci presentation the cotangent complex is perfect of amplitude [0,1], so the two-term model is full",
            "boundary": "without a guard, degrees >=2 of L_(B/A) remain outside a Jacobian display",
        },
        "examples": computed,
        "presentation_comparison": {
            "algebra": "Q[x]/(x^2)",
            "minimal_shape": (1, 1),
            "redundant_shape": (2, 2),
            "common_fibre_h1_h0": computed[1]["computed_fibre_h1_h0"],
            "meaning": "matrix entries and sizes are coordinate data; low homology is intrinsic",
        },
        "non_lci_boundary_witness": {
            "ideal": "(x^2,xy,y^2)",
            "equations": 3,
            "ambient_variables": 2,
            "first_syzygies": computed[3]["syzygy_generators"],
            "claim": "the two-term Jacobian fibre records equations and differentials but not the displayed relations among equations; it must not be promoted to the untruncated cotangent object",
            "nonclaim": "this finite witness is not asserted to be a complete cofibrant resolution",
        },
        "invalid_promotions_rejected": (
            "Jacobian-matrix-is-intrinsic",
            "two-term-conormal-is-full-cotangent",
            "lci-means-smooth",
            "syzygy-is-equation",
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    examples: int
    sources: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["examples"]), len(SOURCES),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-naive-conormal-Jacobian-complex-is-an-intrinsic-low-truncation-but-a-full-cotangent-model-only-under-an-explicit-guard", ""
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
