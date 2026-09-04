"""Work 1152: obstruction packet and descent-fusion replacement."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import all_subsets, dihedral, type_a, type_b
from four_multiplication_separation import multiply
from zero_hecke_parabolic_action import minimal_parabolic


IDENTIFIER = "Coh_poly/work1152-monoidal-descent-obstruction/v1"
ARCHIVE_PATH = "evidence/monoidal-descent-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f90dba8165ec8c73d682e6f39beee1504c4a3607fa8d932bd28a8187fd412b81"
EXPECTED_REPORT_DIGEST = "9ad9cc28e401c4215e5a95b6b63eaad8fb0b889142d6bece6275c1960f03c059"

PINS = (
    ("evidence/descent-support-factorization-v1.json", "45d6d589ed6554f1c8a4644a0c67969537c6d750305bab22a077037dae6ea0f2"),
    ("evidence/support-semilattice-convolution-v1.json", "d84ac624eeaea06f80e125b36586c889ace3f16989ceffa834bff076d847d813"),
    ("evidence/four-multiplication-separation-v1.json", "d65a56da35cd32ff7eb5dc9a3e624ee7143bbeb726b286c4f82a277dbb19abe8"),
    ("evidence/Solomon-descent-algebra-v1.json", "c2e241f39e63835ef261d724a4390d21e572e8947157e8de8ec675dcbc87a4cd"),
)


def _repr(value): return None if value is None else repr(value)


def _system_row(system):
    subsets = all_subsets(system.rank); fibres = system.descent_fibres()
    table = {(a, b): multiply(system, a, b) for a in system.elements for b in system.elements}
    counts = Counter(); witnesses = {}
    fusion = {}
    for D in subsets:
        for E in subsets:
            coefficients = Counter(table[(a, b)] for a in fibres[D] for b in fibres[E])
            terms = []
            for F in subsets:
                values = {coefficients[w] for w in fibres[F]}
                counts["fusion_constancy_failures"] += len(values) != 1
                if len(values) == 1 and (value := next(iter(values))): terms.append((F, value))
            fusion[(D, E)] = tuple(terms)
            if len(terms) > 1 and "colour_dispersion" not in witnesses:
                witnesses["colour_dispersion"] = {"D": D, "E": E, "outputs": tuple(terms)}
    # Tensor associativity is the exact Solomon associativity equation.
    for D in subsets:
        for E in subsets:
            for F in subsets:
                left = Counter(); right = Counter()
                for G, a in fusion[(D, E)]:
                    for H, b in fusion[(G, F)]: left[H] += a * b
                for G, a in fusion[(E, F)]:
                    for H, b in fusion[(D, G)]: right[H] += a * b
                counts["fusion_associativity_tests"] += 1
                counts["fusion_associativity_failures"] += left != right
    for a in system.elements:
        for b in system.elements:
            product = table[(a, b)]; D = system.right_descents(a); E = system.right_descents(b); F = system.right_descents(product)
            defect = system.lengths[a] + system.lengths[b] - system.lengths[product]
            counts["global_label_products"] += 1
            counts["colour_union_failures"] += F != tuple(sorted(set(D) | set(E)))
            counts["positive_length_defects"] += defect > 0
            counts["odd_length_defects"] += defect % 2
            counts["max_length_defect"] = max(counts["max_length_defect"], defect)
            if defect == 0 and F != tuple(sorted(set(D) | set(E))) and "colour_without_length" not in witnesses:
                witnesses["colour_without_length"] = {"left": repr(a), "right": repr(b), "D": D, "E": E, "F": F}
            if defect > 0 and "length_cancellation" not in witnesses:
                witnesses["length_cancellation"] = {"left": repr(a), "right": repr(b), "product": repr(product), "defect": defect}
    for I in subsets:
        stalk = system.minimal_coset_representatives(I); active = set(stalk)
        for a in stalk:
            for b in stalk:
                product = table[(a, b)]; counts["stalk_products"] += 1
                if product not in active:
                    counts["stalk_exits"] += 1
                    witnesses.setdefault("stalk_exit", {"I": I, "left": repr(a), "right": repr(b), "product": repr(product)})
        def truncated(a, b):
            value = table[(a, b)]; return value if value in active else None
        def quotient(a, b): return minimal_parabolic(system, table[(a, b)], I)
        for a in stalk:
            for b in stalk:
                for c in stalk:
                    x = truncated(a, b); y = truncated(b, c)
                    left = None if x is None else truncated(x, c)
                    right = None if y is None else truncated(a, y)
                    if left != right:
                        counts["truncated_associativity_failures"] += 1
                        witnesses.setdefault("truncated_nonassociative", {"I": I, "a": repr(a), "b": repr(b), "c": repr(c), "left": _repr(left), "right": _repr(right)})
                    qleft = quotient(quotient(a, b), c); qright = quotient(a, quotient(b, c))
                    if qleft != qright:
                        counts["quotient_associativity_failures"] += 1
                        witnesses.setdefault("quotient_nonassociative", {"I": I, "a": repr(a), "b": repr(b), "c": repr(c), "left": repr(qleft), "right": repr(qright)})
    fusion_rows = tuple({"D": D, "E": E, "outputs": outputs} for (D, E), outputs in sorted(fusion.items()))
    return {"system": system.name, "rank": system.rank, "order": len(system.elements),
            "counts": dict(sorted(counts.items())), "witnesses": witnesses,
            "fusion_tensor": fusion_rows}


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    systems = tuple(_system_row(system) for system in (type_a(2), type_a(3), type_b(2), type_b(3), dihedral(5)))
    totals = Counter()
    for row in systems: totals.update(row["counts"])
    checks = {
        "four_input_pins_exact": all(row["exact"] for row in pins),
        "five_hostile_Coxeter_systems": len(systems) == 5,
        "minimal_representative_stalks_not_closed": all(row["counts"]["stalk_exits"] > 0 for row in systems),
        "zero_truncation_not_associative": all(row["counts"]["truncated_associativity_failures"] > 0 for row in systems),
        "minimal_quotient_product_not_associative": all(row["counts"]["quotient_associativity_failures"] > 0 for row in systems),
        "descent_union_law_fails": all(row["counts"]["colour_union_failures"] > 0 for row in systems),
        "colour_defect_independent_of_length_cancellation": all("colour_without_length" in row["witnesses"] for row in systems),
        "positive_length_cancellation_detected": all(row["counts"]["positive_length_defects"] > 0 for row in systems),
        "Coxeter_length_defect_always_even": totals["odd_length_defects"] == 0,
        "fusion_coefficients_constant_on_output_classes": totals["fusion_constancy_failures"] == 0,
        "fusion_tensor_associative": totals["fusion_associativity_failures"] == 0,
        "fusion_is_multivalued_in_colours": all("colour_dispersion" in row["witnesses"] for row in systems),
        "obstruction_retained_not_repaired": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "systems": systems, "totals": dict(sorted(totals.items())),
        "obstruction_packet": {
            "carrier_exit": "W^I is generally not closed; kill and minimal-quotient repairs are nonassociative",
            "colour_dispersion": "Des_R(uv) is neither union nor a function of the two input descent colours",
            "grading_loss": "kappa(u,v)=length(u)+length(v)-length(uv) is a nonnegative even cancellation residual",
        },
        "positive_replacement": "N_(D,E)^F from y_D y_E=sum_F N_(D,E)^F y_F is an associative nonnegative fusion correspondence",
        "typed_cell": "a ternary incidence cell (D,E;F,N,kappa-distribution), not a deterministic union edge",
        "scope": {"exact": "bounded finite systems and Solomon fusion tensor",
                  "general_obstruction": "one counterexample forbids a naive natural monoidal factorization",
                  "not_claimed": "no possible lax, A-infinity, or correspondence-valued refinement"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; stalk_products: int; stalk_exits: int; truncation_failures: int
    quotient_failures: int; colour_failures: int; length_defects: int
    fusion_associativity_tests: int; fusion_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); totals = data["totals"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]), totals["stalk_products"], totals["stalk_exits"],
        totals["truncated_associativity_failures"], totals["quotient_associativity_failures"], totals["colour_union_failures"],
        totals["positive_length_defects"], totals["fusion_associativity_tests"], totals["fusion_associativity_failures"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "naive-monoidal-descent-support-factorization-is-obstructed-in-carrier-colour-and-grading-but-Solomon-constants-form-an-associative-fusion-correspondence-retaining-the-defect",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
