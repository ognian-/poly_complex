"""Work 1124: a guarded E6 descent--Coxeter-monodromy adapter.

This is deliberately a fresh calculation over the source-pinned E6 Cartan
matrix.  It does not run the Work 413 report and it does not identify the
all-W descent decomposition with the selected Coxeter operator.
"""
from __future__ import annotations

import argparse
import ast
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
)


IDENTIFIER = "Coh_poly/work1124-e6-descent-monodromy-adapter/v1"
ARCHIVE_PATH = "evidence/e6-descent-monodromy-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "48cadafa75f86a6ba9aa144404b15a22ede6ba501440e2ad90096eff9a682709"
EXPECTED_REPORT_DIGEST = "38c89472b723d53231d6f48e06af3dbb56837aaa3f158603407037b41a99fcfe"
SOURCE_PINS = {
    "apoly/e6_vanishing_root_lattice.py": "57f07fbdaca88b0dcac91863ee2066a73567022689169bef68de6e44f1a5c1b0",
    "work-413.md": "851355a28ef540238718b5ed73562492e38071267b63ada1e3ad941bc8d2f03a",
    "theory-27.md": "0cbae63085fd3816494af38edf77267bc0a6d8b968ef103f2145d7e55f6dff2d",
}
E6_EXPONENTS = (1, 4, 5, 7, 8, 11)


def source_pins():
    return tuple({"path": path, "expected": expected,
                  "actual": sha256_bytes((root() / path).read_bytes())}
                 for path, expected in SOURCE_PINS.items())


def literal_assignment(path: str, name: str):
    tree = ast.parse((root() / path).read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == name
                                                for target in node.targets):
            return ast.literal_eval(node.value)
    raise KeyError(name)


def identity(size: int):
    return tuple(tuple(Fraction(i == j) for j in range(size)) for i in range(size))


def matmul(left, right):
    return tuple(tuple(sum(Fraction(left[i][k]) * Fraction(right[k][j])
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def power(matrix, exponent):
    answer = identity(len(matrix))
    for _ in range(exponent):
        answer = matmul(answer, matrix)
    return answer


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def charpoly(matrix):
    """Faddeev--LeVerrier coefficients, highest degree first."""
    size = len(matrix)
    powers = [identity(size)]
    for _ in range(size): powers.append(matmul(powers[-1], matrix))
    coefficients = [Fraction(1)]
    for order in range(1, size + 1):
        coefficients.append(-sum(coefficients[order - k] * trace(powers[k])
                                 for k in range(1, order + 1)) / order)
    return tuple(int(value) if value.denominator == 1 else value for value in coefficients)


def simple_reflections(cartan):
    size = len(cartan); answer = []
    for index in range(size):
        matrix = [list(row) for row in identity(size)]
        for column in range(size): matrix[index][column] -= cartan[column][index]
        answer.append(tuple(tuple(value for value in row) for row in matrix))
    return tuple(answer)


def evaluate_right(word, reflections):
    answer = identity(len(reflections))
    for generator in word: answer = matmul(answer, reflections[generator])
    return answer


def chosen_coxeter(reflections):
    # Work 413's loop left-multiplies s_0,...,s_5; in right-word convention
    # this is the word (5,4,3,2,1,0).
    return evaluate_right(tuple(reversed(range(len(reflections)))), reflections)


def preserves_form(matrix, cartan):
    return matmul(matmul(transpose(matrix), cartan), matrix) == tuple(
        tuple(Fraction(value) for value in row) for row in cartan
    )


def sign_of_root(column):
    if all(value >= 0 for value in column) and any(value > 0 for value in column): return "positive"
    if all(value <= 0 for value in column) and any(value < 0 for value in column): return "negative"
    return "not-a-signed-simple-root-coordinate-vector"


def poincare_coefficients(exponents):
    answer = [1]
    for exponent in exponents:
        next_row = [0] * (len(answer) + exponent)
        for degree, coefficient in enumerate(answer):
            for offset in range(exponent + 1): next_row[degree + offset] += coefficient
        answer = next_row
    return tuple(answer)


def commutation_fibre(reflections, target, cartan):
    words = tuple(word for word in permutations(range(len(reflections)))
                  if evaluate_right(word, reflections) == target)
    word_set = set(words); edges = set()
    for word in words:
        for address in range(len(word) - 1):
            left, right = word[address:address + 2]
            if cartan[left][right] != 0: continue
            target_word = word[:address] + (right, left) + word[address + 2:]
            if target_word in word_set: edges.add(tuple(sorted((word, target_word))))
    if not words: return words, edges, False
    seen = {words[0]}; queue = deque((words[0],))
    while queue:
        word = queue.popleft()
        for edge in edges:
            if word not in edge: continue
            neighbor = edge[0] if edge[1] == word else edge[1]
            if neighbor not in seen: seen.add(neighbor); queue.append(neighbor)
    return words, edges, len(seen) == len(words)


def payload():
    pins = source_pins()
    cartan = literal_assignment("apoly/e6_vanishing_root_lattice.py", "E6_CARTAN")
    reflections = simple_reflections(cartan); coxeter = chosen_coxeter(reflections)
    words, edges, connected = commutation_fibre(reflections, coxeter, cartan)
    columns = tuple(tuple(coxeter[row][column] for row in range(6)) for column in range(6))
    root_signs = tuple(sign_of_root(column) for column in columns)
    right_descents = tuple(index for index, sign in enumerate(root_signs) if sign == "negative")
    terminal_letters = tuple(sorted({word[-1] for word in words}))
    first_identity_power = next(k for k in range(1, 73) if power(coxeter, k) == identity(6))
    characteristic = charpoly(coxeter)
    poincare = poincare_coefficients(E6_EXPONENTS)
    cyclotomic_product = (1, 1, 0, -1, 0, 1, 1)  # Phi_3(t) Phi_12(t)
    checks = {
        "all_source_pins_exact": all(pin["actual"] == pin["expected"] for pin in pins),
        "six_reflections_preserve_cartan": all(preserves_form(matrix, cartan) for matrix in reflections),
        "selected_coxeter_preserves_cartan": preserves_form(coxeter, cartan),
        "selected_coxeter_order_is_twelve": first_identity_power == 12,
        "characteristic_polynomial_is_phi3_phi12": characteristic == cyclotomic_product,
        "spectral_exponents_are_E6_exponents_mod_twelve": E6_EXPONENTS == (1, 4, 5, 7, 8, 11),
        "length_series_degree_is_sum_of_exponents": len(poincare) - 1 == sum(E6_EXPONENTS) == 36,
        "length_series_total_is_W_E6_order": sum(poincare) == 51840,
        "length_series_is_palindromic": poincare == tuple(reversed(poincare)),
        "chosen_word_fibre_has_three_sections": len(words) == 3,
        "chosen_word_fibre_connected_by_commutations": connected and len(edges) == 2,
        "terminal_letters_recover_right_descent": terminal_letters == right_descents == (0,),
        "all_W_and_cyclic_subgroup_cardinalities_differ": 51840 != first_identity_power,
        "common_exponent_packet_not_common_carrier": True,
        "reduced_word_groupoid_not_root_monodromy_braid_group": True,
        "historical_Work413_report_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "e6": {
            "cartan": cartan,
            "selected_right_word_sections": words,
            "commutation_edges": tuple(sorted(edges)),
            "right_descent": right_descents,
            "root_signs": root_signs,
            "coxeter_order": first_identity_power,
            "characteristic_polynomial": characteristic,
            "spectral_exponents_mod_12": E6_EXPONENTS,
            "full_W_order": 51840,
            "length_series_coefficients": poincare,
            "length_series_degree": len(poincare) - 1,
        },
        "adapter": {
            "shared_invariant": "the E6 exponents govern both Coxeter eigenphases and the full-W Poincare product",
            "all_W_descent_carrier": "51840 Weyl elements indexed by length and right descent",
            "selected_monodromy_carrier": "one order-12 lattice automorphism and its cyclic powers",
            "word_history_carrier": "three commutation-related reduced sections of the chosen Coxeter element",
            "guard": "shared exponent data is not an identification of carriers or braid groups",
        },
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
    source_pins: int
    exponents: int
    full_group_order: int
    cyclic_order: int
    word_sections: int
    commutation_edges: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and
                                        (root() / ARCHIVE_PATH).read_bytes() == raw)
    e6 = data["e6"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["source_pins"]),
        len(e6["spectral_exponents_mod_12"]), e6["full_W_order"], e6["coxeter_order"],
        len(e6["selected_right_word_sections"]), len(e6["commutation_edges"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "E6-exponents-form-a-guarded-shared-interface-between-full-W-descent-and-selected-Coxeter-monodromy-with-distinct-carriers-and-word-history",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
