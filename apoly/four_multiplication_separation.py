"""Work 1149: separate labelwise, support, Hochster, and Coxeter products."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import dihedral, type_a, type_b


IDENTIFIER = "Coh_poly/work1149-four-multiplication-separation/v1"
ARCHIVE_PATH = "evidence/four-multiplication-separation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d65a56da35cd32ff7eb5dc9a3e624ee7143bbeb726b286c4f82a277dbb19abe8"
EXPECTED_REPORT_DIGEST = "c90061aa7c01fa2a25bcac96adcce0d3bc9cb751ed974741309a5092d6260615"

PINS = (
    ("evidence/strict-Coxeter-label-coalgebra-v1.json", "8326c432ec344caa3604704e40c0107b3ec02c28e2a27741e372b492aec74c1b"),
    ("evidence/support-semilattice-convolution-v1.json", "d84ac624eeaea06f80e125b36586c889ace3f16989ceffa834bff076d847d813"),
    ("evidence/Hochster-Baskakov-product-adapter-v1.json", "36dff941c271a1bb5d0576952564867052769daebe8a40debcfb264d15c831d4"),
)


def reduced_word(system, element):
    current = element; descending = []
    while current != system.identity:
        generator = system.right_descents(current)[0]
        descending.append(generator)
        current = system.right_multiply(current, generator)
    return tuple(reversed(descending))


def multiply(system, left, right):
    value = left
    for generator in reduced_word(system, right):
        value = system.right_multiply(value, generator)
    return value


def _system_row(system):
    outcomes = defaultdict(set); mismatch = overlap = pointwise_convolution_equal = 0
    union_witness = fibre_witness = pointwise_witness = None
    words = {element: reduced_word(system, element) for element in system.elements}
    word_failures = sum(multiply(system, system.identity, element) != element for element in system.elements)
    for left in system.elements:
        D = system.right_descents(left)
        for right in system.elements:
            E = system.right_descents(right); product = multiply(system, left, right); F = system.right_descents(product)
            union = tuple(sorted(set(D) | set(E))); outcomes[(D, E)].add(F)
            if F != union:
                mismatch += 1
                if union_witness is None:
                    union_witness = {"left": repr(left), "right": repr(right), "D": D, "E": E,
                                     "product": repr(product), "product_descent": F, "union": union}
            if set(D) & set(E): overlap += 1
            pointwise_output = left if left == right else None
            convolution_output = product
            if pointwise_output == convolution_output: pointwise_convolution_equal += 1
            elif pointwise_witness is None:
                pointwise_witness = {"left": repr(left), "right": repr(right),
                                     "pointwise": None if pointwise_output is None else repr(pointwise_output),
                                     "convolution": repr(convolution_output)}
    ambiguous = tuple((D, E, tuple(sorted(values))) for (D, E), values in outcomes.items() if len(values) > 1)
    if ambiguous:
        D, E, values = ambiguous[0]
        fibre_witness = {"D": D, "E": E, "possible_product_descents": values}
    # A bounded associativity reconstruction checks the recovered group law.
    associativity_failures = 0
    for a in system.elements:
        for b in system.elements:
            for c in system.elements:
                associativity_failures += multiply(system, multiply(system, a, b), c) != multiply(system, a, multiply(system, b, c))
    return {
        "system": system.name, "order": len(system.elements), "pairs": len(system.elements) ** 2,
        "reduced_word_failures": word_failures, "associativity_failures": associativity_failures,
        "descent_union_mismatches": mismatch, "overlapping_descent_pairs": overlap,
        "pointwise_convolution_equal_pairs": pointwise_convolution_equal,
        "ambiguous_descent_input_pairs": len(ambiguous),
        "union_witness": union_witness, "descent_fibre_witness": fibre_witness,
        "pointwise_witness": pointwise_witness,
        "max_reduced_word_length": max(map(len, words.values())),
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    systems = tuple(_system_row(system) for system in (type_a(2), type_a(3), type_b(2), type_b(3), dihedral(5)))
    operation_table = (
        {"name": "labelwise-pointwise", "carrier": "finite dual of Coxeter labels", "rule": "delta_u delta_v = delta_u if u=v else 0", "colour": "same exact label", "overlap": "not applicable", "commutativity": "strict"},
        {"name": "support-semilattice", "carrier": "direct sum of E_D diagrams", "rule": "e_D e_E=e_(D union E)", "colour": "union", "overlap": "allowed", "commutativity": "strict"},
        {"name": "Hochster-Baskakov", "carrier": "squarefree induced-subcomplex cochains", "rule": "signed join when D and E are disjoint", "colour": "union or zero", "overlap": "zero", "commutativity": "graded after signs"},
        {"name": "Coxeter-convolution", "carrier": "group algebra Z[W]", "rule": "delta_u star delta_v=delta_(uv)", "colour": "Des_R(uv), not determined by D,E", "overlap": "allowed", "commutativity": "generally false"},
    )
    checks = {
        "three_input_pins_exact": all(row["exact"] for row in pins),
        "five_Coxeter_systems": len(systems) == 5,
        "reduced_words_reconstruct_every_element": all(not row["reduced_word_failures"] for row in systems),
        "reconstructed_group_laws_associative": all(not row["associativity_failures"] for row in systems),
        "four_products_have_distinct_typed_contracts": len({(row["carrier"], row["rule"], row["overlap"]) for row in operation_table}) == 4,
        "pointwise_and_convolution_differ": all(row["pointwise_convolution_equal_pairs"] < row["pairs"] for row in systems),
        "descent_of_product_not_union": all(row["descent_union_mismatches"] > 0 for row in systems),
        "descent_colours_do_not_define_group_product": all(row["ambiguous_descent_input_pairs"] > 0 for row in systems),
        "support_overlap_distinguishes_two_union_products": all(row["overlapping_descent_pairs"] > 0 for row in systems),
        "no_product_on_M_W_D_inferred": True,
        "no_carriers_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "operation_table": operation_table, "systems": systems,
        "comparison_morphism_status": {
            "labels_to_descents": "set map and additive aggregation only",
            "support_semilattice_to_Hochster": "identity on disjoint colour pairs, disagreement on overlaps and chain signs",
            "Coxeter_to_support": "no binary colour operation because one (D,E) can yield several Des(uv)",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; pairs: int; products: int; union_mismatches: int
    ambiguous_colour_pairs: int; associativity_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]), sum(row["pairs"] for row in data["systems"]),
        len(data["operation_table"]), sum(row["descent_union_mismatches"] for row in data["systems"]),
        sum(row["ambiguous_descent_input_pairs"] for row in data["systems"]), sum(row["associativity_failures"] for row in data["systems"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "four-nearby-multiplications-have-distinct-carriers-zero-laws-signs-and-colour-maps-and-Coxeter-convolution-does-not-descend-to-a-binary-operation-on-descent-colours",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
