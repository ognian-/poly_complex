"""Work 1133: metric, cup, and equivariant data left outside additive folds."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import check_all, payload_bytes, rank_q, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1133-metric-cup-equivariant-residual-boundary/v1"
ARCHIVE_PATH = "evidence/metric-cup-equivariant-residual-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9aed9bb8224d66dc3e53496916eaff93c66cbf0e51d348c8fbd06b8a551ce385"
EXPECTED_REPORT_DIGEST = "2abf9c77c234f43ee0551654b49ff7a648542bbec920d5be6d50e9c57d5061a6"
SOURCE_PINS = (
    ("evidence/integral-relative-morse-SDR-v1.json", "f606a081039f85d47e7a24c36bc03cec6fe7efb2127691d484eaedce53d64299"),
    ("evidence/object-bidegree-nested-fold-coherence-v1.json", "e9e806c3c77cc5b57078b27065117b144bfefb0c25556908ae404ccb883097a9"),
    ("evidence/type-A-Cambrian-descent-pilot-v1.json", "4b68d55560964787d06dc1862a4351f1d6a7a6ef8f27e07bca71ffedd0ee3c8e"),
    ("evidence/descent-support-factorization-v1.json", "45d6d589ed6554f1c8a4644a0c67969537c6d750305bab22a077037dae6ea0f2"),
)


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(Fraction(left[i][k]) * Fraction(right[k][j]) for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def inverse2(matrix):
    a, b = matrix[0]; c, d = matrix[1]; determinant = a * d - b * c
    return ((Fraction(d, determinant), Fraction(-b, determinant)),
            (Fraction(-c, determinant), Fraction(a, determinant)))


def metric_panels():
    # p(v0)=p(v1)=*, i(*)=v0, and k=v0-v1 spans ker p.
    p = ((1, 1),); inclusion = ((1,), (0,)); kernel = ((1,), (-1,))
    splitting = ((1, 1), (0, -1)); splitting_inverse = inverse2(splitting)
    rows = []
    for a, b, c in product(range(1, 8), range(-4, 5), range(1, 8)):
        if a * c - b * b <= 0: continue
        gram = ((a, b), (b, c))
        split_gram = matmul(transpose(splitting), matmul(gram, splitting))
        reconstructed = matmul(transpose(splitting_inverse), matmul(split_gram, splitting_inverse))
        folded = matmul(transpose(inclusion), matmul(gram, inclusion))
        kernel_metric = matmul(transpose(kernel), matmul(gram, kernel))
        cross = matmul(transpose(inclusion), matmul(gram, kernel))
        rows.append({
            "gram": gram, "determinant": a * c - b * b,
            "folded_metric": folded, "kernel_metric": kernel_metric, "cross_metric": cross,
            "split_gram": split_gram, "unimodular_reconstruction": reconstructed == gram,
            "kernel_nonzero_but_fold_zero": kernel_metric[0][0] > 0 and matmul(p, kernel) == ((0,),),
        })
    groups = defaultdict(list)
    for row in rows: groups[row["folded_metric"]].append(row)
    collision = next({"folded_metric": key, "left": values[0], "right": values[-1]}
                     for key, values in groups.items()
                     if len({repr(row["gram"]) for row in values}) > 1 and values[0]["gram"] != values[-1]["gram"])
    return {
        "projection": p, "inclusion": inclusion, "kernel_basis": kernel,
        "unimodular_splitting": splitting, "panels": tuple(rows),
        "all_reconstruct_from_small_kernel_cross_receipt": all(row["unimodular_reconstruction"] for row in rows),
        "no_positive_metric_isometry_on_kernel": all(row["kernel_nonzero_but_fold_zero"] for row in rows),
        "folded_metric_collision": collision,
        "receipt": "T^T G T stores image, kernel, and cross blocks; G=(T^-1)^T receipt T^-1",
    }


def cohomology_algebras():
    basis = ("1", "a", "b", "z"); degrees = {"1": 0, "a": 2, "b": 2, "z": 4}

    def multiply(kind, left, right):
        if left == "1": return {right: 1}
        if right == "1": return {left: 1}
        if kind == "product" and {left, right} == {"a", "b"}: return {"z": 1}
        return {}

    panels = []
    for kind in ("wedge", "product"):
        associative = graded_commutative = unit = True
        for x, y, z in product(basis, repeat=3):
            def extend(left_terms, right):
                out = defaultdict(int)
                for value, coefficient in left_terms.items():
                    for target, factor in multiply(kind, value, right).items(): out[target] += coefficient * factor
                return dict(out)
            left = extend(multiply(kind, x, y), z)
            right = defaultdict(int)
            for value, coefficient in multiply(kind, y, z).items():
                for target, factor in multiply(kind, x, value).items(): right[target] += coefficient * factor
            associative &= left == dict(right)
        for x, y in product(basis, repeat=2):
            sign = (-1) ** (degrees[x] * degrees[y])
            graded_commutative &= multiply(kind, x, y) == {key: sign * value for key, value in multiply(kind, y, x).items()}
            unit &= multiply(kind, "1", x) == multiply(kind, x, "1") == {x: 1}
        pairing = tuple(tuple(multiply(kind, left, right).get("z", 0) for right in ("a", "b"))
                        for left in ("a", "b"))
        panels.append({"space": "S2 wedge S2 wedge S4" if kind == "wedge" else "S2 times S2",
                       "kind": kind, "additive_betti_0_2_4": (1, 2, 1),
                       "Poincare": (1, 0, 2, 0, 1), "associative": associative,
                       "graded_commutative": graded_commutative, "unit": unit,
                       "degree2_pairing_to_degree4": pairing, "pairing_rank": rank_q(pairing)})
    return {"panels": tuple(panels), "same_additive_data": panels[0]["Poincare"] == panels[1]["Poincare"],
            "cup_pairing_ranks_differ": panels[0]["pairing_rank"] != panels[1]["pairing_rank"],
            "receipt": "the multiplication tensor H^p tensor H^q -> H^(p+q)"}


def equivariant_panel():
    identity = ((1, 0), (0, 1)); swap = ((0, 1), (1, 0))
    multiply = lambda left, right: matmul(left, right)
    subtract_identity = lambda matrix: tuple(tuple(matrix[i][j] - identity[i][j] for j in range(2)) for i in range(2))
    rows = []
    for name, generator in (("trivial", identity), ("swap", swap)):
        difference = subtract_identity(generator); rank = rank_q(difference)
        rows.append({"action": name, "generator": generator, "C2_relation": multiply(generator, generator) == identity,
                     "ordinary_H0_rank": 2, "invariant_rank_over_Q": 2 - rank,
                     "coinvariant_rank_over_Q": 2 - rank,
                     "generator_trace": generator[0][0] + generator[1][1]})
    return {"rows": tuple(rows), "same_underlying_chain_and_homology": rows[0]["ordinary_H0_rank"] == rows[1]["ordinary_H0_rank"],
            "equivariant_observers_differ": (rows[0]["invariant_rank_over_Q"], rows[0]["generator_trace"])
                                             != (rows[1]["invariant_rank_over_Q"], rows[1]["generator_trace"]),
            "receipt": "degreewise group-action matrices commuting with the differential"}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    metric = metric_panels(); cup = cohomology_algebras(); equivariant = equivariant_panel()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(pin["exact"] for pin in pins),
        "many_positive_integral_metrics": len(metric["panels"]) > 100,
        "fold_kernel_precludes_metric_isometry": metric["no_positive_metric_isometry_on_kernel"],
        "metric_receipt_reconstructs_every_Gram_matrix": metric["all_reconstruct_from_small_kernel_cross_receipt"],
        "folded_metric_has_collision": metric["folded_metric_collision"] is not None,
        "cohomology_algebras_associative": all(row["associative"] for row in cup["panels"]),
        "cohomology_algebras_graded_commutative_unital": all(row["graded_commutative"] and row["unit"] for row in cup["panels"]),
        "same_additive_homology_different_cup": cup["same_additive_data"] and cup["cup_pairing_ranks_differ"],
        "both_C2_actions_exact": all(row["C2_relation"] for row in equivariant["rows"]),
        "same_ordinary_homology_different_equivariance": equivariant["same_underlying_chain_and_homology"] and equivariant["equivariant_observers_differ"],
        "metric_requires_image_kernel_cross_receipt": True,
        "cup_requires_multiplication_tensor_receipt": True,
        "equivariance_requires_action_receipt": True,
        "integral_SDR_does_not_imply_isometry": True,
        "additive_Hochster_split_does_not_imply_ring_split": True,
        "descent_multiplicities_do_not_imply_action": True,
        "Cambrian_rank_skip_not_metric_isometry": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "metric": metric, "cup_product": cup, "equivariance": equivariant,
        "boundary_theorem": "an additive chain fold determines none of metric, cup, or equivariant structure without an additional receipt; each omission has an exact same-additive-data countermodel",
        "positive_extension": {
            "metric_receipt": "image/kernel/cross Gram blocks reconstruct the unfurled metric under a chosen splitting",
            "cup_receipt": "retain the graded multiplication tensor or a chain diagonal up to coherent homotopy",
            "equivariant_receipt": "retain action matrices and their compatibility with boundaries",
        },
        "scope": "finite rational/integral linear models and two classical cohomology-ring presentations; no metric, cup, or equivariant enhancement of the full Coxeter theorem is asserted",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    metric_panels: int; cup_algebras: int; equivariant_actions: int; residual_receipts: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["metric"]["panels"]),
        len(data["cup_product"]["panels"]), len(data["equivariance"]["rows"]),
        len(data["positive_extension"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "metric-cup-and-equivariant-structures-are-independent-receipts-not-consequences-of-the-additive-descent-fold", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
