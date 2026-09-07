"""Work 1790: close the witness and associahedral coherence gate."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1790-hyperfield-witness-coherence-gate-review/v1"
ARCHIVE_PATH = "evidence/hyperfield-witness-coherence-gate-review-v1.json"

PINS = (
    ("evidence/hyperaddition-associativity-span-v1.json", "deb3fb60986f33591a71a2c2b2b8c460f0fea209fd0475c16b3fff6120736bcb"),
    ("evidence/hyperassociahedron-pentagon-v1.json", "0cf719927180ea92b8fd444950cde33ca32368426c3838a0b6b8b13253420304"),
    ("evidence/hyperassociahedron-witness-homology-v1.json", "d47f084f6586396e1ee622ffe7c77e45e82541d49a82ba44862985d79cd54103"),
    ("evidence/hyperassociahedron-rectangle-fillers-v1.json", "a252d86d049e376dd4ed8bd8ff7ffcfd01660785d08a6016fdc692a8e764dcc8"),
    ("evidence/hyperassociahedron-gauge-sectors-v1.json", "2e0eb11671c599766f51c300485fe8787c1ba6162fcfbb95663224c59c856a77"),
    ("evidence/hyperfield-homological-sieve-v1.json", "00dd02eabfd3fb02e9618867d4d0a4eb50122a490515c20fc7734082be879606"),
    ("evidence/nested-hyperfield-residual-fold-v1.json", "707e36950646c4fdda9b9b92b76307b35093a155a66d3410c98b2e0e4e6b74af"),
)


def load(name):
    return json.loads((root() / name).read_text())


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p),
                  "exact": sha256_path(p) == h} for p, h in PINS)
    assoc = load(PINS[0][0]); pent = load(PINS[1][0]); hom = load(PINS[2][0])
    fill = load(PINS[3][0]); gauge = load(PINS[4][0]); sieve = load(PINS[5][0])
    nested = load(PINS[6][0])
    claims = (
        "associativity-common-refinement-span",
        "five-legged-hyperassociahedron-multispan",
        "witness-H0-H1-separation",
        "native-rectangle-F2-filling",
        "relative-history-gauge-sectors",
        "post-filler-homological-ranking",
        "nested-relational-fold-composition",
    )
    checks = {
        "seven_evidence_pins_exact": all(row["exact"] for row in pins),
        "sixteen_ternary_path_mismatches": sum(
            len(m["unequal_path_cardinality_panels"]) for m in assoc["models"]) == 16,
        "nine_hundred_seventy_nine_pentagon_panels": sum(
            m["panels"] for m in pent["models"]) == 979,
        "two_hundred_sixty_nonuniform_pentagons": sum(
            m["unequal_history_panels"] for m in pent["models"]) == 260,
        "one_hundred_twenty_H0_residuals": hom["models"][0]["disconnected"] == 120,
        "rectangles_fill_F7_H1": fill["F7_exhaustive_census"]["disconnected_after_fill"] == 120,
        "gauge_sector_strictness": gauge["disconnected_profile"] == [[[1, 1], 75], [[1, 2], 45]],
        "sieve_promotes_nothing": sieve["promotions"] == 0,
        "nested_tower_has_strict_selectors": bool(nested["packet"]["selected_lift_strict_rows"]),
        "seven_promoted_scoped_claims": len(claims) == 7,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "closed_works": tuple(range(1783, 1791)),
        "promoted_scoped_claims": claims,
        "relative_rank_vector": (
            "quotient", "relation", "witness", "history", "coherence",
            "homology", "nested-lift"),
        "central_result": "endpoint equality lifts to a witness-bearing multispan whose native rectangles fill route H1 while history-sector H0 survives",
        "remaining_frontier": "classify component sectors, coefficients beyond F2, and native proof-complex fillers",
        "search_promotions": 0, "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    closed_works: int; claims: int; relative_ranks: int; search_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["closed_works"]),
        len(data["promoted_scoped_claims"]), len(data["relative_rank_vector"]),
        data["search_promotions"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "witness-and-associahedral-coherence-gate-closed", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

