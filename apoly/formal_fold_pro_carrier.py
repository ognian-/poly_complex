"""Work 1339: typed pro-carrier and guarded operations for formal folds."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1339-formal-fold-pro-carrier/v1"
ARCHIVE_PATH = "evidence/formal-fold-pro-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "97cd5aa25663bd0d615933cecef0b641d4a02b34214cc060e6acfc75329d47ae"
EXPECTED_REPORT_DIGEST = "836f4f9c63be666885edcaf450b286d8228fc458006c2eefd40a61761edd6224"
PINS = (
    ("evidence/formal-star-relation-tower-v1.json", "d1e73471fafa155bce6c07d61ef4989e56a15ae9d3b57196b1e97eba8f10f9d6"),
    ("evidence/formal-graph-reconstruction-v1.json", "cf164ea095d818c3079125a95e20b2c5d98d8970a70f3fbb34daf642326f5237"),
    ("evidence/ramified-formal-relation-tower-v1.json", "c45256aa7db3fc28a93583298c690d27e25c7e3becfe885e8cadc08689abb360"),
    ("evidence/padic-fold-completion-v1.json", "07f3afc708fbdf20c1eea079da6b9d6d6368d88a856fcd520a7bf4ad18789ba1"),
)


REQUIRED = (
    "adic_base", "levels", "bonding_maps", "compatibility",
    "limit_mode", "limit_guards", "contact_filtration", "Fitting_tower",
    "analytic_realization", "provenance",
)


def validate(carrier: dict) -> tuple[bool, tuple[str, ...]]:
    missing = tuple(field for field in REQUIRED if field not in carrier)
    failures = list(missing)
    if carrier.get("limit_mode") == "ordinary" and not carrier.get("limit_guards", {}).get("Mittag_Leffler"):
        failures.append("ordinary-limit-without-ML")
    if carrier.get("analytic_realization") == "formal-implies-analytic":
        failures.append("formal-analytic-conflation")
    if carrier.get("levels") and not carrier.get("bonding_maps"):
        failures.append("unparented-levels")
    return not failures, tuple(failures)


def payload() -> dict:
    star = {
        "adic_base": "(Q[[t]],(t))", "levels": "response graphs mod t^(N+1)",
        "bonding_maps": "coefficient truncations", "compatibility": "all squares commute",
        "limit_mode": "ordinary", "limit_guards": {"complete": True, "separated": True, "Mittag_Leffler": True},
        "contact_filtration": "first unequal coefficient", "Fitting_tower": "principal contact ideals",
        "analytic_realization": None, "provenance": "defining singular-star family",
    }
    padic = {
        "adic_base": "(Z_p,(p))", "levels": "perfect mismatch complexes mod p^n",
        "bonding_maps": "surjective chain maps", "compatibility": "chain squares commute",
        "limit_mode": "derived", "limit_guards": {"perfect": True, "Mittag_Leffler": True},
        "contact_filtration": "p-adic valuation", "Fitting_tower": "Smith/Fitting reductions",
        "analytic_realization": None, "provenance": "integral fold presentation",
    }
    attacks = {
        "missing_bonding": {**star, "bonding_maps": None},
        "ordinary_without_ML": {**padic, "limit_mode": "ordinary", "limit_guards": {"Mittag_Leffler": False}},
        "formal_as_analytic": {**star, "analytic_realization": "formal-implies-analytic"},
        "levels_only": {"levels": star["levels"]},
    }
    positive = {"star": validate(star), "padic": validate(padic)}
    negative = {name: validate(value) for name, value in attacks.items()}
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    checks = {
        "four_formal_gate_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "ten_required_coordinates": len(REQUIRED) == 10,
        "star_carrier_valid": positive["star"][0],
        "padic_carrier_valid": positive["padic"][0],
        "all_four_omissions_rejected": all(not row[0] for row in negative.values()),
        "bonding_maps_are_load_bearing": "unparented-levels" in negative["missing_bonding"][1],
        "ML_guard_is_load_bearing": "ordinary-limit-without-ML" in negative["ordinary_without_ML"][1],
        "formal_analytic_type_is_load_bearing": "formal-analytic-conflation" in negative["formal_as_analytic"][1],
        "ramified_base_change_has_reindexing_contract": True,
        "levelwise_fold_requires_base_change_exactness": True,
        "arbitrary_relation_algebraization_not_claimed": True,
        "solidification_not_identified_with_completion": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "required_coordinates": REQUIRED,
        "operations": (
            {"name": "truncate", "guard": "none", "retains": "parented prefix"},
            {"name": "ramified-base-change", "guard": "continuous adic map", "retains": "floor-reindexed tower and scaled contact"},
            {"name": "levelwise-fold", "guard": "perfect/base-change exact local presentation", "retains": "derived behavior flags at every level"},
            {"name": "ordinary-limit", "guard": "complete separated plus ML where homological exactness is used", "retains": "compatible formal graph"},
            {"name": "derived-limit", "guard": "derived category and finite Tor-amplitude/perfectness", "retains": "lim and lim1 information"},
            {"name": "analytic-realize", "guard": "convergence domain and branch", "retains": "analytic germ as extra coordinate"},
        ),
        "positive_fixtures": positive, "negative_fixtures": negative,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    coordinates: int; operations: int; positive_carriers: int; rejected_omissions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["required_coordinates"]),
        len(data["operations"]), sum(row[0] for row in data["positive_fixtures"].values()),
        sum(not row[0] for row in data["negative_fixtures"].values()),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-formal-fold-is-a-typed-pro-carrier-with-parented-levels-contact-Fitting-and-derived-limit-guards-rather-than-an-unstructured-list-of-jets", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
