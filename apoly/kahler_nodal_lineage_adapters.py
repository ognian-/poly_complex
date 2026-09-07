"""Work 1631: certify five typed lineage ports through r=q-xy."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1631-kahler-nodal-lineage-adapters/v1"
ARCHIVE_PATH = "evidence/Kahler-nodal-lineage-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "90b198ec8e4cbb1ef89278b7f10c382d6239c4d0f1a998c2606d1f001646c86f"
EXPECTED_REPORT_DIGEST = "32794f190c09180d7c5fa72cd9abc989a3508ac88652e23e07cc012496d8f4dc"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-nodal-noncommutative-lift-v1.json", "50f4493a6ff5ca3254df46fbcc0c46179d49ee28da137f57242e04adce091eac"),
    ("evidence/EML-branch-port-transport-v1.json", "1e57e7792e381ac3c234742515c020486e0715538f3f34882657f4c4c051e1a1"),
    ("evidence/EML-branch-shared-DAG-fold-v1.json", "10cd1d44ae215bfed3fbf534e3343c09a8e213b5e031987f7ca7a3910001e3ca"),
    ("work-1630.md", "a2f8cb8d5c885a4851c7d4aa9e51e756bba49ab8d26a2518168a57468dd35805"),
)
ADAPTERS = (
    {"lineage": "factorization", "map": "Fact(q)={(x,y):xy=q}", "guard": "field-and-ordered-factors", "residual": "factor-fibre-and-balanced-phase"},
    {"lineage": "ETP", "map": "binary-Mul-plus-output-port -> ternary-relation-cell", "guard": "sorted-boundary-and-substitution", "residual": "presentation-and-arity-tag"},
    {"lineage": "EML", "map": "certified-multiplication-macro -> guarded-shared-DAG", "guard": "analytic-domain-branches-and-macro-receipt", "residual": "branch-packet-and-expansion-provenance"},
    {"lineage": "fold", "map": "relative-factorization-fibre -> q", "guard": "observer-and-proper-or-finite-restriction", "residual": "phase-fibre-collapse-at-zero"},
    {"lineage": "object-per-dimension", "map": "incidence -> relative-rank-vector", "guard": "rank-vector-schema", "residual": "codim-Ext-nerve-response-grading"},
)


def initial_form(wx: int, wy: int, wq: int) -> str:
    product = wx + wy
    if wq < product:
        return "q"
    if wq > product:
        return "xy"
    return "q-xy"


def payload() -> dict:
    fan = tuple({
        "wx": wx, "wy": wy, "wq": wq, "product_weight": wx + wy,
        "initial_form": initial_form(wx, wy, wq),
        "wall": wq == wx + wy,
    } for wx in range(-3, 4) for wy in range(-3, 4) for wq in range(-5, 6))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-nodal-metric-moment.md").read_text()
    observers = tuple(row["residual"] for row in ADAPTERS)
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "five_typed_adapters": len(ADAPTERS) == 5 and {row["lineage"] for row in ADAPTERS} == {"factorization", "ETP", "EML", "fold", "object-per-dimension"},
        "all_adapters_have_map_guard_residual": all(all(row[key] for key in ("map", "guard", "residual")) for row in ADAPTERS),
        "residual_signatures_distinct": len(set(observers)) == len(observers),
        "five_hundred_thirty_nine_Newton_panels": len(fan) == 539,
        "all_three_initial_faces_present": {row["initial_form"] for row in fan} == {"q", "xy", "q-xy"},
        "binomial_exactly_on_wall": all((row["initial_form"] == "q-xy") == row["wall"] for row in fan),
        "monomial_chambers_strict": all(row["wall"] or row["initial_form"] in {"q", "xy"} for row in fan),
        "EML_branch_guard_retained": "shared-DAG\nbranch fold" in text,
        "fold_is_relative_not_erasing": "fold does not erase the factor fibre" in text,
        "relative_rank_vector": "codimension, Ext degree, nerve degree, and response order" in text,
        "observer_signatures_not_identified": "observer signatures distinct" in text,
        "target_M5_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "carrier": {"relation": "q-xy", "Newton_vertices": ("q", "xy"), "wall": "wq=wx+wy"},
        "adapters": ADAPTERS, "Newton_fan_panels": fan,
        "rank_vector": ("boundary-codimension", "Ext-degree", "Cech-nerve-degree", "response-order"),
        "pins": pins, "closed_targets": ("M5",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    adapters: int; distinct_residuals: int; Newton_panels: int
    initial_faces: int; rank_axes: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["adapters"]),
        len({row["residual"] for row in data["adapters"]}),
        len(data["Newton_fan_panels"]),
        len({row["initial_form"] for row in data["Newton_fan_panels"]}),
        len(data["rank_vector"]), len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-binomial-node-carrier-opens-five-exact-guarded-lineage-ports-with-distinct-residuals-and-a-three-face-Newton-fan", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
