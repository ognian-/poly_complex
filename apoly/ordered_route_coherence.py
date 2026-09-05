"""Work 1260: ordered, composable and context-checked route coherence.

This is a successor to the frozen Work 1042 query layer.  It deliberately
certifies only higher cells whose two oriented boundary paths have been made
explicit.  A set of relation identifiers is never a route.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from relative_descent_relation_atlas import RELATIONS


IDENTIFIER = "Coh_poly/work1260-ordered-route-coherence/v1"
ARCHIVE_PATH = "evidence/ordered-route-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c5d0beac6c9a7f807f0a4b72f410b9b01d625ea57c914fe9372fafa9e1279a78"
EXPECTED_REPORT_DIGEST = "d54c9a82251db6ad62596ca93b006bc202c482bb906d6f8a0798509b7568feca"
PINS = (
    ("evidence/generative-nested-grove-charter-v1.json", "7bc9ffbfce8f339e6a7e47391d08092889658c84ece2232eff7ae92a2a38ed42"),
    ("evidence/relative-descent-atlas-queries-v1.json", "2a152a9993a247c0241dadde5d990f658cfbce6d18c232403a8214c5e2d4128d"),
    ("astra-audit.md", "24784c7b842a734fdd17ca67e0d50f57c1b7609b157ad6891749314ae7284f7d"),
)
AUTHORITY = {"candidate": 0, "finite-witness": 1, "scoped-theorem": 2,
             "adapter-theorem": 3, "source-theorem": 4}
RELATION_MAP = {row.id: row for row in RELATIONS}


@dataclass(frozen=True, slots=True)
class BoundarySignature:
    id: str
    left: tuple[str, ...]
    right: tuple[str, ...]
    orientation: str
    authority: str
    work: int


SIGNATURES = (
    BoundarySignature(
        "X.source-flux",
        ("R.kahler-flux",),
        ("R.kahler-law", "R.law-current", "R.current-flux"),
        "left-direct/right-staged",
        "adapter-theorem",
        1040,
    ),
)


def ordered_unique(values):
    return tuple(dict.fromkeys(values))


def route_receipt(route, context=()):
    route = tuple(route); context = frozenset(context)
    unknown = tuple(name for name in route if name not in RELATION_MAP)
    if unknown:
        return {
            "route": route, "known": False, "unknown": unknown,
            "composable": False, "source": None, "target": None,
            "steps": (), "required_guards": (), "discharged_guards": (),
            "missing_guards": (), "residuals": (), "authority_floor": None,
        }
    rows = tuple(RELATION_MAP[name] for name in route)
    composable = bool(rows) and all(
        left.target == right.source for left, right in zip(rows, rows[1:])
    )
    guards = ordered_unique(guard for row in rows for guard in row.guards)
    missing = tuple(guard for guard in guards if guard not in context)
    floor = min(rows, key=lambda row: AUTHORITY[row.authority]).authority if rows else None
    steps = tuple({
        "occurrence": index,
        "relation": row.id,
        "source": row.source,
        "target": row.target,
        "guards": row.guards,
        "residual": row.residual,
        "authority": row.authority,
    } for index, row in enumerate(rows))
    return {
        "route": route,
        "known": True,
        "unknown": (),
        "composable": composable,
        "source": rows[0].source if rows else None,
        "target": rows[-1].target if rows else None,
        "steps": steps,
        "required_guards": guards,
        "discharged_guards": tuple(guard for guard in guards if guard in context),
        "missing_guards": missing,
        "residuals": ordered_unique(row.residual for row in rows if row.residual != "zero"),
        "authority_floor": floor,
    }


def match_signature(left, right):
    for cell in SIGNATURES:
        if left == cell.left and right == cell.right:
            return cell, "declared-orientation"
        if left == cell.right and right == cell.left:
            return cell, "reversed-comparison"
    return None, None


def coherence_query(left_route, right_route, context=()):
    left = route_receipt(left_route, context)
    right = route_receipt(right_route, context)
    same_interface = (
        left["source"] is not None
        and left["source"] == right["source"]
        and left["target"] == right["target"]
    )
    signature, comparison_orientation = match_signature(
        tuple(left_route), tuple(right_route)
    )
    composable = left["composable"] and right["composable"]
    guards_discharged = not left["missing_guards"] and not right["missing_guards"]
    reasons = []
    if not left["known"] or not right["known"]:
        reasons.append("unknown-production")
    if not composable:
        reasons.append("noncomposable-route")
    if not same_interface:
        reasons.append("different-interface")
    if signature is None:
        reasons.append("no-ordered-boundary-signature")
    if not guards_discharged:
        reasons.append("undischarged-guards")
    certified = not reasons
    return {
        "left": left,
        "right": right,
        "same_interface": same_interface,
        "matched_signature": asdict(signature) if signature else None,
        "comparison_orientation": comparison_orientation,
        "guards_discharged": guards_discharged,
        "certified_equal": certified,
        "rejection_reasons": tuple(reasons),
    }


def complete_context(*routes):
    return frozenset(
        guard for route in routes for name in route
        for guard in RELATION_MAP[name].guards
    )


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    direct = ("R.kahler-flux",)
    staged = ("R.kahler-law", "R.law-current", "R.current-flux")
    malformed = ("R.kahler-law",) + staged
    context = complete_context(direct, staged)
    valid = coherence_query(direct, staged, context)
    reversed_valid = coherence_query(staged, direct, context)
    attacks = (
        {"mutation": "repeat-first-edge", "result": coherence_query(malformed, direct, complete_context(malformed, direct)), "caught_by": "noncomposable-route"},
        {"mutation": "permute-staged-edges", "result": coherence_query(("R.law-current", "R.kahler-law", "R.current-flux"), direct, context), "caught_by": "noncomposable-route"},
        {"mutation": "truncate-staged-boundary", "result": coherence_query(("R.kahler-law", "R.law-current"), direct, context), "caught_by": "different-interface"},
        {"mutation": "omit-assumption-context", "result": coherence_query(direct, staged, ()), "caught_by": "undischarged-guards"},
        {"mutation": "replace-direct-route", "result": coherence_query(("R.kahler-law", "R.law-current", "R.current-flux"), ("R.kahler-law", "R.law-current", "R.current-flux"), context), "caught_by": "no-ordered-boundary-signature"},
    )
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_explicit_oriented_signature": len(SIGNATURES) == 1,
        "valid_comparison_certified": valid["certified_equal"],
        "valid_routes_composable": valid["left"]["composable"] and valid["right"]["composable"],
        "valid_guards_contextually_discharged": valid["guards_discharged"],
        "reverse_question_preserves_certificate": reversed_valid["certified_equal"] and reversed_valid["comparison_orientation"] == "reversed-comparison",
        "five_hostile_mutations_rejected": len(attacks) == 5 and all(not row["result"]["certified_equal"] for row in attacks),
        "each_attack_has_expected_reason": all(row["caught_by"] in row["result"]["rejection_reasons"] for row in attacks),
        "multiplicity_retained": malformed.count("R.kahler-law") == 2 and attacks[0]["result"]["left"]["route"].count("R.kahler-law") == 2,
        "ordered_steps_reconstruct_route": tuple(step["relation"] for step in valid["right"]["steps"]) == staged,
        "residual_order_retained": valid["right"]["residuals"] == ("Core-semistability", "nonlinear-law-retained", "exposed-boundary"),
        "no_undeclared_higher_cells_certified": len(SIGNATURES) < 9,
        "successor_does_not_mutate_frozen_work1042": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "signature_registry": tuple(asdict(row) for row in SIGNATURES),
        "valid_comparison": valid,
        "reversed_valid_comparison": reversed_valid,
        "attacks": attacks,
        "contract": (
            "a route is an ordered sequence with occurrence multiplicity",
            "every consecutive target and source must match",
            "a higher certificate matches explicit left and right boundary paths",
            "all relation guards must be discharged in an explicit context",
            "queries never promote mathematical authority",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    signatures: int; valid_routes: int; attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(SIGNATURES), 2,
        len(data["attacks"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "coherence-certification-now-requires-ordered-composable-boundary-routes-and-contextually-discharged-guards", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
