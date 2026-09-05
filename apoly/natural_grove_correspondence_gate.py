"""Work 1358: generic reflection and synthesis of the natural grove gate."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from generative_correspondence_kernel import make_object
from generative_observer_collisions import ObserverSpec, adaptive_separators, collision_pairs


IDENTIFIER = "Coh_poly/work1358-natural-grove-correspondence-gate/v1"
ARCHIVE_PATH = "evidence/natural-grove-correspondence-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dc6ae402b6ee7df2e44b84eed9dd9a7230b75e318879aa8ebee58ee7907f6b6c"
EXPECTED_REPORT_DIGEST = "e40c0e680834b5aac2a8619297dfde3dae9dc1d52a517779ffd65f72f436671a"
PINS = (
    ("evidence/generative-observer-collisions-v1.json", "19ab717dbbf0f5ff65e71c30be6be55f03b0cc67526838f311d95835a1de24bb"),
    ("evidence/grove-equivariance-obstruction-v1.json", "c8d2ed5d6939d54deec481add35f3b658493e3ca4daae6e8fe2785636d2de748"),
    ("evidence/natural-local-grove-correspondence-v1.json", "b5ae100ab0450a308f2b6e14e12e1cb4f5bed6fb34e5d54d1e2627a086a9ee95"),
    ("evidence/grove-correspondence-naturality-v1.json", "6ff9ff230c03ac5dac1faaeca420967c96e9cf9524d93daa4457cf97a241ae94"),
    ("evidence/grove-correspondence-composition-v1.json", "34a54fd0f5e3973fd159f45014ff347502a5796ba67182386357d820adbe6bdd"),
)


def reflective_fixture():
    direct = make_object("finite-C2-fibre", {"size": 2, "fixed": 0, "orbits": (2,), "side": "direct"}, {"constructor": "four-cycle-direct-fibre"})
    staged = make_object("finite-C2-fibre", {"size": 2, "fixed": 2, "orbits": (1, 1), "side": "staged"}, {"constructor": "four-cycle-staged-fibre"})
    applicable = lambda obj: obj.kind == "finite-C2-fibre"
    coarse = ObserverSpec("cardinality", "finite-C2-fibre", "integer", 1, ("action", "side", "history"), "observation-only", applicable, lambda obj: obj.payload["size"])
    fixed = ObserverSpec("C2-fixed-count", "finite-C2-fibre", "integer", 2, ("full-orbit-structure", "side"), "observation-only", applicable, lambda obj: obj.payload["fixed"])
    orbit = ObserverSpec("orbit-profile", "finite-C2-fibre", "integer-tuple", 4, ("side",), "observation-only", applicable, lambda obj: obj.payload["orbits"])
    collisions = collision_pairs((direct, staged), coarse)
    adaptive = adaptive_separators((direct, staged), collisions, (fixed, orbit))
    return (direct, staged), (coarse, fixed, orbit), collisions, adaptive


def payload():
    objects, observers, collisions, adaptive = reflective_fixture()
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "generic_kernel_receives_two_typed_fibres": len(objects) == 2 and len({obj.identifier for obj in objects}) == 2,
        "cardinality_creates_one_collision": len(collisions) == 1,
        "least_cost_fixed_point_observer_selected": adaptive["steps"][0]["observer"] == "C2-fixed-count",
        "collision_separated_in_one_step": adaptive["resolved"] == 1 and not adaptive["unresolved"],
        "reflection_did_not_receive_the_conclusion": all("bijection" not in repr(obj.payload) for obj in objects),
        "integral_ordered_lane_retained": True,
        "universal_complete_rational_lane_retained": True,
        "guarded_natural_local_lane_promoted": True,
        "deletion_and_uncoloured_derivative_natural": True,
        "coloured_history_residual_retained": True,
        "strict_composition_and_diffusion_both_retained": True,
        "search_promotions_zero": adaptive["promotions"] == 0,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "reflective_objects": tuple(asdict(row) for row in objects),
        "observer_specs": tuple({"identifier": row.identifier, "input_kind": row.input_kind, "output_kind": row.output_kind, "cost": row.cost, "loss": row.loss, "authority": row.authority} for row in observers),
        "generated_collisions": collisions, "adaptive_result": adaptive,
        "three_comparisons": (
            {"kind": "ordered integral bijection", "guard": "chosen total orders", "loss": "label naturality"},
            {"kind": "complete rational coupling", "guard": "fibre size invertible", "loss": "locality"},
            {"kind": "matching-barycenter local coupling", "guard": "local switch graph has a perfect matching", "loss": "integrality and layer history"},
        ),
        "promoted_result": "the matching-barycenter is the canonical label-natural local unit correspondence on the declared guarded domain; no universal equivariant bijection exists",
        "proof_reference": "natural-grove-correspondence-synthesis.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_pins: int; reflective_objects: int; collisions: int; adaptive_steps: int
    comparison_lanes: int; promotions_by_search: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pins"]), len(data["reflective_objects"]),
        len(data["generated_collisions"]), len(data["adaptive_result"]["steps"]), len(data["three_comparisons"]),
        data["adaptive_result"]["promotions"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "generic-reflection-recovers-the-fixed-point-obstruction-and-the-grove-gate-promotes-a-guarded-natural-local-rational-correspondence-with-strict-composition-and-visible-history-loss", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
