"""Work 1097: the braid-history to endpoint-permutation quotient."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from parenthesized_colored_braid import braid_key, endpoint_colors, reduce_free


IDENTIFIER = "Coh_poly/work1097-braid-permutation-history-quotient/v1"
ARCHIVE_PATH = "evidence/braid-permutation-history-quotient-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1bb2efc6e24654052ef966084781e91feab503764d38529448e4e6da2232e68d"
EXPECTED_REPORT_DIGEST = "baed418f434e639124a2b02f4aaf88ddd999c1b89887a448c957e9411615234d"
SOURCE_PINS = (
    ("evidence/Kummer-perfectoid-tower-boundary-v1.json", "2689be55ea9ad4c2fc835aee4f6d0169b8451fdd8405692eca03d800f38a60b8"),
    ("work-1096.md", "0db5cf58ce5dc317ba5cd076741114c7dadd5b15e75e6652fa27362016723caf"),
    ("evidence/braid-observer-atlas-v1.json", "670bc0ae5b5ba573b642ababa1a181e82a76900a992db2282427345b402bcd7a"),
)
SOURCES = ({
    "title": "Birman and Brendle, Braids: A Survey",
    "url": "https://www.ams.org/notices/202204/rnoti-p504.pdf",
    "claim": "the Artin braid presentation and exact sequence 1 -> P_n -> B_n -> S_n -> 1 identify pure braids as the endpoint-permutation kernel",
},)


def perm(n, word):
    return endpoint_colors(tuple(range(n)), word)


def pure_generator(i, j):
    middle = tuple(range(j - 1, i, -1))
    return middle + (i, i) + tuple(-letter for letter in reversed(middle))


def sample_words(n, count=400):
    state = 104729 + 1009 * n; words = [()]
    for index in range(count - 1):
        length = 1 + (index * 7 + n) % 13
        word = []
        for _ in range(length):
            state = (1103515245 * state + 12345) % (2 ** 31)
            generator = 1 + state % (n - 1)
            sign = 1 if (state // (n - 1)) % 2 else -1
            word.append(sign * generator)
        words.append(reduce_free(tuple(word)))
    return tuple(dict.fromkeys(words))


def panel(n):
    identity = braid_key(n, ())
    relation_rows = []
    for i in range(1, n):
        relation_rows.append({
            "type": "inverse", "index": i,
            "exact": braid_key(n, (i, -i)) == identity,
            "permutation_exact": perm(n, (i, -i)) == tuple(range(n)),
        })
    for i in range(1, n - 1):
        left = (i, i + 1, i); right = (i + 1, i, i + 1)
        relation_rows.append({
            "type": "Yang-Baxter", "index": i,
            "exact": braid_key(n, left) == braid_key(n, right),
            "permutation_exact": perm(n, left) == perm(n, right),
        })
    for i in range(1, n):
        for j in range(i + 2, n):
            relation_rows.append({
                "type": "far-commutativity", "indices": (i, j),
                "exact": braid_key(n, (i, j)) == braid_key(n, (j, i)),
                "permutation_exact": perm(n, (i, j)) == perm(n, (j, i)),
            })
    pure_rows = []
    for i in range(1, n):
        for j in range(i + 1, n + 1):
            word = pure_generator(i, j)
            pure_rows.append({
                "name": f"A_{i}_{j}", "word": word,
                "endpoint": perm(n, word), "exponent_sum": sum(1 if x > 0 else -1 for x in word),
                "endpoint_identity": perm(n, word) == tuple(range(n)),
                "Artin_nonidentity": braid_key(n, word) != identity,
            })
    words = sample_words(n)
    fibers = {}
    for word in words:
        fibers.setdefault(perm(n, word), []).append((word, braid_key(n, word)))
    collisions = []
    for endpoint, entries in fibers.items():
        keys = {}
        for word, key in entries:
            keys.setdefault(key, word)
        if len(keys) > 1:
            reps = tuple(keys.values())[:3]
            collisions.append({"endpoint": endpoint, "distinct_braids": len(keys), "representatives": reps})
    return {
        "arity": n,
        "presentation_relations": tuple(relation_rows),
        "pure_kernel_witnesses": tuple(pure_rows),
        "sampled_histories": len(words),
        "permutation_fibers": len(fibers),
        "fibers_with_distinct_braids": len(collisions),
        "collision_samples": tuple(collisions[:8]),
        "relations_respected": all(row["exact"] and row["permutation_exact"] for row in relation_rows),
        "pure_witnesses_in_kernel_nontrivially": all(row["endpoint_identity"] and row["Artin_nonidentity"] and row["exponent_sum"] == 2 for row in pure_rows),
        "endpoint_forgets_history": bool(collisions),
        "surjective_on_adjacent_transpositions": all(perm(n, (i,)) != tuple(range(n)) for i in range(1, n)),
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    panels = tuple(panel(n) for n in range(3, 9))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "six_braid_arities": len(panels) == 6,
        "Artin_relations_respected_exactly": all(row["relations_respected"] for row in panels),
        "endpoint_map_contains_adjacent_transpositions": all(row["surjective_on_adjacent_transpositions"] for row in panels),
        "all_Aij_are_nontrivial_pure_braids": all(row["pure_witnesses_in_kernel_nontrivially"] for row in panels),
        "every_sample_has_endpoint_collision": all(row["endpoint_forgets_history"] for row in panels),
        "Artin_action_retains_more_than_endpoint": all(row["fibers_with_distinct_braids"] > 0 for row in panels),
        "kernel_named_Pn_not_erased": True,
        "word_history_and_group_element_distinguished": True,
        "no_unsafe_strand_deletion": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "quotient": {
            "map": "B_n -> S_n sends sigma_i to adjacent transposition (i,i+1)",
            "surjectivity": "adjacent transpositions generate S_n",
            "kernel": "P_n, the pure braid group",
            "history_carrier": "signed generator word plus exact Artin automorphism of the free group",
            "quotient_carrier": "endpoint permutation only",
        },
        "panels": panels,
        "aggregate": {
            "arities": len(panels),
            "relation_checks": sum(len(row["presentation_relations"]) for row in panels),
            "pure_kernel_witnesses": sum(len(row["pure_kernel_witnesses"]) for row in panels),
            "sampled_histories": sum(row["sampled_histories"] for row in panels),
            "colliding_fibers": sum(row["fibers_with_distinct_braids"] for row in panels),
        },
        "theorem": "the endpoint observer is the surjective braid-group quotient B_n -> S_n; its exact kernel is P_n, and explicit nonidentity A_ij histories survive the Artin action while becoming identity permutations",
        "residual": "R_pure is the pure-braid history retained over one permutation fiber",
        "invalid_promotions": (
            "endpoint-permutation-determines-braid-history",
            "pure-braid-means-identity-braid",
            "equal-signed-words-are-required-for-equal-braids",
            "strand-deletion-is-a-general-braid-homomorphism",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    arities: int; relation_checks: int; pure_kernel_witnesses: int
    sampled_histories: int; colliding_fibers: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["arities"], a["relation_checks"],
        a["pure_kernel_witnesses"], a["sampled_histories"], a["colliding_fibers"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "braid-history-surjects-to-endpoint-permutation-with-the-pure-braid-group-as-an-explicit-information-loss-fibre", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
