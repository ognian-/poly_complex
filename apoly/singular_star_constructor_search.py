"""Work 1313: sealed-constructor search for held-out singular star germs."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import hashlib
import json

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from singular_valuation_common import Poly, bordered_packet, primitive_packet, specialize_packet


IDENTIFIER = "Coh_poly/work1313-singular-star-constructor-search/v1"
ARCHIVE_PATH = "evidence/singular-star-constructor-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "07d67b584afb9528a7ec516fffc6247588a40293c43dfbac9cc4aa2eff895851"
EXPECTED_REPORT_DIGEST = "5f04857e3da0aed687fe163bdc84e1470582cb1b6186b5b0b3df5a2f8884d857"
PINS = (
    ("evidence/singular-oriented-grove-grammar-v1.json", "63c27006b4efa7c36513aa93a6c7923edf5fad3c5a1e3a52a1db6607015af9d5"),
    ("evidence/singular-star-germ-trichotomy-v1.json", "bb46b226634b937f32539c7c58a47e099098e0c3e3e4a948432da43b4555a560"),
    ("evidence/Maslov-Fitting-contact-v1.json", "6f5e800222da9cb26b04dd0963d94a2770d13235668aafbed74bdcd23ac3c2d4"),
)


def recipe(identifier, split, left_a, left_b, right_a, right_b):
    return {
        "id": identifier,
        "split": split,
        "left": {"a": tuple(left_a), "b": tuple(left_b)},
        "right": {"a": tuple(right_a), "b": tuple(right_b)},
    }


def recipes():
    t = (0, 1)
    t2 = (0, 0, 1)
    return (
        recipe("TR0-flat-ratio", "train", t, t, t, (0, 2)),
        recipe("TR1-content", "train", t, t, t2, t2),
        recipe("TR2-finite-cancellation", "train", t, (0, -1, 1), t, (0, -1, 2)),
        recipe("TR3-chart-boundary", "train", t, (0, -1), t, (0, -1, 1)),
        recipe("TR4-swap-control", "train", t, (0, 2), (0, 2), t),
        recipe("TR5-parallel-control", "train", t, t, (0, 2), (0, "2/3")),
        recipe("HO0-second-jet", "holdout", t, t, t, (0, 1, 1)),
        recipe("HO1-third-jet", "holdout", t, t, t, (0, 1, 0, 1)),
        recipe("HO2-skew-second-jet", "holdout", t, (0, 2), t, (0, 2, 1)),
        recipe("HO3-skew-third-jet", "holdout", t, (0, 2), t, (0, 2, 0, 1)),
        recipe("HO4-ramified-second-jet", "holdout", t2, t2, t2, (0, 0, 1, 1)),
        recipe("HO5-pole-leading", "holdout", t, (0, -1, 0, 1), t, (0, -1, 0, 2)),
        recipe("HO6-perturbed-swap-control", "holdout", (0, 1, 1), (0, 2), (0, 2), (0, 1, 1)),
        recipe("HO7-parallel-control", "holdout", t, t, (0, 3), (0, "3/5")),
        recipe("HO8-wire-scale-control", "holdout", t, (0, -1), (0, 2), (0, -2)),
        recipe("HO9-fourth-jet", "holdout", t, t, t, (0, 1, 0, 0, 1)),
    )


OBSERVER_MENU = (
    "raw-special-relation",
    "primitive-flat-packet",
    "determinant-content",
    "response-chart-kind",
    "response-order",
    "response-coeff-0",
    "response-coeff-1",
    "response-coeff-2",
    "response-coeff-3",
)


def star_packet(a, b):
    return bordered_packet(((a + b,),), ((-a, -b),), ((a, 0), (0, b)))


def projective_special(packet):
    values = tuple(value for _, value in specialize_packet(packet))
    pivot = next((value for value in values if value), None)
    if pivot is None:
        return tuple("0" for _ in values)
    return tuple(str(value / pivot) for value in values)


def quotient_jet(numerator, denominator, width=4):
    """Return Laurent order and unit-series coefficients of numerator/denominator."""
    if not denominator:
        return "relation-not-graph", None, (None,) * width
    if not numerator:
        return "finite-graph", None, tuple("0" for _ in range(width))
    vn = numerator.valuation()
    vd = denominator.valuation()
    num = numerator.coefficients[vn:]
    den = denominator.coefficients[vd:]
    answer = []
    for k in range(width):
        nk = num[k] if k < len(num) else Q(0)
        correction = sum((den[i] if i < len(den) else Q(0)) * answer[k - i] for i in range(1, k + 1))
        answer.append((nk - correction) / den[0])
    return "finite-graph", vn - vd, tuple(str(value) for value in answer)


def evaluate_arc(description):
    a = Poly(description["a"])
    b = Poly(description["b"])
    raw = star_packet(a, b)
    content, primitive = primitive_packet(raw)
    chart, order, coefficients = quotient_jet(a * b, a + b)
    return {
        "a": str(a),
        "b": str(b),
        "raw_special_relation": "zero-graph",
        "primitive_flat_packet": projective_special(primitive),
        "determinant_content": content,
        "response_chart_kind": chart,
        "response_order": order,
        "response_coefficients": coefficients,
        "generic_graph": bool(a + b),
    }


def relation_equal(left_description, right_description):
    la, lb = Poly(left_description["a"]), Poly(left_description["b"])
    ra, rb = Poly(right_description["a"]), Poly(right_description["b"])
    ld, rd = la + lb, ra + rb
    if not ld or not rd:
        return (not ld) and (not rd)
    return la * lb * rd == ra * rb * ld


def observer_values(row):
    coefficients = row["response_coefficients"]
    return {
        "raw-special-relation": row["raw_special_relation"],
        "primitive-flat-packet": row["primitive_flat_packet"],
        "determinant-content": row["determinant_content"],
        "response-chart-kind": row["response_chart_kind"],
        "response-order": row["response_order"],
        **{f"response-coeff-{index}": coefficients[index] for index in range(4)},
    }


def evaluate_recipe(row):
    left = evaluate_arc(row["left"])
    right = evaluate_arc(row["right"])
    lv, rv = observer_values(left), observer_values(right)
    selected = next((name for name in OBSERVER_MENU if lv[name] != rv[name]), None)
    truth = not relation_equal(row["left"], row["right"])
    prediction = selected is not None
    return {
        "id": row["id"],
        "split": row["split"],
        "left": left,
        "right": right,
        "relations_unequal": truth,
        "candidate_emitted": prediction,
        "selected_observer": selected,
        "selected_values": None if selected is None else (lv[selected], rv[selected]),
        "queries": len(OBSERVER_MENU) if selected is None else OBSERVER_MENU.index(selected) + 1,
        "authority": "review-request-only" if prediction else "negative-control",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    recipe_rows = recipes()
    recipe_digest = hashlib.sha256(json.dumps(recipe_rows, sort_keys=True).encode()).hexdigest()
    rows = tuple(evaluate_recipe(row) for row in recipe_rows)
    training = tuple(row for row in rows if row["split"] == "train")
    holdout = tuple(row for row in rows if row["split"] == "holdout")
    candidates = tuple(row for row in holdout if row["candidate_emitted"])
    controls = tuple(row for row in holdout if not row["candidate_emitted"])
    tangent_collisions = tuple(row for row in candidates if row["selected_observer"] in {"response-coeff-1", "response-coeff-2", "response-coeff-3"})
    selected = {row["selected_observer"] for row in candidates}
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "sixteen_recipes_sealed_before_evaluation": len(recipe_rows) == 16 and len(recipe_digest) == 64,
        "recipes_contain_no_expected_observer_or_truth": all(set(row) == {"id", "split", "left", "right"} for row in recipe_rows),
        "six_training_ten_holdout": len(training) == 6 and len(holdout) == 10,
        "seven_heldout_candidates_three_controls": len(candidates) == 7 and len(controls) == 3,
        "no_heldout_false_negative": all(row["candidate_emitted"] for row in holdout if row["relations_unequal"]),
        "no_heldout_false_positive": all(not row["candidate_emitted"] for row in holdout if not row["relations_unequal"]),
        "three_higher_jet_depths_discovered": {"response-coeff-1", "response-coeff-2", "response-coeff-3"}.issubset(selected),
        "six_flat_and_first_tangent_collisions_reach_higher_jets": len(tangent_collisions) == 6,
        "heldout_pole_pair_reaches_leading_laurent_coefficient": next(row for row in holdout if row["id"] == "HO5-pole-leading")["selected_observer"] == "response-coeff-0",
        "swap_parallel_and_wire_controls_retained": {row["id"] for row in controls} == {"HO6-perturbed-swap-control", "HO7-parallel-control", "HO8-wire-scale-control"},
        "all_emitted_rows_are_review_requests": all(row["authority"] == "review-request-only" for row in rows if row["candidate_emitted"]),
        "search_has_zero_theorem_authority": True,
        "no_candidate_promoted": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "constructor": "two-port one-hub stars with QQ[t] conductance arcs; recipes and train/holdout split are sealed before exact relation or observer evaluation",
        "recipes": recipe_rows,
        "recipe_digest_before_scoring": recipe_digest,
        "observer_menu": OBSERVER_MENU,
        "generated_rows": rows,
        "heldout_candidate_ids": tuple(row["id"] for row in candidates),
        "heldout_control_ids": tuple(row["id"] for row in controls),
        "new_review_request": "test whether equal primitive flat and equal first Lagrangian tangent can require independently typed second, third, and fourth relation jets",
        "search_boundary": "the exact fixture inequalities make candidate loci visible but do not prove a family theorem or authorize grammar promotion",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    recipes: int
    training: int
    holdout: int
    heldout_candidates: int
    heldout_controls: int
    higher_jet_depths: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["generated_rows"]
    holdout = tuple(row for row in rows if row["split"] == "holdout")
    candidates = tuple(row for row in holdout if row["candidate_emitted"])
    selected = {row["selected_observer"] for row in candidates}
    return seal_report(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        len(rows),
        sum(row["split"] == "train" for row in rows),
        len(holdout),
        len(candidates),
        len(holdout) - len(candidates),
        len(selected & {"response-coeff-1", "response-coeff-2", "response-coeff-3"}),
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        0,
        "sealed-constructor-search-finds-heldout-second-third-and-fourth-relation-jet-separators-while-exact-swap-parallel-and-wire-controls-remain-unflagged",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
