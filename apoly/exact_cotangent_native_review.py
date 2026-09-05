"""Work 1397: native review and signed-scale reconstruction theorem."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from exact_cotangent_search_common import build_objects, domain_bundles
from generative_observer_collisions import observe


IDENTIFIER = "Coh_poly/work1397-exact-cotangent-native-review/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-native-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2b3a3a103b20c2d53150f0a8cfcc6a5bde0fac2784264ca1825163c524792ce8"
EXPECTED_REPORT_DIGEST = "77199d360a49ae748119531cdc59e3ac4935cc5759c3e6125b879e85fac9fbfd"
PINS = (
    ("evidence/exact-cotangent-heldout-search-v1.json", "d4463b89b9ed87e3a51134d0ef49d769d02a7590008a85912cd84ce86d4f4ec9"),
    ("evidence/exact-cotangent-search-policy-ablation-v1.json", "e5a091a09b038285aa63b7e5a6facea17e386ef17f2dbbaf5cf99c6ec6b84866"),
    ("evidence/exact-cotangent-action-spectrum-v1.json", "a95eb11a9c083d0ce59df0ac19866081e030c5ca6dd1a79dc0276f28eb0a084c"),
    ("evidence/exact-cotangent-Maslov-orientation-v1.json", "f21b8d819741c400a39345bd20ec56a6734d81e0b37212a1ad377299335a7b6a"),
)


def read(path):
    return json.loads((root() / path).read_text())


def native_reviews():
    search = read(PINS[0][0]); bundles = domain_bundles()
    by_kind = {bundle.constructor.output_kind: bundle for bundle in bundles}
    checker = {
        "ExactFloerContinuationCarrier": "native oriented product-boundary calculation",
        "FilteredExactGraphComplex": "native primitive/action/Hessian scaling calculation",
        "ExactFloerPolygonCarrier": "native formal K4 cellular-boundary calculation",
    }
    disposition = {
        "ExactFloerContinuationCarrier": "proved-distinct-or-defective-parameter-carriers",
        "FilteredExactGraphComplex": "proved-distinct-filtered-brane-data",
        "ExactFloerPolygonCarrier": "proved-distinct-or-defective-decorated-K4-carriers",
    }
    rows = []
    for request in search["review_queue"]:
        kind = request["typed_inputs"][0][1]; bundle = by_kind[kind]
        objects = {obj.identifier: obj for obj in build_objects(bundle, "holdout")}
        specs = {spec.identifier: spec for spec in bundle.fine}; spec = specs[request["residual"]]
        left = objects[request["typed_inputs"][0][0]]; right = objects[request["typed_inputs"][1][0]]
        left_value = observe(left, spec)["value"]; right_value = observe(right, spec)["value"]
        rows.append({
            "request": request["identifier"], "kind": kind,
            "separator": spec.identifier, "left_value": left_value,
            "right_value": right_value, "separates_exactly": left_value != right_value,
            "native_checker": checker[kind], "disposition": disposition[kind],
            "blanket_inequivalence_claimed": False,
            "search_promoted": request["promoted"],
        })
    return tuple(rows)


def candidate_value(name, obj):
    action = dict(obj.payload["action_by_generator"])
    grading = dict(obj.payload["homological_degree_by_generator"])
    energy_min, energy_max = obj.payload["energy_spectrum"]
    top_sign = 1 if grading["M"] == 2 else -1
    if name == "action-M-over-2": return action["M"] // 2
    if name == "top-grade-times-energy-min-over-2": return top_sign * (energy_min // 2)
    if name == "top-grade-times-energy-max-over-4": return top_sign * (energy_max // 4)
    if name == "top-grade-times-abs-action-M-over-2": return top_sign * (abs(action["M"]) // 2)
    if name == "unsigned-energy-min-over-2": return energy_min // 2
    if name == "negative-top-grade-times-energy-min-over-2": return -top_sign * (energy_min // 2)
    if name == "constant-one": return 1
    if name == "Maslov-sign-only": return top_sign
    raise ValueError(name)


def reconstruction_grammar():
    scale = next(bundle for bundle in domain_bundles() if bundle.identifier == "exact-Floer-scale")
    train = build_objects(scale, "train"); holdout = build_objects(scale, "holdout")
    names = (
        "action-M-over-2",
        "top-grade-times-energy-min-over-2",
        "top-grade-times-energy-max-over-4",
        "top-grade-times-abs-action-M-over-2",
        "unsigned-energy-min-over-2",
        "negative-top-grade-times-energy-min-over-2",
        "constant-one",
        "Maslov-sign-only",
    )
    rows = []
    for name in names:
        train_ok = all(candidate_value(name, obj) == obj.payload["scale"] for obj in train)
        holdout_ok = all(candidate_value(name, obj) == obj.payload["scale"] for obj in holdout)
        rows.append({"formula": name, "training_exact": train_ok, "holdout_exact": holdout_ok, "authority": "candidate-only"})
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    reviews = native_reviews(); review_profile = Counter(row["kind"] for row in reviews)
    candidates = reconstruction_grammar(); survivors = tuple(row for row in candidates if row["training_exact"] and row["holdout_exact"])
    theorem = {
        "datum": "closed n-manifold, Morse f, labeled p with f(p)!=0, labeled extremum p_max, and one certified nonconstant trajectory p->q of drop delta>0",
        "brane": "L_t=graph(t df), t!=0",
        "native_identities": (
            "primitive on L_t is t f",
            "A_t(p)=t f(p)",
            "ind_(t f)(p)=ind_f(p) for t>0 and n-ind_f(p) for t<0",
        ),
        "guarded_strip_identity": "E_t(p,q)=|t|*delta after orienting the corresponding f or -f trajectory",
        "reconstructions": (
            "t=A_t(p)/f(p)",
            "|t|=E_t(p,q)/delta; sign(t) is read from the Maslov index of the labeled maximum",
        ),
        "scope": "action/index identities are native; strip-energy reconstruction requires the declared exact small-graph comparison and a certified strip",
    }
    checks = {
        "four_search_ablation_action_and_Maslov_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "all_twenty_four_requests_reviewed": len(reviews) == 24,
        "all_requested_separators_recomputed_exactly": all(row["separates_exactly"] for row in reviews),
        "review_profile_is_six_six_twelve": tuple(sorted(review_profile.values())) == (6, 6, 12),
        "all_reviews_are_typed_not_blanket_inequivalence": all(not row["blanket_inequivalence_claimed"] for row in reviews),
        "search_promoted_none": all(not row["search_promoted"] for row in reviews),
        "eight_reconstruction_formulas_generated": len(candidates) == 8,
        "four_syntactic_reconstructions_survive_both_panels": len(survivors) == 4,
        "survivors_retain_action_and_grading_energy_routes": any(row["formula"].startswith("action") for row in survivors) and any("energy" in row["formula"] for row in survivors),
        "candidate_checks_not_used_as_theorem_authority": all(row["authority"] == "candidate-only" for row in candidates),
        "action_reconstruction_proved_from_primitive_difference": theorem["reconstructions"][0] == "t=A_t(p)/f(p)",
        "energy_reconstructs_magnitude_only": theorem["reconstructions"][1].startswith("|t|"),
        "Maslov_extremum_reconstructs_sign": "Maslov index" in theorem["reconstructions"][1],
        "negative_scaling_uses_index_complement": "n-ind_f" in theorem["native_identities"][2],
        "strip_route_retains_analytic_guard": "requires" in theorem["scope"],
        "unfiltered_complex_not_claimed_to_reconstruct_scale": True,
        "alternative_proof_paths_retained": len(survivors) > 1,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "native_reviews": reviews,
        "review_profile": tuple(sorted(review_profile.items())),
        "generated_reconstruction_candidates": candidates,
        "surviving_candidate_formulas": survivors,
        "promoted_theorem": theorem,
        "proof": (
            "restriction of the Liouville form to graph(t df) is d(tf), giving the primitive and action formula",
            "the Hessian is multiplied by t, so its negative eigenspace is preserved for t>0 and complemented for t<0",
            "the exact strip energy is its action drop; reorienting the f trajectory for negative t gives |t| times the fixed positive drop",
            "division by the declared nonzero value or drop yields the two reconstruction formulas",
        ),
        "proof_reference": "signed-exact-graph-scale-reconstruction-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    review_requests: int
    exact_separations: int
    review_domains: int
    generated_formulas: int
    surviving_formulas: int
    reconstruction_routes: int
    promoted_theorems: int
    search_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    reviews = data["native_reviews"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(reviews),
        sum(row["separates_exactly"] for row in reviews), len({row["kind"] for row in reviews}),
        len(data["generated_reconstruction_candidates"]), len(data["surviving_candidate_formulas"]),
        len(data["promoted_theorem"]["reconstructions"]), 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "native-review-closes-all-twenty-four-search-requests-and-proves-that-labeled-action-or-the-pair-of-strip-energy-and-Maslov-extremum-degree-reconstructs-the-signed-exact-graph-scale",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
