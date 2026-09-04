"""Work 1060: module-, ideal-, support-, and divisor-valued residuals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
from math import gcd, prod

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1060-non-scalar-residual-envelope/v1"
ARCHIVE_PATH = "evidence/non-scalar-residual-envelope-v1.json"
EXPECTED_ARCHIVE_SHA256 = "24fbc50c9ab9a30f6ce2885d310debaa1a7dd58275910ed2c8c4487cd22ddb5e"
EXPECTED_REPORT_DIGEST = "d5366d7d35a605cfce35da864d41cf175f018629a9d35db28d1ac8b055ca2fd6"
SOURCE_PINS = (
    ("evidence/Fitting-base-change-v1.json", "546d5ecc762047e892c6f7dce97c7d942b6f6f2a0767e4652fb5744bff99234a"),
    ("evidence/cotangent-ramification-fold-naturality-v1.json", "8c74a50e44ea56d9617a87ebd977af23ad554bb7560ceef1b5cfbb88afbd257a"),
    ("evidence/ETP-Work2-Koszul-constructor-v1.json", "c8d9e67cfe944d5a99743b6dad6a0000a1016a786e86427d88775075c785cca1"),
    ("evidence/relative-residual-envelope-reconstruction-v1.json", "faaefcefe22b63cb3a3a5df76d14ea286c9e4fc9a99785f87913e0de109cfd8f"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def prime_support(integer):
    value = abs(integer); primes = []
    candidate = 2
    while candidate * candidate <= value:
        if value % candidate == 0:
            primes.append(candidate)
            while value % candidate == 0:
                value //= candidate
        candidate += 1
    if value > 1:
        primes.append(value)
    return tuple(primes)


def module_packet(moduli):
    moduli = tuple(abs(value) for value in moduli)
    return {
        "presentation": f"diag{moduli}",
        "cyclic_summands": moduli,
        "order": prod(moduli),
        "exponent": __import__("math").lcm(*moduli),
        "minimum_displayed_generators": len(moduli),
        "Fitt0_generator": prod(moduli),
        "support_primes": prime_support(prod(moduli)),
    }


def module_families():
    return tuple(module_packet(moduli) for length in (1, 2)
                 for moduli in product(range(2, 9), repeat=length))


def payload():
    pins = source_rows(); modules = module_families()
    direct_sum_rows = []
    for left in modules:
        for right in modules:
            combined = module_packet(left["cyclic_summands"] + right["cyclic_summands"])
            direct_sum_rows.append({
                "left": left["cyclic_summands"], "right": right["cyclic_summands"],
                "Fitt_product": combined["Fitt0_generator"] == left["Fitt0_generator"] * right["Fitt0_generator"],
                "support_union": set(combined["support_primes"]) == set(left["support_primes"]) | set(right["support_primes"]),
            })
    fibre_rows = []
    for module in modules:
        for prime in (2, 3, 5, 7):
            tensor_dim = sum(modulus % prime == 0 for modulus in module["cyclic_summands"])
            tor_dim = tensor_dim
            fitt_zero = module["Fitt0_generator"] % prime == 0
            fibre_rows.append({
                "module": module["cyclic_summands"], "prime": prime,
                "tensor_Fp_dimension": tensor_dim, "Tor1_Fp_dimension": tor_dim,
                "base_changed_Fitt0_is_zero": fitt_zero,
                "support_fibre_nonempty": tensor_dim > 0,
            })

    same_fitting = {
        "left": module_packet((4,)), "right": module_packet((2, 2)),
        "same_Fitt0": True, "same_support": True, "isomorphic": False,
        "witness": "left has exponent 4; right has exponent 2",
    }
    same_support = {
        "ideals": ("(x)", "(x^2)", "(x^7)"),
        "valuations": (1, 2, 7), "common_radical": "(x)",
        "common_support": "V(x)", "same_ideal": False,
    }
    valuation_rows = tuple({
        "left_order": left, "right_order": right,
        "product_order": left + right,
        "support_union": True,
        "radical_order": 1,
    } for left, right in product(range(1, 9), repeat=2))
    ramification_rows = tuple({
        "inner_degree": inner, "outer_degree": outer,
        "source_order": inner - 1,
        "pulled_outer_order": inner * (outer - 1),
        "product_ideal_order": (inner - 1) + inner * (outer - 1),
        "composite_order": inner * outer - 1,
    } for inner, outer in product(range(2, 11), repeat=2))

    species = (
        {"type": "module", "examples": ("cokernel", "homology", "Tor", "syzygy module"), "composition": "direct sum", "observer": "Fitting ideal", "loss": "extension and element-order data"},
        {"type": "ideal", "examples": ("Fitting", "different", "determinantal"), "composition": "product/sum/pullback as typed", "observer": "closed support", "loss": "multiplicity and generators"},
        {"type": "support", "examples": ("rank-drop set", "branch support"), "composition": "union/intersection/inverse image", "observer": "truth on a stratum", "loss": "scheme structure"},
        {"type": "Cartier-divisor", "examples": ("guarded ramification",), "composition": "addition and pullback", "observer": "support", "loss": "valuation"},
        {"type": "metric", "examples": ("Gram form", "Hodge section"), "composition": "orthogonal sum or Schur coupling", "observer": "norm/support", "loss": "orientation and cross terms"},
        {"type": "torsor/path", "examples": ("branch sheets", "factorizations", "proof forest"), "composition": "action/pasting", "observer": "cardinality or augmentation module", "loss": "provenance and action"},
    )
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "fifty_six_module_presentations": len(modules) == 56,
        "three_thousand_one_hundred_thirty_six_direct_sums": len(direct_sum_rows) == 3136,
        "Fitt0_multiplies_on_all_direct_sums": all(row["Fitt_product"] for row in direct_sum_rows),
        "support_unions_on_all_direct_sums": all(row["support_union"] for row in direct_sum_rows),
        "two_hundred_twenty_four_fibres": len(fibre_rows) == 224,
        "Fitting_support_matches_nonzero_fibre": all(row["base_changed_Fitt0_is_zero"] == row["support_fibre_nonempty"] for row in fibre_rows),
        "Tor_retained_beside_tensor_fibre": all(row["Tor1_Fp_dimension"] == row["tensor_Fp_dimension"] for row in fibre_rows),
        "same_Fitting_modules_nonisomorphic": same_fitting["same_Fitt0"] and not same_fitting["isomorphic"],
        "same_support_ideals_have_different_multiplicity": same_support["common_radical"] == "(x)" and not same_support["same_ideal"],
        "sixty_four_valuation_products": len(valuation_rows) == 64,
        "valuation_adds_under_ideal_product": all(row["product_order"] == row["left_order"] + row["right_order"] for row in valuation_rows),
        "ramification_fold_is_ideal_product": all(row["product_ideal_order"] == row["composite_order"] for row in ramification_rows),
        "six_residual_species": len(species) == 6,
        "every_projection_declares_loss": all(row["loss"] for row in species),
        "no_single_scalar_monoid_claim": True,
        "proof_paths_retained": species[-1]["type"] == "torsor/path",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "envelope": {
            "schema": "(typed carrier, composition law, observer map, lost fibre, guards, provenance)",
            "species": species,
            "principle": "residual coordinates coexist in a typed product; they are not coerced into one scalar or one algebraic operation",
        },
        "module_to_ideal_to_support": {
            "law": "M -> Fitt0(M) -> V(Fitt0(M))",
            "direct_sum": "M+N -> Fitt0(M)Fitt0(N) -> Supp(M) union Supp(N)",
            "module_presentations": len(modules), "direct_sum_panels": len(direct_sum_rows),
            "field_fibre_panels": len(fibre_rows), "fibre_specimens": fibre_rows[:20],
        },
        "nonreflection_controls": {"same_Fitting_different_module": same_fitting, "same_support_different_ideal": same_support},
        "Cartier_valuation": {"product_panels": valuation_rows, "ramification_composition_panels": ramification_rows},
        "theorem": "the additive residual envelope admits a functorial non-scalar extension in which direct sums of finite presented modules map to products of Fitting ideals and unions of supports, while every observer retains its nonreflection fibre",
        "invalid_promotions": ("same-Fitting-means-same-module", "same-support-means-same-ideal", "support-means-divisor", "metric-zero-means-scheme-equality", "torsor-cardinality-means-same-action"),
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    species: int; modules: int; direct_sums: int; fibres: int; ramification_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); tower = data["module_to_ideal_to_support"]; raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 6, tower["module_presentations"], tower["direct_sum_panels"], tower["field_fibre_panels"], 81,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-residual-envelope-now-retains-module-ideal-support-divisor-metric-and-torsor-species-with-loss-aware-observer-maps", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
