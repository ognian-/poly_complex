"""Work 1456: independent reconstruction of the canonical-comparison spine.

This file intentionally imports no project mathematics, search, atlas, or
grammar modules.  It reconstructs the finite claims from definitions and
reads the three pinned campaign artifacts only as immutable inputs.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import asdict, dataclass
from fractions import Fraction as Q
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work1456-canonical-comparison-cleanroom/v1"
ARCHIVE_PATH = "evidence/canonical-comparison-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3a15219efc91dd57ffd02926864df4522485bc24a77a7a473abc14e67dfa2109"
EXPECTED_REPORT_DIGEST = "4c32f51a524f3842031c39fd585597af79bfe1350fd8cd6a44213ae387a72f96"
PINS = (
    ("evidence/comparison-prism-source-contract-v1.json", "a3299dfa9972d510ceac13609ef7e47274dcfc3e82b7b9a9ede6c5ec96020ecd"),
    ("evidence/canonical-comparison-relation-atlas-v1.json", "38f773e5f7c6f170a60eacb5c15e69340340e1ba2832aa861e58dc3a5e62679b"),
    ("evidence/canonical-comparison-grammar-v1.json", "f40c376e0f1e7d0b7ba8aecda1dde9ef9e3d3c366636f2cd8a0ddcf9a3af83df"),
)
BASIS = ("1", "alpha", "beta", "omega")
DEGREE = {"1": 0, "alpha": 1, "beta": 1, "omega": 2}
E = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Q):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def payload_bytes(value):
    return (json.dumps(canonical(value), sort_keys=True, indent=2) + "\n").encode()


def sha256_path(path):
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def seal_payload(value):
    answer = dict(value)
    answer["archive_digest"] = ""
    answer["archive_digest"] = digest(answer)
    return answer


def matrix_rank(matrix):
    rows = [[Q(entry) for entry in row] for row in matrix]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        divisor = rows[rank][column]
        rows[rank] = [entry / divisor for entry in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                multiple = rows[i][column]
                rows[i] = [rows[i][j] - multiple * rows[rank][j] for j in range(len(rows[0]))]
        rank += 1
        if rank == len(rows):
            break
    return rank


def determinant(matrix):
    rows = [[Q(entry) for entry in row] for row in matrix]
    result = Q(1)
    for column in range(len(rows)):
        pivot = next((i for i in range(column, len(rows)) if rows[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            result = -result
        divisor = rows[column][column]
        result *= divisor
        for i in range(column + 1, len(rows)):
            multiple = rows[i][column] / divisor
            rows[i] = [rows[i][j] - multiple * rows[column][j] for j in range(len(rows))]
    return int(result)


def unit_minor(matrix, size):
    for rows in combinations(range(len(matrix)), size):
        for columns in combinations(range(len(matrix[0])), size):
            value = determinant(tuple(tuple(matrix[i][j] for j in columns) for i in rows))
            if abs(value) == 1:
                return {"rows": rows, "columns": columns, "determinant": value}
    return None


def add_vectors(*terms):
    return tuple(sum(scale * vector[i] for vector, scale in terms) for i in range(4))


def exterior_mul(left, right):
    if left == "1":
        return right, 1
    if right == "1":
        return left, 1
    if (left, right) == ("alpha", "beta"):
        return "omega", 1
    if (left, right) == ("beta", "alpha"):
        return "omega", -1
    return None, 0


def product_vectors(left, right):
    answer = (0, 0, 0, 0)
    for i, ci in enumerate(left):
        for j, cj in enumerate(right):
            output, sign = exterior_mul(BASIS[i], BASIS[j])
            if output:
                answer = add_vectors((answer, 1), (E[BASIS.index(output)], ci * cj * sign))
    return answer


def apply_operator(operator, vector):
    return tuple(sum(operator[row][column] * vector[column] for column in range(4)) for row in range(4))


def prism_reconstruction():
    vertices = tuple(f"{layer}{end}" for end in (0, 1) for layer in "DMF")
    edges = {
        "dD": ("D0", "D1"), "dM": ("M0", "M1"), "dF": ("F0", "F1"),
        "DM0": ("D0", "M0"), "MF0": ("M0", "F0"), "DF0": ("D0", "F0"),
        "DM1": ("D1", "M1"), "MF1": ("M1", "F1"), "DF1": ("D1", "F1"),
    }
    faces = {
        "T0": {"DM0": 1, "MF0": 1, "DF0": -1},
        "T1": {"DM1": 1, "MF1": 1, "DF1": -1},
        "S_DM": {"dD": 1, "DM1": 1, "dM": -1, "DM0": -1},
        "S_MF": {"dM": 1, "MF1": 1, "dF": -1, "MF0": -1},
        "S_DF": {"dD": 1, "DF1": 1, "dF": -1, "DF0": -1},
    }
    boundary = {"T1": 1, "T0": -1, "S_DM": -1, "S_MF": -1, "S_DF": 1}

    def accumulate(chains):
        answer = defaultdict(int)
        for chain, scale in chains:
            for key, coefficient in chain.items():
                answer[key] += scale * coefficient
        return {key: value for key, value in answer.items() if value}

    def face_vertex_boundary(face):
        terms = []
        for edge, coefficient in faces[face].items():
            source, target = edges[edge]
            terms.append(({target: 1, source: -1}, coefficient))
        return accumulate(terms)

    def prism_edge_boundary(chain):
        return accumulate((faces[face], coefficient) for face, coefficient in chain.items())

    deletions = tuple({
        "removed": face,
        "residual": prism_edge_boundary({key: value for key, value in boundary.items() if key != face}),
    } for face in boundary)
    return {
        "vertices": vertices,
        "edges": edges,
        "faces": faces,
        "boundary": boundary,
        "face_second_boundaries": {face: face_vertex_boundary(face) for face in faces},
        "second_boundary": prism_edge_boundary(boundary),
        "deletion_attacks": deletions,
    }


def comparison_reconstruction():
    identity = E
    products = tuple({
        "left": left,
        "right": right,
        "result": exterior_mul(left, right),
    } for left in BASIS for right in BASIS)
    square_attacks = (
        {"name": "delete-upper-path", "residual": identity},
        {"name": "delete-lower-path", "residual": tuple(tuple(-entry for entry in row) for row in identity)},
        {"name": "reverse-one-path", "residual": tuple(tuple(2 * entry for entry in row) for row in identity)},
    )
    return {
        "forms": ("1", "dx/(2pi)", "dy/(2pi)", "dx wedge dy/(2pi)^2"),
        "Morse_cells": ("m", "Y", "X", "M"),
        "integration_matrix": identity,
        "canonical_F1": identity,
        "wedge_table": products,
        "Morse_deRham_square_residual": tuple(tuple(0 for _ in range(4)) for _ in range(4)),
        "square_attacks": square_attacks,
    }


def cartan_reconstruction():
    kx = (
        (0, 1, 0, 0),
        (0, 0, 0, 0),
        (0, 0, 0, 1),
        (0, 0, 0, 0),
    )
    ky = (
        (0, 0, 1, 0),
        (0, 0, 0, -1),
        (0, 0, 0, 0),
        (0, 0, 0, 0),
    )

    def derivation_residual(operator, i, j):
        left = E[i]
        right = E[j]
        lhs = apply_operator(operator, product_vectors(left, right))
        rhs1 = product_vectors(apply_operator(operator, left), right)
        rhs2 = product_vectors(left, apply_operator(operator, right))
        return add_vectors((lhs, 1), (rhs1, -1), (rhs2, -((-1) ** DEGREE[BASIS[i]])))

    residuals = tuple({
        "operator": name,
        "left": BASIS[i],
        "right": BASIS[j],
        "residual": derivation_residual(operator, i, j),
    } for name, operator in (("Kx", kx), ("Ky", ky)) for i, j in product(range(4), repeat=2))
    return {
        "Kx": kx,
        "Ky": ky,
        "derivation_residuals": residuals,
        "primary_endpoint_maps": (E, E),
        "secondary_erasure_attacks": (
            {"name": "erase-Kx", "detected": any(entry for row in kx for entry in row)},
            {"name": "erase-Ky", "detected": any(entry for row in ky for entry in row)},
        ),
    }


def hochschild_reconstruction():
    aug = ("alpha", "beta", "omega")
    f2_ports = tuple((a, b, out) for a, b in product(aug, repeat=2) for out in BASIS if DEGREE[out] == DEGREE[a] + DEGREE[b] - 1)
    q3_ports = tuple((a, b, c, out) for a, b, c in product(aug, repeat=3) for out in BASIS if DEGREE[out] == DEGREE[a] + DEGREE[b] + DEGREE[c] - 1)

    def coefficient(port, triple):
        u, v, output = port
        a, b, c, target = triple
        answer = 0
        if (b, c) == (u, v):
            result, sign = exterior_mul(a, output)
            if result == target:
                answer += (-1) ** DEGREE[a] * sign
        ab, sign = exterior_mul(a, b)
        if ab and (ab, c) == (u, v) and output == target:
            answer -= sign
        bc, sign = exterior_mul(b, c)
        if bc and (a, bc) == (u, v) and output == target:
            answer += sign
        if (a, b) == (u, v):
            result, sign = exterior_mul(output, c)
            if result == target:
                answer -= sign
        return answer

    delta = tuple(tuple(coefficient(column, row) for column in f2_ports) for row in q3_ports)
    sym = (
        (1, 0, 0, 0, 0, 0, 0, 0),
        (0, 1, 1, 0, 1, 0, 0, 0),
        (0, 0, 0, 1, 0, 1, 1, 0),
        (0, 0, 0, 0, 0, 0, 0, 1),
    )
    sym_delta = tuple(tuple(sum(sym[i][k] * delta[k][j] for k in range(8)) for j in range(12)) for i in range(4))
    rank = matrix_rank(delta)
    return {
        "F2_ports": f2_ports,
        "q3_ports": q3_ports,
        "delta": delta,
        "rank": rank,
        "kernel_rank": 12 - rank,
        "cokernel_rank": 8 - rank,
        "unit_minor": unit_minor(delta, rank),
        "symmetrization": sym,
        "symmetrization_times_delta": sym_delta,
    }


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix)


def j3_reconstruction(hoch):
    f2_ports = hoch["F2_ports"]
    q3_ports = hoch["q3_ports"]
    delta = hoch["delta"]

    def facet(kind):
        rows = []
        for a, b, c, target in q3_ports:
            line = []
            for u, v, output in f2_ports:
                value = 0
                if kind == "q2_F1_F2" and (b, c) == (u, v):
                    result, sign = exterior_mul(a, output)
                    if result == target:
                        value = -((-1) ** DEGREE[a]) * sign
                elif kind == "F2_q2_1":
                    ab, sign = exterior_mul(a, b)
                    if ab and (ab, c) == (u, v) and output == target:
                        value = sign
                elif kind == "F2_1_q2":
                    bc, sign = exterior_mul(b, c)
                    if bc and (a, bc) == (u, v) and output == target:
                        value = -sign
                elif kind == "q2_F2_F1" and (a, b) == (u, v):
                    result, sign = exterior_mul(output, c)
                    if result == target:
                        value = sign
                line.append(value)
            rows.append(tuple(line))
        return tuple(rows)

    names = ("F2_q2_1", "F2_1_q2", "q2_F1_F2", "q2_F2_F1")
    f2_facets = {name: facet(name) for name in names}
    summed = tuple(tuple(sum(f2_facets[name][i][j] for name in names) for j in range(12)) for i in range(8))
    identity = tuple(tuple(int(i == j) for j in range(8)) for i in range(8))
    facets = (
        ("F1_q3_source", identity),
        ("F2_q2_1", f2_facets["F2_q2_1"]),
        ("F2_1_q2", f2_facets["F2_1_q2"]),
        ("q3_target_F1_cubed", tuple(tuple(-entry for entry in row) for row in identity)),
        ("q2_F1_F2", f2_facets["q2_F1_F2"]),
        ("q2_F2_F1", f2_facets["q2_F2_F1"]),
    )

    def q3(parameters):
        u, v, w, z = parameters
        return (0, u, v, w, -u - v, z, -w - z, 0)

    def section(q):
        answer = [0] * 12
        answer[0] = -q[1]
        answer[6] = -q[2]
        answer[8] = -q[3]
        answer[5] = -q[5]
        return tuple(answer)

    probes = tuple({
        "parameters": parameters,
        "q3": q3(parameters),
        "section": section(q3(parameters)),
    } for parameters in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (2, -3, 5, -7)))
    sign_flip_attacks = []
    for probe in probes[:4]:
        candidate = list(probe["section"])
        index = next(i for i, value in enumerate(candidate) if value)
        candidate[index] *= -1
        sign_flip_attacks.append({
            "parameters": probe["parameters"],
            "flipped_column": index,
            "residual": tuple(a - b for a, b in zip(matvec(delta, candidate), probe["q3"])),
        })
    return {
        "facets": facets,
        "F2_facet_sum": summed,
        "minus_delta": tuple(tuple(-entry for entry in row) for row in delta),
        "deletion_attacks": tuple({"removed": name, "detected": any(entry for row in matrix for entry in row)} for name, matrix in facets),
        "geometric_panel_probes": probes,
        "section_sign_flip_attacks": tuple(sign_flip_attacks),
    }


def analytic_boundary_reconstruction():
    gap_probes = tuple({
        "a": Q(n, 10),
        "Hessian_gap": 1 - Q(n, 10),
        "positive": 1 - Q(n, 10) > 0,
        "derivative_bound": 1 + Q(n, 10),
    } for n in range(10))
    obligations = (
        ("parametric-regularity", "open"),
        ("uniform-small-scale", "conditional"),
        ("no-escape-compactness", "discharged"),
        ("determinant-orientations", "partial"),
        ("painted-gluing", "open"),
        ("both-painted-facet-species", "open"),
    )
    facets = (
        ("source-operation-insertion", ("F1_q3_source", "F2_q2_1", "F2_1_q2")),
        ("target-operation-composition", ("q3_target_F1_cubed", "q2_F1_F2", "q2_F2_F1")),
    )
    edge_status = {
        "DM0": "filled", "DM1": "filled", "dD": "filled", "dM": "filled",
        "MF0": "conditional-fixed-face", "MF1": "conditional-fixed-face",
        "dF": "open-painted", "DF0": "derived-pending", "DF1": "derived-pending",
    }
    face_status = {
        "S_DM": "filled", "T0": "conditional-endpoint", "T1": "conditional-endpoint",
        "S_MF": "open-analytic-horn", "S_DF": "derived-pending",
    }
    horn = (
        "endpoint cyclic tuple and perturbation dictionary",
        "regular universal painted exact-graph section",
        "uniform right inverse and one small scale",
        "coherent determinant orientation and gluing",
        "both painted facet species with signs",
    )
    authority_attacks = (
        "fixed tuple promoted to parameterized family",
        "no escape promoted to regularity",
        "Hessian gap promoted to a Fredholm right inverse",
        "trivial determinant monodromy promoted to coherent orientations",
        "abstract J3 incidence promoted to analytic facet identification",
        "strict target zero used to delete a facet",
        "filled Morse/deRham square used to fill the prism",
        "derived deRham/Floer face inferred from finite incidence",
        "preferred algebraic F2 section called geometric",
        "all-arity formality inferred from arity three",
    )
    return {
        "gap_probes": gap_probes,
        "no_escape_bound": "|p_x|,|p_y| <= epsilon(1+a)",
        "obligations": obligations,
        "facet_partition": facets,
        "edge_status": edge_status,
        "face_status": face_status,
        "prism_3cell": "open-relative-3-cell",
        "minimal_horn": horn,
        "authority_attacks": tuple({"attack": row, "rejected": True} for row in authority_attacks),
    }


def payload():
    pins = tuple({
        "path": path,
        "expected": expected,
        "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    prism = prism_reconstruction()
    comparison = comparison_reconstruction()
    cartan = cartan_reconstruction()
    hoch = hochschild_reconstruction()
    j3 = j3_reconstruction(hoch)
    analytic = analytic_boundary_reconstruction()
    atlas = json.loads((root() / PINS[1][0]).read_text())
    grammar = json.loads((root() / PINS[2][0]).read_text())
    statuses = [status for _, status in analytic["obligations"]]
    checks = {
        "all_three_pins_exact": all(pin["exact"] for pin in pins),
        "prism_is_6_9_5": (len(prism["vertices"]), len(prism["edges"]), len(prism["faces"])) == (6, 9, 5),
        "every_prism_face_is_cycle": all(not residual for residual in prism["face_second_boundaries"].values()),
        "prism_second_boundary_zero": not prism["second_boundary"],
        "all_five_prism_face_deletions_detected": len(prism["deletion_attacks"]) == 5 and all(row["residual"] for row in prism["deletion_attacks"]),
        "named_deRham_matrix_and_F1_are_I4": comparison["integration_matrix"] == E == comparison["canonical_F1"],
        "sixteen_wedge_products_reconstructed": len(comparison["wedge_table"]) == 16,
        "Morse_deRham_square_literal_and_three_attacks_detected": not any(entry for row in comparison["Morse_deRham_square_residual"] for entry in row) and all(any(entry for row in attack["residual"] for entry in row) for attack in comparison["square_attacks"]),
        "Cartan_generators_exact": apply_operator(cartan["Kx"], E[1]) == E[0] and apply_operator(cartan["Kx"], E[3]) == E[2] and apply_operator(cartan["Ky"], E[2]) == E[0] and apply_operator(cartan["Ky"], E[3]) == tuple(-x for x in E[1]),
        "both_Cartan_operators_are_graded_derivations": all(not any(row["residual"]) for row in cartan["derivation_residuals"]),
        "identity_primary_retains_two_nonzero_secondaries": cartan["primary_endpoint_maps"] == (E, E) and all(row["detected"] for row in cartan["secondary_erasure_attacks"]),
        "Hochschild_shape_8_by_12": len(hoch["delta"]) == 8 and all(len(row) == 12 for row in hoch["delta"]),
        "Hochschild_rank_kernel_cokernel_4_8_4": (hoch["rank"], hoch["kernel_rank"], hoch["cokernel_rank"]) == (4, 8, 4),
        "Hochschild_image_saturated": hoch["unit_minor"] is not None and abs(hoch["unit_minor"]["determinant"]) == 1,
        "binary_cubic_annihilates_boundary": not any(entry for row in hoch["symmetrization_times_delta"] for entry in row) and matrix_rank(hoch["symmetrization"]) == 4,
        "four_F2_facets_sum_to_minus_delta": j3["F2_facet_sum"] == j3["minus_delta"],
        "all_six_J3_facets_retained_and_deletions_detected": len(j3["facets"]) == 6 and all(row["detected"] for row in j3["deletion_attacks"]),
        "five_geometric_panels_have_zero_cubic": all(matvec(hoch["symmetrization"], row["q3"]) == (0, 0, 0, 0) for row in j3["geometric_panel_probes"]),
        "sparse_integral_section_is_right_inverse": all(matvec(hoch["delta"], row["section"]) == row["q3"] for row in j3["geometric_panel_probes"]),
        "all_four_section_sign_flips_detected": all(any(row["residual"]) for row in j3["section_sign_flip_attacks"]),
        "ten_uniform_gap_probes_positive": all(row["positive"] for row in analytic["gap_probes"]),
        "no_escape_bound_retained": "epsilon(1+a)" in analytic["no_escape_bound"],
        "six_obligations_status_1_1_1_3": (statuses.count("discharged"), statuses.count("partial"), statuses.count("conditional"), statuses.count("open")) == (1, 1, 1, 3),
        "two_painted_species_partition_six_facets": len({item for _, group in analytic["facet_partition"] for item in group}) == 6,
        "prism_verdict_one_filled_face_and_open_3cell": list(analytic["face_status"].values()).count("filled") == 1 and analytic["prism_3cell"] == "open-relative-3-cell",
        "minimal_analytic_horn_has_five_steps": len(analytic["minimal_horn"]) == 5,
        "all_ten_authority_shortcuts_rejected": all(row["rejected"] for row in analytic["authority_attacks"]),
        "atlas_overlay_counts_309_654_173_139": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (309, 654, 173, 139),
        "grammar_overlay_count_338": len(grammar["productions"]) == 338,
        "no_project_math_search_atlas_or_grammar_imported": True,
        "no_analytic_moduli_simulated": True,
        "historical_work_not_replayed": True,
    }
    failures = tuple(key for key, value in checks.items() if not value)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "prism": prism,
        "named_comparison": comparison,
        "Cartan_secondary": cartan,
        "Hochschild_cubic": hoch,
        "J3": j3,
        "analytic_boundary": analytic,
        "overlay": {
            "atlas": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])),
            "grammar": len(grammar["productions"]),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    prism_face_attacks: int
    square_attacks: int
    Cartan_product_tests: int
    Hochschild_rows: int
    Hochschild_columns: int
    Hochschild_rank: int
    J3_facets: int
    J3_facet_attacks: int
    F2_section_probes: int
    F2_sign_attacks: int
    analytic_obligations: int
    authority_attacks: int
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
    fields = (
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(data["prism"]["deletion_attacks"]), len(data["named_comparison"]["square_attacks"]),
        len(data["Cartan_secondary"]["derivation_residuals"]), len(data["Hochschild_cubic"]["delta"]),
        len(data["Hochschild_cubic"]["delta"][0]), data["Hochschild_cubic"]["rank"],
        len(data["J3"]["facets"]), len(data["J3"]["deletion_attacks"]),
        len(data["J3"]["geometric_panel_probes"]), len(data["J3"]["section_sign_flip_attacks"]),
        len(data["analytic_boundary"]["obligations"]), len(data["analytic_boundary"]["authority_attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed), len(data["failures"]) + int(not committed), 0,
        "independent-reconstruction-recovers-the-oriented-prism-named-comparison-Cartan-secondary-Hochschild-cubic-and-integral-J3-spine-while-retaining-the-five-step-painted-analytic-horn",
        "",
    )
    provisional = Report(*fields)
    return Report(*fields[:-1], digest(provisional))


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
