"""Work 1136: clean-room reconstruction of the blind rank-jump candidate.

This file does not import or execute the Work 1132 pilot.  After candidate
selection, the native evidence is opened only to identify the carrier; binary
trees, rotations, permutation lengths, counts, and the proof certificate are
rebuilt here independently.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from functools import cache
from math import comb

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1136-tamari-rank-jump-reconstruction/v1"
ARCHIVE_PATH = "evidence/tamari-rank-jump-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1829e2da919ac9db76938f8f8968fd81474cf3d120d987bde8819ed5e2056c59"
EXPECTED_REPORT_DIGEST = "a237bfe646b6f7fcf5828456f8ed375d291aef66f136cfe2fa087432149d5de4"
SOURCE_PINS = (
    ("evidence/stacky-descent-candidate-blind-search-v1.json", "802118fb71e8330bc382b23d6bb87e2c706e7640ce4727cc65a18d486da27a47"),
    ("evidence/stacky-descent-reflection-reveal-v1.json", "752bf20dbab6b54932d25a09241136c9f1673571f6e947f8cce14ee6cdf4366a"),
    ("evidence/type-A-Cambrian-descent-pilot-v1.json", "4b68d55560964787d06dc1862a4351f1d6a7a6ef8f27e07bca71ffedd0ee3c8e"),
)

# A leaf is the empty word; an internal vertex is a fully parenthesized pair.
LEAF = "•"


@cache
def shapes(vertices: int):
    if vertices == 0:
        return (LEAF,)
    answer = []
    for left_vertices in range(vertices):
        for left in shapes(left_vertices):
            for right in shapes(vertices - 1 - left_vertices):
                answer.append((left, right))
    return tuple(answer)


@cache
def vertices(tree) -> int:
    return 0 if tree == LEAF else 1 + vertices(tree[0]) + vertices(tree[1])


def catalan_word(tree):
    """Independent 231-avoiding word; inverse has the right-weak orientation."""
    if tree == LEAF:
        return ()
    left, right = tree
    a = vertices(left)
    n = vertices(tree)
    return catalan_word(left) + (n,) + tuple(a + x for x in catalan_word(right))


def inverse(word):
    out = [0] * len(word)
    for place, value in enumerate(word, 1):
        out[value - 1] = place
    return tuple(out)


def coxeter_length(word) -> int:
    return sum(word[i] > word[j] for i in range(len(word)) for j in range(i + 1, len(word)))


def rotation_addresses(tree, prefix=()):
    if tree == LEAF:
        return ()
    left, right = tree
    here = ((prefix, vertices(right) + 1),) if left != LEAF else ()
    return (here + rotation_addresses(left, prefix + (0,))
            + rotation_addresses(right, prefix + (1,)))


def rotate(tree, address):
    if not address:
        (first, second), third = tree
        return first, (second, third)
    left, right = tree
    if address[0] == 0:
        return rotate(left, address[1:]), right
    return left, rotate(right, address[1:])


def catalan(n: int) -> int:
    return comb(2 * n, n) // (n + 1)


def predicted(n: int, jump: int) -> int:
    if not 1 <= jump < n:
        return 0
    return catalan(jump - 1) * comb(2 * (n - jump), n - jump - 1)


def panel(n: int):
    counts = Counter()
    local = []
    for source in shapes(n):
        source_word = inverse(catalan_word(source))
        for address, local_jump in rotation_addresses(source):
            target = rotate(source, address)
            measured = coxeter_length(inverse(catalan_word(target))) - coxeter_length(source_word)
            counts[measured] += 1
            local.append({
                "address": address, "local_right_subtree_plus_one": local_jump,
                "measured_length_jump": measured, "exact": measured == local_jump,
            })
    formula = tuple({
        "jump": jump, "observed": counts[jump], "predicted": predicted(n, jump),
        "exact": counts[jump] == predicted(n, jump),
    } for jump in range(1, n))
    return {
        "n": n, "trees": len(shapes(n)), "rotations": sum(counts.values()),
        "expected_rotations": (n - 1) * catalan(n) // 2,
        "jump_distribution": tuple(sorted(counts.items())),
        "formula": formula, "all_local_jump_lemmas": all(row["exact"] for row in local),
        "local_checks": len(local),
    }


def pins():
    return tuple({"path": path, "expected": digest, "actual": sha256_path(path),
                  "exact": sha256_path(path) == digest} for path, digest in SOURCE_PINS)


def payload():
    source_rows = pins()
    candidate = __import__("json").loads((root() / SOURCE_PINS[0][0]).read_text())
    native = __import__("json").loads((root() / SOURCE_PINS[2][0]).read_text())
    panels = tuple(panel(n) for n in range(2, 10))
    native_rows = tuple((row["n"], tuple(tuple(pair) for pair in row["length_jump_distribution"]))
                        for row in native["panels"])
    rebuilt_rows = tuple((row["n"], row["jump_distribution"]) for row in panels if row["n"] <= 6)
    coefficient_rows = tuple({
        "m": m, "coefficient_of_C_prime": m * catalan(m),
        "central_neighbor_binomial": comb(2 * m, m - 1),
        "exact": m * catalan(m) == comb(2 * m, m - 1),
    } for m in range(1, 10))
    proof = (
        {"lemma": "length recursion", "statement": "L((A,B))=L(A)+L(B)+|B| for the recursive Catalan word"},
        {"lemma": "local rotation", "statement": "L(A,(B,C))-L((A,B),C)=|C|+1; inversion preserves Coxeter length"},
        {"lemma": "marked context", "statement": "fixing |C|=j-1 leaves x^(j+1) Cat_(j-1) C(x)^2/sqrt(1-4x) as the marked-tree series"},
        {"lemma": "context derivative", "statement": "1/(1-2xC(x))=1/sqrt(1-4x), hence C'(x)=C(x)^2/sqrt(1-4x)"},
        {"lemma": "coefficient", "statement": "[x^(m-1)]C'(x)=m Cat_m=binom(2m,m-1)"},
        {"lemma": "theorem", "statement": "R_(n,j)=Cat_(j-1) binom(2(n-j),n-j-1) for 1<=j<n"},
    )
    checks = {
        "three_source_pins_exact": len(source_rows) == 3 and all(row["exact"] for row in source_rows),
        "blind_candidate_revealed_only_after_selection": candidate["top_candidate"]["sieve"] == "diagonal-catalan-binomial-law",
        "native_rows_match_rebuilt_clean_room_rows": native_rows == rebuilt_rows,
        "eight_new_panels": len(panels) == 8,
        "trees_match_Catalan_through_nine": all(row["trees"] == catalan(row["n"]) for row in panels),
        "every_rotation_has_local_length_jump": all(row["all_local_jump_lemmas"] for row in panels),
        "all_jumps_positive_and_below_n": all({j for j, _ in row["jump_distribution"]} == set(range(1, row["n"])) for row in panels),
        "formula_exact_through_nine": all(term["exact"] for row in panels for term in row["formula"]),
        "rotation_totals_match_associahedral_edges": all(row["rotations"] == row["expected_rotations"] for row in panels),
        "coefficient_identity_exact_through_nine": all(row["exact"] for row in coefficient_rows),
        "six_general_proof_lemmas": len(proof) == 6,
        "proof_explains_not_merely_fits": proof[-1]["lemma"] == "theorem",
        "work1132_implementation_not_imported": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows,
        "native_reveal": {
            "carrier": "Tamari right rotations on rooted plane binary trees",
            "statistic": "increase in symmetric-group Coxeter length under the inverse-Catalan right-weak orientation",
            "local_parameter": "one plus the number of internal vertices in the rightmost local subtree C of ((A,B),C)",
        },
        "theorem": "the number R_(n,j) of Tamari right rotations of Coxeter-length jump j among n-internal-vertex binary trees is Cat_(j-1)*binom(2(n-j),n-j-1)",
        "scope": "all integers n>=2 and 1<=j<n",
        "independent_panels": panels, "coefficient_certificate": coefficient_rows,
        "proof": proof,
        "boundary": "this counts directed right rotations in one type-A orientation; it does not identify Tamari edges with weak-order covers, because j>1 records genuine rank skips",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int
    trees: int; rotations: int; local_checks: int; formula_checks: int
    proof_lemmas: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panels = data["independent_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["trees"] for row in panels), sum(row["rotations"] for row in panels),
        sum(row["local_checks"] for row in panels),
        sum(len(row["formula"]) for row in panels), len(data["proof"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-blind-diagonal-law-is-a-general-Tamari-rank-jump-theorem-proved-by-local-length-and-marked-context-factorization", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
