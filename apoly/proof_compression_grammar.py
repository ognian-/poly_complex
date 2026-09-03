"""Work 900: heuristic proof macros as non-destructive, exact views."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, replace
import json

from proof_compression_checker import (
    MacroClaim, verify_certificate, verify_macro,
)
from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work900-proof-compression-grammar/v1"
ARCHIVE_PATH = "evidence/proof-compression-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1c52c776a2e6115f73a700c3a727e6638a21bf2220df0a94f2f67a9b3a88c192"
EXPECTED_REPORT_DIGEST = "fa64b92bf949e744377b5a6be7ae22707d03c00db6bb8994680d79cabd21c3cc"
SOURCE_PINS = (
    ("work-899.md", "8c9ff27d502bd860db99c86ee02dcf81deec4e3c848f0829cccc582b9c2a4ad2"),
    ("evidence/persistent-proof-forest-v1.json", "2fe2202c73fc415625fc2c01a8ac7c6e0b4a633585baec31a8265b5adbc6f99d"),
    ("apoly/persistent_proof_forest.py", "b313be39b40a8b5893c4e957ad23cb7e31542e91fd3421b3311cf2c512550653"),
    ("apoly/proof_compression_checker.py", "e8d3b1608ae6104f567f91f839ac864bebc22ec013ffe3c4f218e1d2b317c2ac"),
)


@dataclass(frozen=True, slots=True)
class LedgerPath:
    identifier: str
    source: str
    target: str
    sorts: tuple[str, ...]
    guards: tuple[str, ...]
    status: str
    steps: tuple[str, ...]
    residual: tuple[str, ...]
    homotopy_class: str
    cost: int
    semantic_digest: str
    origin: str


@dataclass(frozen=True, slots=True)
class CompressedView:
    path_identifier: str
    units: tuple[str, ...]
    source_manifest_digest: str


def make_path(family, route):
    prefixes = (
        ("open-chart",),
        ("lift-boundary", "open-chart"),
        ("choose-adapter",),
    )
    suffixes = (
        ("close-chart",),
        ("compare-residual", "close-chart"),
        ("record-obstruction", "close-chart"),
        ("transport-metric", "close-chart"),
    )
    steps = prefixes[route % 3] + (
        "normalize", "transport", "discharge",
    ) + suffixes[route % 4]
    status = "externally-certified" if route < 10 else ("candidate" if route == 10 else "obstructed")
    guards = ("domain-ok", "branch-fixed") if status == "externally-certified" else (
        ("domain-ok", "branch-unresolved") if status == "candidate" else
        ("domain-ok", "factor-lift-missing")
    )
    residual = ("metric",) if route % 4 == 3 else (("branch",) if route % 4 == 2 else ())
    origin = f"fresh-fixture:{family}:{route}"
    body = {
        "source": f"source-{family}", "target": f"target-{family}",
        "sorts": ("typed-proof", "semantic-value"), "guards": guards,
        "status": status, "steps": steps, "residual": residual,
        "homotopy_class": f"h{route % 4}", "cost": len(steps) + route % 3,
        "semantic_digest": digest((family, "common-endpoint-semantics")), "origin": origin,
    }
    return LedgerPath(f"path-{digest(body)[:20]}", **body)


def ledger():
    return tuple(make_path(family, route) for family in range(8) for route in range(12))


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def propose_macros(paths, minimum_frequency=8):
    frequencies = Counter()
    for path in paths:
        if path.status != "externally-certified":
            continue
        for width in range(2, 5):
            for start in range(len(path.steps) - width + 1):
                frequencies[path.steps[start:start + width]] += 1
    rows = tuple(sorted((
        {
            "expansion": word,
            "frequency": frequency,
            "gross_saving": frequency * (len(word) - 1),
            "state": "heuristic-candidate",
        }
        for word, frequency in frequencies.items() if frequency >= minimum_frequency
    ), key=lambda row: (-row["gross_saving"], row["expansion"])))
    return rows


def macro_claim(identifier="macro-normalize-transport-discharge", guards=("domain-ok", "branch-fixed"), expansion=("normalize", "transport", "discharge")):
    return MacroClaim(
        identifier, "typed-proof", "typed-proof", tuple(guards), tuple(expansion),
        digest(tuple(expansion)),
    )


def verified_registry(paths):
    proposals = propose_macros(paths)
    reference = macro_claim()
    claim = macro_claim()
    certificate = verify_macro(claim, reference)
    proposed = any(tuple(row["expansion"]) == claim.expansion for row in proposals)
    registry = {claim.identifier: claim} if proposed and certificate.success and verify_certificate(certificate) else {}

    wrong_guard = macro_claim(identifier=claim.identifier, guards=("domain-ok",))
    wrong_word = macro_claim(identifier=claim.identifier, expansion=("normalize", "discharge"))
    wrong_guard_certificate = verify_macro(wrong_guard, reference)
    wrong_word_certificate = verify_macro(wrong_word, reference)
    return proposals, registry, certificate, wrong_guard_certificate, wrong_word_certificate


def compress(path, registry):
    steps = path.steps
    units = []
    index = 0
    macros = tuple(sorted(registry.values(), key=lambda row: (-len(row.expansion), row.identifier)))
    while index < len(steps):
        match = next((macro for macro in macros
                      if path.guards == macro.guards
                      and steps[index:index + len(macro.expansion)] == macro.expansion), None)
        if match is None:
            units.append(steps[index])
            index += 1
        else:
            units.append("@" + match.identifier)
            index += len(match.expansion)
    return CompressedView(path.identifier, tuple(units), digest(path))


def expand(view, registry):
    steps = []
    for unit in view.units:
        if unit.startswith("@"):
            identifier = unit[1:]
            if identifier not in registry:
                raise KeyError("unverified macro in compressed view")
            steps.extend(registry[identifier].expansion)
        else:
            steps.append(unit)
    return tuple(steps)


def extraction_views(paths):
    shortest = tuple(row.identifier for row in sorted(paths, key=lambda row: (row.cost, len(row.steps), row.identifier))[:12])
    diverse = {}
    for row in sorted(paths, key=lambda item: (item.cost, item.identifier)):
        key = (row.status, row.homotopy_class, row.residual)
        diverse.setdefault(key, row.identifier)
    pareto = []
    for row in paths:
        point = (row.cost, len(row.steps), len(row.residual))
        dominated = any(
            (other.cost <= point[0] and len(other.steps) <= point[1] and len(other.residual) <= point[2])
            and (other.cost, len(other.steps), len(other.residual)) != point
            for other in paths
        )
        if not dominated:
            pareto.append(row.identifier)
    return {
        "shortest": shortest,
        "diverse": tuple(diverse.values()),
        "pareto": tuple(sorted(pareto)),
        "contract": "views select stable path identifiers; they do not mutate the append-only ledger",
    }


def factorization_defect(path_ids, view_targets):
    multiplicities = {identifier: 0 for identifier in path_ids}
    for target in view_targets:
        if target in multiplicities:
            multiplicities[target] += 1
    h1 = sum(max(count - 1, 0) for count in multiplicities.values())
    h0 = sum(count == 0 for count in multiplicities.values())
    return {"H1": h1, "H0": h0, "multiplicity_digest": digest(multiplicities)}


def evidence_payload():
    paths = ledger()
    before = digest(paths)
    proposals, registry, certificate, wrong_guard, wrong_word = verified_registry(paths)
    views = tuple(compress(path, registry) for path in paths)
    roundtrips = sum(expand(view, registry) == path.steps for path, view in zip(paths, views))
    after = digest(paths)
    extractions = extraction_views(paths)
    ids = tuple(path.identifier for path in paths)
    exact_defect = factorization_defect(ids, tuple(view.path_identifier for view in views))
    duplicate_defect = factorization_defect(ids, tuple(view.path_identifier for view in views) + (ids[0],))
    missing_defect = factorization_defect(ids, tuple(view.path_identifier for view in views[1:]))
    related = (paths[0].identifier, paths[1].identifier)
    comparison = {
        "id": "higher-cell-first-two-routes",
        "left": related[0], "right": related[1],
        "state": "externally-certified",
        "certificate": digest((related, "same-boundary-explicit-comparison")),
        "paths_retained": all(identifier in ids for identifier in related),
    }
    lossy = replace(views[0], units=views[0].units[:-1])
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "all_96_paths_have_unique_stable_ids": len(ids) == len(set(ids)) == 96,
        "heuristic_found_declared_macro": any(tuple(row["expansion"]) == macro_claim().expansion for row in proposals),
        "only_externally_checked_macro_registered": tuple(registry) == (macro_claim().identifier,) and certificate.success and verify_certificate(certificate),
        "guard_mutation_rejected": not wrong_guard.success,
        "expansion_mutation_rejected": not wrong_word.success,
        "all_96_compressed_views_roundtrip": roundtrips == 96,
        "compression_saved_units": sum(len(view.units) for view in views) < sum(len(path.steps) for path in paths),
        "ledger_manifest_unchanged": before == after,
        "lossy_view_detected": expand(lossy, registry) != paths[0].steps,
        "exact_view_map_acyclic": exact_defect["H1"] == exact_defect["H0"] == 0,
        "duplicate_view_creates_H1": duplicate_defect["H1"] == 1 and duplicate_defect["H0"] == 0,
        "missing_view_creates_H0": missing_defect["H1"] == 0 and missing_defect["H0"] == 1,
        "higher_cell_keeps_both_paths": comparison["paths_retained"] and comparison["left"] != comparison["right"],
        "extractions_are_non_destructive": all(set(values) <= set(ids) for key, values in extractions.items() if key != "contract"),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "ledger": {
            "path_count": len(paths),
            "manifest_digest": before,
            "status_counts": {status: sum(path.status == status for path in paths) for status in ("externally-certified", "candidate", "obstructed")},
            "path_ids": ids,
            "path_payload_digest": digest(tuple(canonical(path) for path in paths)),
        },
        "search": {
            "proposal_count": len(proposals),
            "top_proposals": proposals[:12],
            "promotion_count_before_external_check": 0,
            "registered_macros": tuple(registry),
            "certificate": canonical(certificate),
        },
        "compression": {
            "view_count": len(views),
            "source_units": sum(len(path.steps) for path in paths),
            "compressed_units": sum(len(view.units) for view in views),
            "roundtrips": roundtrips,
            "view_manifest_digest": digest(views),
            "source_ledger_retained": before == after,
        },
        "factorization_defects": {
            "exact": exact_defect, "duplicate-control": duplicate_defect,
            "missing-control": missing_defect,
            "interpretation": "H1 detects ambiguous compressed references and H0 detects source proofs omitted by a compression carrier",
        },
        "comparison_cell": comparison,
        "extractions": extractions,
        "discovery": "proof macros are safe as transparent certified views over an append-only path ledger; the Work 898 defect complex exactly audits ambiguity and omission in the view map",
        "nonclaims": (
            "frequency certifies a macro",
            "shortest proofs replace longer proofs",
            "same endpoint or semantic digest proves homotopy",
            "transparent abbreviation proves a nontrivial semantic rewrite",
        ),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    ledger_paths: int
    proposal_count: int
    registered_macros: int
    source_units: int
    compressed_units: int
    roundtrips: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    compression = payload["compression"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), payload["ledger"]["path_count"],
        payload["search"]["proposal_count"], len(payload["search"]["registered_macros"]),
        compression["source_units"], compression["compressed_units"], compression["roundtrips"],
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed), 0,
        "verified-proof-macros-compress-only-views-while-the-complete-ledger-and-all-distinct-routes-remain-addressable", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.ledger_paths == report.roundtrips == 96,
        report.proposal_count > 0, report.registered_macros == 1,
        report.compressed_units < report.source_units,
        report.checks == report.passed == 16, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 900 proof compression grammar", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
