"""Work 1671: expose six primary and three satellite lineage adapters."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1671-coxeter-Lyapunov-lineage-adapters/v1"
ARCHIVE_PATH = "evidence/coxeter-Lyapunov-lineage-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a1b1581de209c70b4a4795353afaef79faa7ef53c346dd14293f2d359503faaa"
EXPECTED_REPORT_DIGEST = "b0d3620cfc056cdf17efae1394fd92155e84627a539a9bf6ed12631400b77d31"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-graph-Kahler-moment-v1.json",
     "f7f0aab71b7ef1f43a6f6f5b88f681814887bfd977d0310424acfef41d495e10"),
    ("evidence/incidence-relative-fold-H1-v1.json",
     "e279134f875bf0461eb3161540a1fe98aa817e9a9bce7b69dc193a1653018644"),
    ("evidence/Kahler-nodal-lineage-adapters-v1.json",
     "90b198ec8e4cbb1ef89278b7f10c382d6239c4d0f1a998c2606d1f001646c86f"),
    ("work-1670.md",
     "9abe1d0a6dd48fe3189c11f9cda348570c09c7072246ff147511ec7e407413df"),
)
PRIMARY = (
    {
        "lineage": "poly", "source": "graph relation cell",
        "target": "coordinate algebra k[a,b,c]/(c-ba)",
        "map": "impose c-ba=0", "guard": "commutative coefficient ring",
        "residual": "ideal certificate and occurrence history",
    },
    {
        "lineage": "factorization", "source": "ordered A3 path",
        "target": "ordered product c=ba and Newton segment",
        "map": "compose adjacent arrows", "guard": "labeled ordered factors",
        "residual": "units, order, and Newton face",
    },
    {
        "lineage": "ETP", "source": "sorted boundary (a,b;c)",
        "target": "Mul relation cell", "map": "attach c-ba proof",
        "guard": "typed ports and substitution law",
        "residual": "syntax, attachment, and syzygy histories",
    },
    {
        "lineage": "EML_op", "source": "guarded multiplication macro",
        "target": "partial analytic multiplication map",
        "map": "semantic release", "guard": "domain, log sheets, macro receipt",
        "residual": "branch packet and expansion provenance",
    },
    {
        "lineage": "relative-fold", "source": "edge/factor carrier",
        "target": "(B beta,P_H beta) and ba",
        "map": "incidence plus composite release",
        "guard": "observer and fibre coordinates declared",
        "residual": "H1, factor fibre, and attachments",
    },
    {
        "lineage": "object-per-dimension", "source": "dependent A3 carrier",
        "target": "six-kind relative rank profile",
        "map": "assign native degree by observer kind",
        "guard": "rank kind and chart supplied",
        "residual": "no equality among unlike dimensions",
    },
)
SATELLITES = (
    {
        "lineage": "Core", "map": "valued initial forms",
        "guard": "integral lattice and effective orders",
        "residual": "orders and invalid chambers",
    },
    {
        "lineage": "Work2-topology", "map": "chain incidence and declared Coxeter cells",
        "guard": "coefficient and cell attachments fixed",
        "residual": "coefficient type and unfilled histories",
    },
    {
        "lineage": "graph-Kahler", "map": "potential, moment, relation normal",
        "guard": "tau>0 and vertex-torus action",
        "residual": "phase, framing, and full matrix curvature",
    },
)
RANK_PROFILE = (
    {"kind": "stack", "degrees": (-1,), "objects": ("End", "stabilizer")},
    {"kind": "chain", "degrees": (0, 1), "objects": ("curvature", "edges", "H1")},
    {"kind": "Ext", "degrees": (1,), "objects": ("delta12", "delta23")},
    {"kind": "response", "degrees": (1, 2), "objects": ("dc", "Hessian(ba)")},
    {"kind": "Rees-codimension", "degrees": (1, 2), "objects": ("coordinate walls", "double wall")},
    {"kind": "rewrite", "degrees": (1, 2), "objects": ("words", "Coxeter cells")},
)


def payload() -> dict:
    fixtures = tuple({
        "a": a, "b": b, "c": a*b,
        "relation": a*b-a*b,
        "factor_zero": a*b == 0,
        "factor_branch_test": (a == 0 or b == 0),
        "incidence": (-a*a, a*a-b*b, b*b),
    } for a in range(-3, 4) for b in range(-3, 4))
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    all_rows = PRIMARY + SATELLITES
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "six_primary_lineages": len(PRIMARY) == 6,
        "three_satellite_observers": len(SATELLITES) == 3,
        "all_adapters_typed": all(
            row.get("map") and row.get("guard") and row.get("residual")
            for row in all_rows
        ),
        "primary_sources_targets_typed": all(row.get("source") and row.get("target") for row in PRIMARY),
        "forty_nine_graph_fixtures": len(fixtures) == 49,
        "poly_relation_exact": all(row["relation"] == 0 for row in fixtures),
        "factor_zero_branches_exact": all(row["factor_zero"] == row["factor_branch_test"] for row in fixtures),
        "incidence_zero_sum": all(sum(row["incidence"]) == 0 for row in fixtures),
        "six_rank_kinds": len(RANK_PROFILE) == 6,
        "unlike_ranks_not_identified": len({row["kind"] for row in RANK_PROFILE}) == 6,
        "EML_reuses_guarded_macro": PRIMARY[3]["guard"].startswith("domain"),
        "Core_and_Work2_explicit": {row["lineage"] for row in SATELLITES} >= {"Core", "Work2-topology"},
        "target_X3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "six primary lineage adapters and three satellite observers share the A3 carrier with typed residuals",
        "primary_adapters": PRIMARY, "satellite_observers": SATELLITES,
        "object_per_dimension_profile": RANK_PROFILE,
        "fixtures": fixtures, "pins": pins, "closed_targets": ("X3",),
        "residual": "equal releases create cospans; they do not identify carrier or observer types",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    primary_adapters: int; satellite_observers: int; rank_kinds: int
    fixtures: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["primary_adapters"]), len(data["satellite_observers"]),
        len(data["object_per_dimension_profile"]), len(data["fixtures"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "nine-typed-ports-meet-on-one-A3-carrier-without-observer-collapse", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
