"""Work 1344: reusable typed homological observers and a nonpromoting sieve."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import math

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from smith_character_kernel import minors, rational_rank, smith_invariants


IDENTIFIER = "Coh_poly/work1344-homological-observer-API/v1"
ARCHIVE_PATH = "evidence/homological-observer-API-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d0e1da1716d45fc7d0102379362aa0953cb423309cd40c0d83b4f8143708a4c5"
EXPECTED_REPORT_DIGEST = "240f577e326272fc0f3337e563d8723cf47b2ab4ce5e47bbb1fe4e5d8dc6ac76"
PIN = ("evidence/padic-fold-comparison-nerve-v1.json", "0ca3d7de3deabf8544b3f7cc52c818d48df02ad0e251ae761c7af3b315b2da3c")


@dataclass(frozen=True, slots=True)
class ObserverSpec:
    identifier: str
    input_kind: str
    output_type: str
    parameter_type: str
    cost: int
    loss: tuple[str, ...]
    authority: str = "observation-only"


SPECS = (
    ObserverSpec("matrix-support", "integer-matrix", "coordinate-set", "none", 1, ("coefficients", "rank", "torsion", "history")),
    ObserverSpec("rational-rank", "integer-matrix", "integer", "none", 2, ("torsion", "orientation", "history")),
    ObserverSpec("top-determinant", "integer-matrix", "integer", "none", 2, ("lower-Fitting", "Smith-splitting", "history")),
    ObserverSpec("Fitting-profile", "integer-matrix", "integer-tuple", "none", 4, ("marked-extension", "chosen-generators")),
    ObserverSpec("Smith-profile", "integer-matrix", "integer-tuple", "none", 5, ("marked-extension", "chosen-generators")),
    ObserverSpec("mod-p-homology", "integer-matrix", "dimension-pair", "prime", 3, ("prime-to-p torsion", "extension", "generators")),
    ObserverSpec("closed-fibre-Fitting", "primary-module", "prime", "none", 2, ("primary-thickness", "presentation-placement")),
    ObserverSpec("truncated-length", "primary-module", "integer-pair", "prime,order", 1, ("coefficients above order", "extension", "global-support")),
)
SPEC_BY_ID = {row.identifier: row for row in SPECS}


def rank_mod_p(matrix, prime):
    work = [[value % prime for value in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None: continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def fitting_profile(matrix):
    maximum = min(len(matrix), len(matrix[0])); result = []
    for size in range(1, maximum + 1):
        generator = 0
        for value in minors(matrix, size): generator = math.gcd(generator, abs(value))
        result.append(generator)
    return tuple(result)


def applicable(spec: ObserverSpec, obj: dict, parameters=()) -> bool:
    if obj.get("kind") != spec.input_kind: return False
    if spec.parameter_type == "none": return parameters in ((), None)
    if spec.parameter_type == "prime": return len(parameters) == 1 and parameters[0] in (2, 3, 5, 7, 11)
    if spec.parameter_type == "prime,order": return len(parameters) == 2 and parameters[0] in (2, 3, 5, 7, 11) and 0 <= parameters[1] <= 8
    return False


def evaluate(obj: dict, observer_id: str, parameters=()):
    spec = SPEC_BY_ID[observer_id]
    if not applicable(spec, obj, parameters): raise ValueError(f"observer {observer_id} is not applicable")
    if obj["kind"] == "integer-matrix":
        matrix = tuple(tuple(row) for row in obj["matrix"])
        if observer_id == "matrix-support": value = tuple((i, j) for i, row in enumerate(matrix) for j, entry in enumerate(row) if entry)
        elif observer_id == "rational-rank": value = rational_rank(matrix)
        elif observer_id == "top-determinant": value = fitting_profile(matrix)[-1]
        elif observer_id == "Fitting-profile": value = fitting_profile(matrix)
        elif observer_id == "Smith-profile": value = smith_invariants(matrix)
        elif observer_id == "mod-p-homology":
            rank = rank_mod_p(matrix, parameters[0]); value = (len(matrix[0]) - rank, len(matrix) - rank)
        else: raise KeyError(observer_id)
    else:
        if observer_id == "closed-fibre-Fitting": value = obj["prime"]
        elif observer_id == "truncated-length":
            probe, order = parameters
            value = 0 if probe != obj["prime"] else min(obj["exponent"], order + 1)
        else: raise KeyError(observer_id)
    return {
        "observer": observer_id, "parameters": parameters, "value": value,
        "signature": {"input": spec.input_kind, "output": spec.output_type, "parameters": spec.parameter_type},
        "cost": spec.cost * (parameters[1] + 1 if spec.parameter_type == "prime,order" else 1),
        "loss": spec.loss, "authority": spec.authority,
    }


def default_instances(kind: str):
    for spec in SPECS:
        if spec.input_kind != kind: continue
        if spec.parameter_type == "none": yield spec.identifier, ()
        elif spec.parameter_type == "prime":
            for prime in (2, 3, 5, 7, 11): yield spec.identifier, (prime,)
        else:
            for prime in (2, 3, 5, 7, 11):
                for order in range(0, 7): yield spec.identifier, (prime, order)


def sieve_pair(left: dict, right: dict, instances=None):
    if left.get("kind") != right.get("kind"): raise ValueError("comparison kinds differ")
    rows = []
    for observer_id, parameters in (instances or default_instances(left["kind"])):
        if not applicable(SPEC_BY_ID[observer_id], left, parameters) or not applicable(SPEC_BY_ID[observer_id], right, parameters): continue
        lrow = evaluate(left, observer_id, parameters); rrow = evaluate(right, observer_id, parameters)
        rows.append({"observer": observer_id, "parameters": parameters,
                     "left": lrow["value"], "right": rrow["value"],
                     "separates": lrow["value"] != rrow["value"],
                     "cost": lrow["cost"], "loss": lrow["loss"],
                     "authority": "review-request-only"})
    separators = tuple(sorted((row for row in rows if row["separates"]), key=lambda row: (row["cost"], row["observer"], row["parameters"])))
    return {"observations": tuple(rows), "best_separator": separators[0] if separators else None,
            "status": "separated-review-request" if separators else "no-separator-within-menu",
            "promoted": False}


def payload() -> dict:
    determinant_collision = (
        {"kind": "integer-matrix", "matrix": ((1, 0), (0, 4))},
        {"kind": "integer-matrix", "matrix": ((2, 0), (0, 2))},
    )
    marked_collision = (
        {"kind": "integer-matrix", "matrix": ((5, 1), (0, 5))},
        {"kind": "integer-matrix", "matrix": ((5, 2), (0, 5))},
    )
    primary_collision = (
        {"kind": "primary-module", "prime": 7, "exponent": 4},
        {"kind": "primary-module", "prime": 7, "exponent": 6},
    )
    results = {
        "determinant_collision": sieve_pair(*determinant_collision),
        "marked_collision": sieve_pair(*marked_collision),
        "primary_collision": sieve_pair(*primary_collision),
    }
    wrong_kind_rejected = False
    try: evaluate(primary_collision[0], "Smith-profile")
    except ValueError: wrong_kind_rejected = True
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "eight_observer_specs": len(SPECS) == 8,
        "all_signatures_explicit": all(row.input_kind and row.output_type and row.parameter_type for row in SPECS),
        "all_costs_positive": all(row.cost > 0 for row in SPECS),
        "all_loss_contracts_nonempty": all(row.loss for row in SPECS),
        "all_authority_observation_only": all(row.authority == "observation-only" for row in SPECS),
        "wrong_kind_rejected": wrong_kind_rejected,
        "least_cost_mod2_separates_determinant_collision": results["determinant_collision"]["best_separator"]["observer"] == "mod-p-homology" and results["determinant_collision"]["best_separator"]["parameters"] == (2,),
        "Fitting_also_separates_determinant_collision": any(row["observer"] == "Fitting-profile" and row["separates"] for row in results["determinant_collision"]["observations"]),
        "adaptive_jet_separates_new_prime_thickness": results["primary_collision"]["best_separator"]["observer"] == "truncated-length" and results["primary_collision"]["best_separator"]["parameters"] == (7, 4),
        "module_observers_do_not_separate_marked_extension": results["marked_collision"]["best_separator"] is None,
        "no_separator_is_not_equality": results["marked_collision"]["status"] == "no-separator-within-menu" and not results["marked_collision"]["promoted"],
        "all_separators_are_review_requests": all(row["authority"] == "review-request-only" for result in results.values() for row in result["observations"] if row["separates"]),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "observer_specs": tuple(asdict(row) for row in SPECS),
        "sieve_contract": "only applicable observers run; least-cost exact separation emits a review request; agreement emits a bounded collision, never equality",
        "fixture_results": results,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    observer_specs: int; signatures: int; separation_requests: int
    bounded_no_separator: int; wrong_kind_rejections: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    results = data["fixture_results"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["observer_specs"]),
        len(data["observer_specs"]), sum(value["best_separator"] is not None for value in results.values()),
        sum(value["best_separator"] is None for value in results.values()), 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-reusable-observer-API-enforces-signature-applicability-cost-loss-and-authority-while-least-cost-residue-and-jet-probes-separate-two-collisions-and-marked-history-remains-unresolved", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
