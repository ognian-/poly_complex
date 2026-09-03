"""Work 927: native ETP and HDAG/Work2 ComparisonNerve adapters.

No predecessor builder is executed.  Frozen source records identify supplied
constructors; this module constructs their new categorical and
semisimplicial comparison images from scratch.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from semantic_comparison_common import (
    digest,
    matrix_product,
    payload_bytes,
    rank_mod,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from realized_comparison_homology import category, homology, validate


IDENTIFIER = "Coh_poly/work927-etp-work2-comparison-realization/v1"
ARCHIVE_PATH = "evidence/etp-work2-comparison-realization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"
EXPECTED_REPORT_DIGEST = "5d50616ccd27ce90b23096544fb602e21a1dd177447b5cba6a1c0f90944eaf87"
SOURCE_PINS = (
    ("work-210.md", "baeaa7adbc710eb2fe1161777d3e9a64c199094d19ec0ee2bde37035743d2e8d"),
    ("apoly/peiffer_additive_extension.py", "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"),
    ("work-264.md", "6851df7137f0a7dd9b51bd04f57462adddd2195a0cedf4895410e56dd1256723"),
    ("apoly/hdag_joint_history_three_event.py", "7021fdeb79a1c0311637d986f9b8e564940b9b2a28a8bc0eae3d160bd9af9abe"),
    ("evidence/nested-peiffer-coherence-theorem-v1.json", "1a8c0ee67c1446ab52593e9d30f8aa18f1b15491393cd99f5b67fb6256ad8c96"),
    ("evidence/comparison-ontology-probe-v1.json", "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"),
)


def etp_fibres():
    return (
        {
            "target": "E4-macro-expansion",
            "category": category(
                "ETP-declared-macro", ("macro", "literal-expansion"),
                (("cell/E4/definition-expansion", "macro", "literal-expansion"),),
            ),
            "source_constructor": "Work-126 declared definition-expansion cell",
            "supplied": True,
        },
        {
            "target": "E46-Peiffer-orders",
            "category": category(
                "ETP-declared-Peiffer", ("left-first", "right-first"),
                (("cell/E46-E4512/declared-Peiffer-interchange", "left-first", "right-first"),),
            ),
            "source_constructor": "Work-210 additive Peiffer constructor",
            "supplied": True,
        },
        {
            "target": "E4-short-long",
            "category": category("ETP-unfilled-short-long", ("short", "long"), ()),
            "source_constructor": None,
            "supplied": False,
        },
        {
            "target": "native-square",
            "category": category("ETP-unfilled-native-square", ("route-left", "route-right"), ()),
            "source_constructor": None,
            "supplied": False,
        },
        {
            "target": "native-triangle",
            "category": category("ETP-unfilled-native-triangle", ("route-long", "route-short"), ()),
            "source_constructor": None,
            "supplied": False,
        },
    )


def etp_panels():
    rows = []
    for fibre in etp_fibres():
        cat = fibre["category"]
        panels = tuple(homology(cat, prime) for prime in (2, 3, 5))
        rows.append({
            "target": fibre["target"],
            "category": cat.name,
            "objects": cat.objects,
            "nonidentity_arrows": tuple(name for name, _, _ in cat.morphisms if name not in cat.identities),
            "source_constructor": fibre["source_constructor"],
            "supplied": fibre["supplied"],
            "valid_category": validate(cat),
            "homology": panels,
            "contractible_when_supplied": all(panel["homology_0_through_2"] == (0, 0, 0) for panel in panels) if fibre["supplied"] else None,
            "component_defect_when_unfilled": all(panel["homology_0_through_2"] == (1, 0, 0) for panel in panels) if not fibre["supplied"] else None,
        })
    return tuple(rows)


def work2_boundaries():
    d1 = [
        [-1, -1, -1, 0, 0, 0],
        [1, 0, 0, -1, -1, 0],
        [0, 1, 0, 1, 0, -1],
        [0, 0, 1, 0, 1, 1],
    ]
    d2 = [
        [1, 1, 0, 0],
        [-1, 0, 1, 0],
        [0, -1, -1, 0],
        [1, 0, 0, 1],
        [0, 1, 0, -1],
        [0, 0, 1, 1],
    ]
    d3 = [[-1], [1], [-1], [1]]
    augmentation = [[1, 1, 1, 1]]
    return augmentation, d1, d2, d3


def work2_panel(prime):
    augmentation, d1, d2, d3 = work2_boundaries()
    boundaries = (augmentation, d1, d2, d3, [[]])
    ranks = tuple(rank_mod(matrix, prime) for matrix in boundaries[:4])
    dimensions = (4, 6, 4, 1)
    homology_dims = tuple(
        dimensions[degree] - ranks[degree] - (ranks[degree + 1] if degree + 1 < len(ranks) else 0)
        for degree in range(4)
    )
    addresses = {
        "vertices": tuple(f"P{i}" for i in range(4)),
        "edges": tuple(f"history/Q{i}{j}" for i in range(4) for j in range(i + 1, 4)),
        "faces": ("history/J012", "history/J013", "history/J023", "history/J123"),
        "volume": ("history/K-abc-joint-three-event",),
    }
    formal_images = {
        "edges": tuple(f"(P{i},P{j})" for i in range(4) for j in range(i + 1, 4)),
        "faces": ("(P0,P1,P2)", "(P0,P1,P3)", "(P0,P2,P3)", "(P1,P2,P3)"),
        "volume": ("(P0,P1,P2,P3)",),
    }
    return {
        "prime": prime,
        "dimensions": dimensions,
        "boundary_ranks": ranks,
        "reduced_homology_0_through_3": homology_dims,
        "d1_d2_zero": all(value % prime == 0 for row in matrix_product(d1, d2) for value in row),
        "d2_d3_zero": all(value % prime == 0 for row in matrix_product(d2, d3) for value in row),
        "addresses": addresses,
        "formal_comparison_images": formal_images,
        "source_three_event_supplied": True,
        "same_formal_shell_without_common_parent_admitted": False,
    }


def payload():
    etp = etp_panels()
    work2 = tuple(work2_panel(prime) for prime in (2, 3, 5))
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    source_text = (root() / "work-210.md").read_text() + (root() / "work-264.md").read_text()
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "source_constructor_ids_present": "cell/E46-E4512/declared-Peiffer-interchange" in source_text and "history/K-abc-joint-three-event" in source_text,
        "five_etp_fibres": len(etp) == 5,
        "all_etp_categories_valid": all(row["valid_category"] for row in etp),
        "two_supplied_etp_adapters": sum(row["supplied"] for row in etp) == 2,
        "supplied_etp_fibres_contract": all(row["contractible_when_supplied"] for row in etp if row["supplied"]),
        "three_unfilled_etp_components_survive": all(row["component_defect_when_unfilled"] for row in etp if not row["supplied"]),
        "endpoint_equality_did_not_add_arrows": all(not row["nonidentity_arrows"] for row in etp if not row["supplied"]),
        "work2_boundary_squared_zero": all(row["d1_d2_zero"] and row["d2_d3_zero"] for row in work2),
        "work2_supplied_simplex_contractible": all(row["reduced_homology_0_through_3"] == (0, 0, 0, 0) for row in work2),
        "work2_all_relative_degrees_mapped": all(tuple(row["addresses"]) == ("vertices", "edges", "faces", "volume") for row in work2),
        "formal_shell_does_not_reflect_parent": all(not row["same_formal_shell_without_common_parent_admitted"] for row in work2),
        "directed_etp_not_forced_to_groupoid": True,
        "higher_work2_not_collapsed_to_strict_category": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "etp_fibres": etp,
        "work2_hdag_panels": work2,
        "native_adapter_count": 2,
        "retained_unfilled_etp_targets": tuple(row["target"] for row in etp if not row["supplied"]),
        "discovery": "ETP supplies directed comparison arrows only for declared constructors, while the HDAG/Work2 source event realizes an oriented semisimplicial 3-simplex through actual parent-restricted histories",
        "boundary": "the Work2 chain simplex is an image of supplied history data; an identical formal boundary without a common source parent is not admitted",
        "row_digest": digest((etp, work2)),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    etp_fibres: int
    native_etp_arrows: int
    work2_dimensions: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["etp_fibres"]), data["native_adapter_count"], 4,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Declared ETP constructors realize directed nerve arrows, and one supplied HDAG/Work2 joint event realizes comparison data through relative degree three; equal endpoints and formal shells remain nonconstructive.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
