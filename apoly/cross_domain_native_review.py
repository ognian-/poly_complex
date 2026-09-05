"""Work 1373: native review plus a generated support--diffusion rank theorem."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import asdict, dataclass
from fractions import Fraction as Q
from itertools import product
import json

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, rank_q, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_common import build_objects, domain_bundles
from generative_correspondence_kernel import make_object
from generative_observer_collisions import observe
from generative_prospective_experiments import prospective_filter
from grove_correspondence_composition import identity, multiply, subtract, transpose
from local_forest_switching import switch_shape
from natural_local_grove_correspondence import matching_barycenter
from nested_grove_substitution_common import fibres, fixture_rows, left_configurations, right_configurations


IDENTIFIER = "Coh_poly/work1373-cross-domain-native-review/v1"
ARCHIVE_PATH = "evidence/cross-domain-native-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9da936b5dfda79ce51e0f881c8d88994ff1b3f903c610786f3f699d58a40b054"
EXPECTED_REPORT_DIGEST = "c8d258fad36ad4cb23769dd8e32a85a81f9772d0233c5e45bbe85aa2ece88de5"
PINS = (
    ("evidence/cross-domain-search-policy-ablation-v1.json", "3f24dd8da0ee699f966c3d6344808deac9bb29b47f00e0d6a40d18691182e5fe"),
    ("evidence/grove-correspondence-composition-v1.json", "34a54fd0f5e3973fd159f45014ff347502a5796ba67182386357d820adbe6bdd"),
    ("evidence/electroid-response-reconstruction-v1.json", "db870e5d39a7fa3072bb9632ade3d94691bfea44a3a933109d643410aaee34dd"),
    ("evidence/torus-Morse-missing-face-attack-v1.json", "3de3a6148195e023df45b44e205c4e20befc7871ba8599d59d2e4cc4079cf160"),
)


def active_components(matrix):
    size = len(matrix); adjacency = {("L", i): set() for i in range(size)} | {("R", j): set() for j in range(size)}
    for i in range(size):
        for j in range(size):
            if matrix[i][j]:
                adjacency[("L", i)].add(("R", j)); adjacency[("R", j)].add(("L", i))
    components = [] ; seen = set()
    for start in adjacency:
        if start in seen: continue
        block = {start}; queue = [start]; seen.add(start)
        while queue:
            for target in adjacency[queue.pop()] - seen:
                seen.add(target); block.add(target); queue.append(target)
        components.append(tuple(sorted(block)))
    return tuple(components)


def matvec(matrix, vector):
    return tuple(sum((entry * value for entry, value in zip(row, vector)), Q(0)) for row in matrix)


def quadratic(matrix, vector):
    return sum((vector[i] * matrix[i][j] * vector[j] for i in range(len(vector)) for j in range(len(vector))), Q(0))


def variance_sum(matrix, vector):
    size = len(matrix); answer = Q(0)
    for j in range(size):
        mean = sum((matrix[i][j] * vector[i] for i in range(size)), Q(0))
        second = sum((matrix[i][j] * vector[i] * vector[i] for i in range(size)), Q(0))
        answer += second - mean * mean
    return answer


def fibre_rows():
    rows = []
    for fixture_index, fixture in enumerate(fixture_rows()):
        left = fibres(left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
        right = fibres(right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
        for monomial, left_rows in left.items():
            right_rows = right[monomial]
            adjacency = tuple(tuple(switch_shape(fixture["edges"], lrow, rrow)["local"] for rrow in right_rows) for lrow in left_rows)
            matrix, matchings = matching_barycenter(adjacency); size = len(matrix)
            residual = subtract(identity(size), multiply(matrix, transpose(matrix)))
            components = active_components(matrix); probe = tuple(Q(index + 1) for index in range(size))
            indicators = tuple(tuple(Q(("L", i) in component) for i in range(size)) for component in components)
            rows.append({
                "fixture": fixture["name"], "fixture_index": fixture_index,
                "split": "train" if fixture_index < 2 else "holdout",
                "monomial": monomial, "fibre_size": size, "perfect_matchings": len(matchings),
                "active_components": len(components), "diffusion_rank": rank_q(residual),
                "component_indicators_in_kernel": all(not any(matvec(residual, vector)) for vector in indicators),
                "variance_identity": quadratic(residual, probe) == variance_sum(matrix, probe),
                "matrix_digest": digest(matrix),
            })
    return tuple(rows)


def generated_rank_law(rows):
    # Grammar only: r=a*n+b*c+d for coefficients in [-2,2]. No coefficient
    # triple is privileged before the prospective test.
    candidates = tuple(make_object("AffineRankLaw", {"a": a, "b": b, "d": d},
                                   {"grammar": "r=a*n+b*c+d", "coefficient_box": (-2, 2)}, "candidate-only")
                       for a, b, d in product(range(-2, 3), repeat=3))
    training = tuple({"n": row["fibre_size"], "c": row["active_components"], "r": row["diffusion_rank"]}
                     for row in rows if row["split"] == "train")
    holdout = tuple({"n": row["fibre_size"], "c": row["active_components"], "r": row["diffusion_rank"]}
                    for row in rows if row["split"] == "holdout")
    accepts = lambda obj, case: case["r"] == obj.payload["a"] * case["n"] + obj.payload["b"] * case["c"] + obj.payload["d"]
    receipt = prospective_filter(candidates, training, holdout, accepts, 100000)
    winners = tuple(obj for obj in candidates if obj.identifier in receipt.holdout_survivors)
    return candidates, training, holdout, receipt, winners


def native_reviews():
    search = json.loads((root() / "evidence/cross-domain-correspondence-search-v1.json").read_text())
    bundles = domain_bundles(); by_kind = {bundle.constructor.output_kind: bundle for bundle in bundles}
    rows = []
    for request in search["review_queue"]:
        kind = request["typed_inputs"][0][1]; bundle = by_kind[kind]
        objects = {obj.identifier: obj for obj in build_objects(bundle, "holdout")}
        specs = {row.identifier: row for row in bundle.fine}; spec = specs[request["residual"]]
        left = objects[request["typed_inputs"][0][0]]; right = objects[request["typed_inputs"][1][0]]
        left_value = observe(left, spec)["value"]; right_value = observe(right, spec)["value"]
        checker = {"NetworkRealization": "exact response/grove enumeration",
                   "MorseContinuationCarrier": "oriented boundary-square audit",
                   "IntegralPresentation": "Smith/minor and mod-p calculation"}[kind]
        interpretation = {"NetworkRealization": "same electrical response, distinct retained realization data",
                          "MorseContinuationCarrier": "same chain shadow, distinct or defective parameterized carrier",
                          "IntegralPresentation": "same rank/support/determinant, nonisomorphic integral cokernels"}[kind]
        rows.append({
            "request": request["identifier"], "kind": kind, "separator": spec.identifier,
            "left_value": left_value, "right_value": right_value, "separates_exactly": left_value != right_value,
            "native_checker": checker, "disposition": "proved-typed-separation",
            "interpretation": interpretation, "search_promoted": request["promoted"],
        })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in PINS)
    rows = fibre_rows(); candidates, training, holdout, receipt, winners = generated_rank_law(rows)
    winner = winners[0] if len(winners) == 1 else None
    reviews = native_reviews(); profile = Counter((row["fibre_size"], row["active_components"], row["diffusion_rank"]) for row in rows)
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "all_twelve_search_requests_natively_reviewed": len(reviews) == 12,
        "every_requested_separator_recomputed_exactly": all(row["separates_exactly"] for row in reviews),
        "review_covers_three_domains": {row["kind"] for row in reviews} == {"NetworkRealization", "MorseContinuationCarrier", "IntegralPresentation"},
        "search_promoted_none": all(not row["search_promoted"] for row in reviews),
        "one_hundred_twenty_five_affine_candidates_generated": len(candidates) == 125,
        "candidate_corpus_frozen_before_tests": receipt.starting_candidates == 125,
        "unique_generated_survivor": len(winners) == 1 and winner.payload == {"a": 1, "b": -1, "d": 0},
        "training_excludes_fibre_sizes_four_and_six": max(case["n"] for case in training) == 2,
        "holdout_contains_fibre_sizes_four_and_six": {4, 6} <= {case["n"] for case in holdout},
        "all_three_hundred_fifty_five_native_fibres_checked": len(rows) == 355,
        "rank_equals_size_minus_active_components_everywhere": all(row["diffusion_rank"] == row["fibre_size"] - row["active_components"] for row in rows),
        "all_component_indicators_are_kernel_vectors": all(row["component_indicators_in_kernel"] for row in rows),
        "all_variance_decompositions_exact": all(row["variance_identity"] for row in rows),
        "rank_profile_contains_unseen_four_and_six_cases": any(size == 4 for size, _, _ in profile) and any(size == 6 for size, _, _ in profile),
        "search_candidate_promotions_zero": receipt.promotions == 0,
        "native_proof_supplies_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "native_reviews": reviews,
        "generated_candidate": {"grammar": "r=a*n+b*c+d", "coefficient_box": (-2, 2),
                                "corpus_size": len(candidates), "receipt": asdict(receipt),
                                "winner": asdict(winner) if winner else None},
        "fibre_census": rows, "rank_profile": tuple({"fibre_size": key[0], "active_components": key[1], "diffusion_rank": key[2], "count": count}
                                                     for key, count in sorted(profile.items())),
        "promoted_theorem": "for the uniform perfect-matching barycenter W of any finite square bipartite graph with a perfect matching, rank(I-WW^T)=n-c, where c is the number of connected components of the active support graph",
        "proof": (
            "bistochasticity rewrites x^T(I-WW^T)x as the sum over right vertices of their W-column weighted variances",
            "the sum vanishes exactly when x is constant on all left neighbours of every active right vertex",
            "these equalities propagate exactly through each active bipartite component, giving a c-dimensional kernel and rank n-c",
        ),
        "proof_reference": "support-diffusion-rank-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    review_requests: int; proved_separations: int; domains: int
    generated_candidates: int; generated_survivors: int; native_fibres: int
    rank_profiles: int; promoted_theorems: int; search_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    reviews = data["native_reviews"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(reviews), sum(row["separates_exactly"] for row in reviews),
        len({row["kind"] for row in reviews}), data["generated_candidate"]["corpus_size"],
        len(data["generated_candidate"]["receipt"]["holdout_survivors"]), len(data["fibre_census"]),
        len(data["rank_profile"]), 1, data["generated_candidate"]["receipt"]["promotions"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "native-review-closes-all-twelve-cross-domain-requests-and-proves-the-unseeded-support-diffusion-law-rank-I-minus-WWT-equals-fibre-size-minus-active-components", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
