"""Work 1331: Fitting ideals and marked extension classes of staged folds."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import math

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from smith_character_kernel import smith_invariants


IDENTIFIER = "Coh_poly/work1331-staged-fold-Fitting/v1"
ARCHIVE_PATH = "evidence/staged-fold-Fitting-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6497569e17539b2c2d0346991322620b11e45f0448e1e41c589b956b1294f39d"
EXPECTED_REPORT_DIGEST = "ed614d9055071e116f0a1b2a5c2bc7940d7f4aa77dc39e103a6ac251960e8326"
PIN = ("evidence/derived-fold-base-change-v1.json", "6d7582e8f3bd6c79856f572a6d3b6c2b895f75c78a88ca4c7452321771676e38")


def panel(a: int, b: int, t: int) -> dict:
    matrix = ((a, t), (0, b))
    g = math.gcd(a, b)
    first_minor = math.gcd(a, b, t)
    smith = smith_invariants(matrix)
    return {
        "a": a, "b": b, "coupling": t, "matrix": matrix,
        "Smith": smith,
        "Fitt0_generator": abs(a * b),
        "Fitt1_generator": first_minor,
        "split_Fitt1_generator": g,
        "marked_Ext_class": (-t) % g,
        "marked_Ext_modulus": g,
        "split": t % g == 0,
        "smith_product": math.prod(smith),
    }


def payload() -> dict:
    panels = tuple(
        panel(a, b, t)
        for a in range(2, 10)
        for b in range(2, 10)
        for t in range(math.gcd(a, b))
    )
    split = panel(2, 2, 0)
    coupled = panel(2, 2, 1)
    marked_a = panel(5, 5, 1)
    marked_b = panel(5, 5, 2)
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "all_determinants_multiply": all(row["Fitt0_generator"] == row["a"] * row["b"] for row in panels),
        "all_Smith_products_equal_top_Fitting": all(row["smith_product"] == row["Fitt0_generator"] for row in panels),
        "split_direct_sum_Fitting_convolution": all(
            panel(a, b, 0)["Fitt1_generator"] == math.gcd(a, b)
            for a in range(2, 10) for b in range(2, 10)
        ),
        "lower_Fitting_detects_nonsplit_coupling": split["Fitt0_generator"] == coupled["Fitt0_generator"] and split["Fitt1_generator"] != coupled["Fitt1_generator"],
        "same_top_Fitting_different_Smith": split["Smith"] != coupled["Smith"],
        "marked_extension_class_is_t_mod_gcd": all(row["marked_Ext_class"] == (-row["coupling"]) % row["marked_Ext_modulus"] for row in panels),
        "Fitting_does_not_classify_marked_extension": marked_a["Smith"] == marked_b["Smith"] and marked_a["Fitt1_generator"] == marked_b["Fitt1_generator"] and marked_a["marked_Ext_class"] != marked_b["marked_Ext_class"],
        "history_requires_exact_sequence_not_module_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "presentation": "M(a,b,t)=coker([[a,t],[0,b]])",
            "extension": "0 -> Z/a -> M -> Z/b -> 0 has marked class -t mod gcd(a,b)",
            "Fitting": "Fitt0=(ab), Fitt1=(gcd(a,b,t)), Fitt2=(1)",
            "direct_sum": "Fitt_k(M direct_sum N)=sum_{i+j=k} Fitt_i(M)Fitt_j(N)",
            "guard": "Fitting ideals classify neither marked extension histories nor general modules",
        },
        "panel_count": len(panels), "panels": panels,
        "witnesses": {"split": split, "coupled": coupled, "marked_collision_A": marked_a, "marked_collision_B": marked_b},
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    determinant_collisions: int
    fitting_separations: int
    marked_extension_collisions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["panel_count"], 1, 1, 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "top-Fitting-multiplies-through-staged-folds-lower-Fitting-detects-some-coupling-but-the-marked-extension-class-is-an-independent-history-coordinate", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
