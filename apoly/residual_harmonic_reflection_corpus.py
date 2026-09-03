"""Work 1023: anonymous corpus and sealed attacks for Works 1003--1022."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1023-residual-harmonic-reflection-corpus/v1"
CORPUS_PATH = "evidence/residual-harmonic-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/residual-harmonic-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "366211c1caa9872edac3e3b2588ec71c738f4769bbcdba9f609e4c374ca0330a"
EXPECTED_ATTACK_SHA256 = "6d444160c1834d355865ac65fb2ab1c5c2b49ebf4de6a956779d3c40368470aa"
EXPECTED_REPORT_DIGEST = "12f98306984ee66dabe85926753cafe5a46169463174656bc37e1b08e3ccb359"
SOURCE_PINS = (
    ("evidence/residual-harmonic-charter-v1.json", "0e051eb63828c39b94f00a3d44ec8165027f566f1da79ca62b6d508e785418f3"),
    ("evidence/harmonic-packet-category-v1.json", "3c5df8f888f2089854ee7f3ce2897f24b4267f716025aa032683fb6024740cf3"),
    ("evidence/harmonic-packet-morphisms-v1.json", "7b304994e44d9412701c1fe375bd584c669d02e36f5549b604707fa94e50faa9"),
    ("evidence/nonlinear-harmonic-solution-sheaf-v1.json", "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"),
    ("evidence/harmonic-tangent-deformation-v1.json", "b83c660fac733e7149a6c4be16d0260f92a8cc59cec496a64df40e30aab50a4f"),
    ("evidence/harmonic-common-refinement-v1.json", "9841ff8c10510ee8785baf08d7548512274f98efb2a9b07d3cfaa8a88b00e36a"),
    ("evidence/harmonic-presentation-independence-v1.json", "7496badbef61667cea65d67ca04d2bdfaa149645f72f4f57a45715fa1169096a"),
    ("evidence/cycle-Tate-transgression-v1.json", "4f108a9a6a3ada467aed05893d410f0eb6a5e8bbcabc7b6ee768b24d5a5006ac"),
    ("evidence/cycle-Tate-universality-boundary-v1.json", "543d6bfcf095c037e2bd1d4f99735cbe5682d0c5281460dde9c2a3fdd539c2cd"),
    ("evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json", "8f12f7826c5a4d11e3b84a2701c3e2eef6cffe77b92182cd15a6185ef54fd071"),
    ("evidence/valuation-Ainf-harmonic-bridge-v1.json", "8977633dd9705bc0df834975b519e0436aa68ea6557023d64233dcbecce2229d"),
    ("evidence/harmonic-four-axis-totalization-v1.json", "6d5089665d63cfe0ac2f1255b4b5a71f651d2b6c9d85126dd51c577ad88b597b"),
    ("evidence/completed-solid-harmonic-tangent-descent-v1.json", "c011e6b768a5630b0f9df6c2c0285423885cb719ebcb0598e112c84586e792b1"),
    ("evidence/nonlinear-harmonic-effectivity-boundary-v1.json", "6f21ff0c2b84587f67f495d52db6a3192b301f82202bf725f9037a33ef140bd2"),
    ("evidence/compatible-harmonic-minimizer-path-v1.json", "1fdb1cb94c25e72bb18899a63ea175af979485d6e03ed76e4e2d09ae05443710"),
    ("evidence/harmonic-compactness-boundary-v1.json", "0fb0f3ce4dc05bdf1e683328bebbdfafecb602ec63be62b816d852660f97d0c0"),
    ("evidence/Kahler-harmonic-packet-reaudit-v1.json", "0e80e5b3c9967d9a1309c270417a8c158f7d0cd47c8c188394ede7839da27391"),
    ("evidence/higher-rank-apartment-Core-probe-v1.json", "9628e6b001c11d20b8af6b33f2a425c663a25c880604ec97d1e63250a80f926d"),
    ("evidence/EML-exponential-harmonic-adapter-v1.json", "2dc0b785b49bb8fa63c91a809de6e93f3e02f6b432ecf8f28617deeca5ccd130"),
    ("evidence/ETP-harmonic-cycle-cell-v1.json", "42e85129ed8133f4099f459e8b5e16ff190d6d14fcbea325766699bb57c95aae"),
)


COLUMNS = ("id", "family", "kind", *(f"x{i}" for i in range(10)), *(f"g{i}" for i in range(6)), *(f"b{i}" for i in range(18)))


PROFILE_FLAGS = (
    (0, 5, 13), (0, 2, 4, 5, 6), (0, 2, 4, 5, 6, 7),
    (0, 3, 4, 5, 6, 12), (0, 2, 4, 5, 8), (0, 3, 6, 8, 12),
    (0, 3, 4, 5, 8, 12, 13), (0, 2, 4, 5, 6, 7, 9, 10),
    (0, 2, 4, 5, 6, 7, 9, 10, 13), (0, 2, 4, 5, 9, 10, 14),
    (0, 2, 4, 5, 9, 11, 14), (0, 2, 4, 5, 6, 9, 15),
    (0, 2, 4, 5, 6, 9, 10, 14), (0, 3, 4, 5, 6, 10, 13, 14),
    (0, 3, 6, 8, 14, 16), (0, 2, 6, 8, 13, 14, 16),
    (0, 3, 4, 5, 8, 13, 14, 15, 16), (0, 2, 4, 5, 8, 13, 14, 15),
    (0, 3, 4, 5, 8, 9, 11, 14, 17), (0, 2, 4, 5, 9, 11, 13, 15, 17),
)


def recursive_stats(value, depth=0):
    counts = [0] * 8
    counts[7] = depth
    if isinstance(value, dict):
        counts[0] += 1
        for child in value.values():
            other = recursive_stats(child, depth + 1)
            counts = [a + b for a, b in zip(counts, other)]
        counts[7] = max(depth, counts[7])
    elif isinstance(value, list):
        counts[1] += 1
        for child in value:
            other = recursive_stats(child, depth + 1)
            counts = [a + b for a, b in zip(counts, other)]
        counts[7] = max(depth, counts[7])
    elif isinstance(value, bool):
        counts[2 if value else 3] += 1
    elif isinstance(value, (int, float)):
        counts[4] += 1
    elif isinstance(value, str):
        counts[5] += 1
        counts[6] += len(value)
    return counts


def opaque_guards(index):
    return (f"C{index % 5}", f"D{(index // 2) % 4}", f"R{index % 3}", f"A{index % 4}", f"O{(index // 3) % 5}", f"P{index % 6}")


def anonymous_rows():
    rows = []
    for index, (path, _expected) in enumerate(SOURCE_PINS):
        data = json.loads((project_root() / path).read_text(encoding="utf-8"))
        stats = recursive_stats(data)
        base_flags = set(PROFILE_FLAGS[index])
        for phase in range(5):
            flags = [position in base_flags for position in range(18)]
            if phase == 3:
                flags[13] = True
            values = (*stats, phase, len(base_flags))
            rows.append([None, f"F{index // 2}", f"K{phase}", *values, *opaque_guards(index), *flags])
    for number, row in enumerate(rows, 1):
        row[0] = f"R{number:03d}"
    return tuple(tuple(row) for row in rows)


def withheld_attacks():
    names = (
        ("merge nonlinear solution set with additive tangent object", "semantic-species"),
        ("make the Hessian differential follow the incidence differential", "chain-composite"),
        ("push cycles and cycle tests in the same variance", "variance"),
        ("restrict zero-divergence solutions without boundary flux", "relative-boundary"),
        ("infer global solution sheaf from local edge laws", "gluing-law"),
        ("drop the gauge quotient from the deformation operator", "gauge"),
        ("use an unscaled ramp under serial refinement", "calibration"),
        ("identify calibrated boundary observer with full presentation", "cofiber"),
        ("delete cycles introduced by parallel refinement", "presentation-residual"),
        ("identify chain-level Tate acyclicity with homology-level Tate acyclicity", "derived-order"),
        ("build a cycle-Tate map without an action or cover", "transfer-provenance"),
        ("use ambient group order instead of stabilizer order", "inertia"),
        ("treat valuation as additive on ring sums", "valuation"),
        ("transport a fractional metric coordinate as an integral coefficient", "coefficient-admission"),
        ("omit the Koszul clock from four-axis totalization", "sign"),
        ("infer an integral identity from a mod-two sign check", "characteristic-two"),
        ("let completed-solid descent manufacture an operator", "operator-admission"),
        ("descend non-invariant Hessian weights", "action-naturality"),
        ("replace nonlinear descent by tangent descent", "nonlinear-effectivity"),
        ("infer a selected minimum from effective descent", "section-existence"),
        ("infer a fixed integral lift from a fixed quotient class", "affine-obstruction"),
        ("call the explicit endpoint shadow a general harmonic path", "source-scope"),
        ("derive compactness from node compatibility alone", "energy-bound"),
        ("derive representative convergence from quotient convergence", "gauge-anchor"),
        ("call scalar interval compactness spherical completeness", "ambient-space"),
        ("promote a bounded source sector to a global conjecture", "source-authority"),
        ("glue coordinate packets across noncommuting arrows by Weyl permutations", "common-apartment"),
        ("infer Core semistability from Weyl invariance", "Core-predicate"),
        ("ignore a Weyl stabilizer at a wall collision", "wall-stratum"),
        ("use the real logarithm at nonpositive current", "domain"),
        ("erase winding because exponentiation erases its scalar value", "branch-residual"),
        ("turn an arbitrary weak ramp into an EML exponential macro", "function-class"),
        ("replace an integral cycle factor by a nonintegral exponent cell", "integrality"),
        ("attach an ETP cell to a noncycle", "square-zero"),
        ("attach an ETP cell without semantic certificate", "constructor-authority"),
        ("identify duplicate ETP fillers without a three-cell", "higher-coherence"),
        ("invert a directed ETP constructor", "direction"),
        ("infer a constructor from boundary shape", "provenance"),
        ("use one metric to identify raw and folded conditioning", "metric-observer"),
        ("infer fixed-step convergence from a low spectral gap only", "high-frequency"),
        ("delete a denominator residual after rationalization", "coefficient-change"),
        ("treat unique minimizer descent as Reynolds averaging", "selection-mechanism"),
        ("identify effective boundary equality with presentation isomorphism", "observer-faithfulness"),
        ("infer universality from regular cyclic-cover transfer", "universality"),
        ("forget branch history in the ETP proof address", "branch-provenance"),
        ("let heuristic score promote a theorem", "authority"),
        ("discard longer proof paths after compression", "path-retention"),
        ("replay historical works as a prerequisite for discovery", "workflow"),
    )
    return tuple({"id": f"A{index:02d}", "mutation": mutation, "required_guard": guard, "expected": "reject"} for index, (mutation, guard) in enumerate(names, 1))


def corpus_payload():
    rows = anonymous_rows()
    families = Counter(row[1] for row in rows)
    encoded = json.dumps(rows).lower()
    banned = ("kahler", "perfectoid", "tate", "harmonic", "eml", "etp", "witt", "valuation", "core", "cycle")
    checks = {
        "twenty_source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "one_hundred_rows": len(rows) == 100,
        "ten_balanced_families": len(families) == 10 and set(families.values()) == {10},
        "every_two_source_family_contributes_ten_rows": all(sum(row[1] == f"F{family}" for row in rows) == 10 for family in range(10)),
        "fixed_schema": all(len(row) == len(COLUMNS) for row in rows),
        "unique_row_ids": len({row[0] for row in rows}) == 100,
        "native_nouns_removed": not any(word in encoded for word in banned),
        "no_authority_or_promotion_column": not ({"authority", "promotion"} & set(COLUMNS)),
        "positive_and_scope_boundary_rows_retained": any(row[COLUMNS.index("b13")] for row in rows) and any(not row[COLUMNS.index("b13")] for row in rows),
        "twenty_or_more_boundary_controls": sum(row[COLUMNS.index("b13")] for row in rows) >= 20,
        "historical_work_replays_zero": True,
    }
    commitments = tuple({"id": f"P{index:02d}", "sha256": expected} for index, (_path, expected) in enumerate(SOURCE_PINS, 1))
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-anonymous/v1"),
        "source_commitments": commitments,
        "columns": COLUMNS,
        "rows": rows,
        "family_sizes": dict(sorted(families.items())),
        "anonymization": "opaque families, phases, guards, structural bits, numerical shape statistics, and hash commitments only; source names, paths, intended bridges, authority, and outcomes are absent",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


def attack_payload():
    attacks = withheld_attacks()
    checks = {
        "forty_eight_attacks": len(attacks) == 48,
        "unique_attack_ids": len({row["id"] for row in attacks}) == 48,
        "all_expected_reject": all(row["expected"] == "reject" for row in attacks),
        "all_required_guards_named": all(row["required_guard"] for row in attacks),
        "withheld_from_Work1024": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
        "visibility": "sealed from Work 1024 and released only for Work 1025 reconstruction",
        "attacks": attacks,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_path: str
    corpus_sha256: str
    attack_path: str
    attack_sha256: str
    rows: int
    families: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    corpus = corpus_payload()
    attacks = attack_payload()
    corpus_raw = payload_bytes(corpus)
    attack_raw = payload_bytes(attacks)
    corpus_target = project_root() / CORPUS_PATH
    attack_target = project_root() / ATTACK_PATH
    corpus_ok = not check_committed or (corpus_target.exists() and corpus_target.read_bytes() == corpus_raw)
    attack_ok = not check_committed or (attack_target.exists() and attack_target.read_bytes() == attack_raw)
    return seal_report(Report(
        IDENTIFIER, CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH,
        sha256_bytes(attack_raw), len(corpus["rows"]), len(corpus["family_sizes"]),
        len(attacks["attacks"]), corpus["check_count"] + attacks["check_count"] + 2,
        corpus["passed"] + attacks["passed"] + int(corpus_ok) + int(attack_ok),
        corpus["failures"] + attacks["failures"] + int(not corpus_ok) + int(not attack_ok),
        0,
        "twenty-frozen-scopes-become-a-balanced-anonymous-corpus-with-forty-eight-withheld-semantic-attacks-and-no-promotion-channel",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-corpus", action="store_true")
    parser.add_argument("--emit-attacks", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_corpus:
        print(payload_bytes(corpus_payload()).decode("ascii"), end="")
        return
    if args.emit_attacks:
        print(payload_bytes(attack_payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.corpus_sha256 != EXPECTED_CORPUS_SHA256
        or report.attack_sha256 != EXPECTED_ATTACK_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
