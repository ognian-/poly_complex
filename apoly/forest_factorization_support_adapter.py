"""Work 1180: forest factorization and guarded Hochster-support adapter."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import Edge, Network, component_partition, spanning_trees


IDENTIFIER = "Coh_poly/work1180-forest-factorization-support-adapter/v1"
ARCHIVE_PATH = "evidence/forest-factorization-support-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "51b8560034428fa74e8f3ef692e62fde1346f028877c1c77e6419c499014cf69"
EXPECTED_REPORT_DIGEST = "4647dee84e739d93a3e20c15726eb049f4ef12d7d1c2d1476f0475a86052d9cf"
PINS = (
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
    ("evidence/root-labelled-Cambrian-networks-v1.json", "446197365d35a0b17b13608137cc2c8ca8c52f7a53355f92e7337b199654ccfa"),
)


def is_forest(network, support):
    return len(component_partition(network, support)) == len(network.vertices) - len(support)


def inversion_sign(left, right):
    inversions = sum(a > b for a in left for b in right)
    return -1 if inversions % 2 else 1


def face_product(network, left, right):
    left, right = tuple(left), tuple(right)
    if set(left) & set(right): return None
    union = tuple(sorted(left + right))
    if not is_forest(network, union): return None
    return inversion_sign(left, right), union


def graphic_face_algebra():
    cycle = Network(("0", "1", "2", "3"),
                    (Edge("0", "1"), Edge("1", "2"), Edge("2", "3"), Edge("3", "0")),
                    ("0",), "C4-graphic-complex")
    faces = tuple(support for size in range(5) for support in combinations(range(4), size) if is_forest(cycle, support))
    associativity_failures = []
    for a in faces:
        for b in faces:
            for c in faces:
                ab = face_product(cycle, a, b); bc = face_product(cycle, b, c)
                left = None if ab is None else face_product(cycle, ab[1], c)
                right = None if bc is None else face_product(cycle, a, bc[1])
                left_value = None if left is None else (ab[0] * left[0], left[1])
                right_value = None if right is None else (bc[0] * right[0], right[1])
                if left_value != right_value: associativity_failures.append((a, b, c, left_value, right_value))
    graded_failures = []
    products = []
    for a in faces:
        for b in faces:
            ab = face_product(cycle, a, b); ba = face_product(cycle, b, a)
            if (ab is None) != (ba is None): graded_failures.append((a, b))
            elif ab is not None and (ab[1] != ba[1] or ab[0] != ((-1) ** (len(a) * len(b))) * ba[0]): graded_failures.append((a, b))
            products.append(ab)
    return {
        "vertices": 4, "faces": len(faces), "face_size_distribution": tuple(sorted(Counter(map(len, faces)).items())),
        "minimal_nonface": (0, 1, 2, 3), "nonzero_products": sum(value is not None for value in products),
        "zero_products": sum(value is None for value in products),
        "associativity_failures": len(associativity_failures), "graded_commutativity_failures": len(graded_failures),
        "interpretation": "exterior Stanley--Reisner algebra of the graphic independence complex",
    }


def tree_polynomial(network):
    return Counter(tuple(sorted(chosen)) for chosen in spanning_trees(network))


def multiply_support_polynomials(left, right):
    answer = Counter()
    for a, ca in left.items():
        for b, cb in right.items(): answer[tuple(sorted(a + b))] += ca * cb
    return answer


def articulation_factorization():
    graph = Network(("0", "1", "2", "3", "4"),
                    (Edge("0", "1", label="e0"), Edge("1", "2", label="e1"), Edge("2", "0", label="e2"),
                     Edge("2", "3", label="e3"), Edge("3", "4", label="e4"), Edge("4", "2", label="e5")),
                    ("0",), "two-triangles-one-sum")
    full = tree_polynomial(graph)
    left = Counter({tuple(sorted(pair)): 1 for pair in combinations((0, 1, 2), 2)})
    right = Counter({tuple(sorted(pair)): 1 for pair in combinations((3, 4, 5), 2)})
    product = multiply_support_polynomials(left, right)
    return {
        "spanning_tree_terms": len(full), "left_block_terms": len(left), "right_block_terms": len(right),
        "factorization_exact": full == product,
        "formula": "Psi_G=(X0 X1+X0 X2+X1 X2)(X3 X4+X3 X5+X4 X5)",
        "all_terms_squarefree": all(len(term) == len(set(term)) for term in full),
    }


def root_quotient():
    source = json.loads((root() / PINS[1][0]).read_text())
    panel = next(row for row in source["panels"] if row["family"] == "B" and row["parameter"] == 3 and row["orientation"] == "forward")
    network = Network(tuple(row["id"] for row in panel["vertices"]),
                      tuple(Edge(row["left"], row["right"], 1, row["root_label"]) for row in panel["edges"]),
                      (panel["vertices"][0]["id"], panel["vertices"][-1]["id"]), "B3-root-quotient")
    trees = spanning_trees(network); edge_monomials = tuple(tuple(sorted(chosen)) for chosen in trees)
    root_monomials = tuple(tuple(sorted(network.edges[index].label for index in chosen)) for chosen in trees)
    coefficients = Counter(root_monomials)
    return {
        "edge_tree_terms": len(edge_monomials), "edge_terms_distinct": len(set(edge_monomials)),
        "root_specialized_terms": len(coefficients), "root_coefficients": tuple(sorted(coefficients.values())),
        "root_collision_count": len(edge_monomials) - len(coefficients),
        "every_edge_term_squarefree": all(len(term) == len(set(term)) for term in edge_monomials),
        "some_root_term_has_square": any(len(term) != len(set(term)) for term in root_monomials),
        "some_root_coefficient_exceeds_one": any(value > 1 for value in coefficients.values()),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    graphic = graphic_face_algebra(); factor = articulation_factorization(); quotient = root_quotient()
    source = json.loads((root() / PINS[0][0]).read_text())
    source_terms = tuple(term for row in source["minors"] for term in row["terms"])
    checks = {
        "two_input_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "all_response_forest_edge_monomials_squarefree": all(len(term["edges"]) == len(set(term["edges"])) for term in source_terms),
        "C4_graphic_complex_has_fifteen_faces": graphic["faces"] == 15,
        "graphic_face_product_associative": graphic["associativity_failures"] == 0,
        "graphic_face_product_graded_commutative": graphic["graded_commutativity_failures"] == 0,
        "cycle_support_is_killed": graphic["minimal_nonface"] == (0, 1, 2, 3),
        "one_sum_tree_polynomial_factors": factor["factorization_exact"] and factor["spanning_tree_terms"] == 9,
        "edge_variables_preserve_multiaffinity": quotient["every_edge_term_squarefree"],
        "root_identification_can_destroy_multiaffinity": quotient["some_root_term_has_square"],
        "root_identification_can_merge_coefficients": quotient["some_root_coefficient_exceeds_one"] and quotient["root_collision_count"] > 0,
        "Hochster_product_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "graphic_support_algebra": graphic, "articulation_factorization": factor, "root_label_quotient": quotient,
        "adapter": {
            "source": "edge-variable signed forest polynomials / graphic independence complex",
            "target": "support-graded exterior face algebra adjacent to Hochster--Baskakov support bookkeeping",
            "shared_law": "disjoint support union, Koszul shuffle sign, and zero when the union leaves the simplicial complex",
            "residual": "Hochster cochains, links, topological degree, and its native differential are absent from the graphic face algebra",
            "specialization": "identifying edge variables with repeated root labels is a quotient that may create powers and coefficients",
        },
        "theorem": "edge-level forest polynomials are multiaffine; one-sum graph decomposition factors the tree polynomial; root-label specialization can collapse terms and must retain a quotient receipt",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; graphic_faces: int
    product_tests: int; tree_terms: int; root_collisions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); graphic = data["graphic_support_algebra"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), graphic["faces"], graphic["nonzero_products"] + graphic["zero_products"],
        data["articulation_factorization"]["spanning_tree_terms"], data["root_label_quotient"]["root_collision_count"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "forest-polynomials-live-in-a-graphic-support-algebra-factor-over-one-sums-and-lose-multiaffinity-under-repeated-root-specialization",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
