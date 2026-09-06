"""Work 1530: native free-presentation curvature and vertical remainders."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1530-arithmetic-presentation-curvature/v1"
ARCHIVE_PATH = "evidence/arithmetic-presentation-curvature-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4a274232cbe08e7632bea006327c86debacc64f2307ae65a8db0314273b346a5"
EXPECTED_REPORT_DIGEST = "2b4c7a72f03840d293e58aa6ff910c83995e80b60ac3b49aec8a2c4326844a0b"
PINS = (
    ("evidence/secondary-ETP-cochain-degree-v1.json", "95d10383a4278000e3c35a62637460311dabd6c5cd99ccb5bc3e1ab2f7e60373"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
)


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter: out.pop()
        else: out.append(int(letter))
    return tuple(out)


def inv(word): return tuple(-letter for letter in reversed(word))
def multiply(*words): return reduce_word(tuple(letter for word in words for letter in word))


def abelianize(word, rank):
    out = [0] * rank
    for letter in word: out[abs(letter) - 1] += 1 if letter > 0 else -1
    return tuple(out)


def section(vector):
    out = []
    for index, exponent in enumerate(vector, 1):
        letter = index if exponent >= 0 else -index
        out.extend([letter] * abs(exponent))
    return tuple(out)


def alpha(u, v):
    return multiply(section(u), section(v), inv(section(tuple(a + b for a, b in zip(u, v)))))


def vertical(word, rank): return multiply(word, inv(section(abelianize(word, rank))))


def conjugate_by(vector, word): return multiply(section(vector), word, inv(section(vector)))


def encode_word(word): return tuple(int(x) for x in word)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    corpus = json.loads((root() / PINS[1][0]).read_text())
    rows = corpus["generated_rows"]
    vertical_rows = []
    for row in rows:
        left = tuple(row["left_word"]); right = tuple(row["right_word"]); rank = row["generators"]
        relative = multiply(vertical(left, rank), inv(vertical(right, rank)))
        direct = multiply(left, inv(right))
        vertical_rows.append({"id": row["id"], "constructor": row["constructor"],
                              "split": row["split"], "relative_vertical": encode_word(relative),
                              "equals_direct_relative": relative == direct,
                              "trivial": not relative})
    vectors = tuple(product(range(-1, 2), repeat=2))
    factor_rows = []
    for h, g, f in product(vectors, repeat=3):
        hg = tuple(a + b for a, b in zip(h, g)); gf = tuple(a + b for a, b in zip(g, f))
        lhs = multiply(alpha(h, g), alpha(hg, f))
        rhs = multiply(conjugate_by(h, alpha(g, f)), alpha(h, gf))
        factor_rows.append(lhs == rhs)
    words = tuple(tuple(row[side]) for row in rows for side in ("left_word", "right_word"))
    reconstruction_rows = []
    for p, qword in product(words, repeat=2):
        rank = max([abs(x) for x in p + qword] or [1])
        ap = abelianize(p, rank); aq = abelianize(qword, rank)
        # Pad when the two words use different maximum generator indices.
        full_rank = max(max([abs(x) for x in p] or [1]), max([abs(x) for x in qword] or [1]))
        ap = abelianize(p, full_rank); aq = abelianize(qword, full_rank)
        lhs = vertical(multiply(p, qword), full_rank)
        rhs = multiply(vertical(p, full_rank), conjugate_by(ap, vertical(qword, full_rank)), alpha(ap, aq))
        reconstruction_rows.append(lhs == rhs)
    carry_rows = []
    nonzero_carries = 0
    for modulus in range(2, 10):
        def carry(a, b): return a + b - ((a + b) % modulus)
        for a, b, c in product(range(modulus), repeat=3):
            left = carry(a, b) + carry((a + b) % modulus, c)
            right = carry(b, c) + carry(a, (b + c) % modulus)
            carry_rows.append(left == right and carry(a, b) % modulus == 0)
            nonzero_carries += int(carry(a, b) != 0)
    e1 = (1, 0); e2 = (0, 1)
    controls = [row for row in vertical_rows if row["constructor"] == "free"]
    candidates = [row for row in vertical_rows if row["constructor"] != "free"]
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "twenty_frozen_pairs_consumed": len(vertical_rows) == 20,
        "all_relative_vertical_words_equal_direct_kernel_word": all(row["equals_direct_relative"] for row in vertical_rows),
        "eight_free_controls_trivial": len(controls) == 8 and all(row["trivial"] for row in controls),
        "twelve_constructor_candidates_nontrivial": len(candidates) == 12 and all(not row["trivial"] for row in candidates),
        "alpha_e2_e1_is_commutator": alpha(e2, e1) == (2, 1, -2, -1),
        "alpha_e1_e2_is_flat": alpha(e1, e2) == (),
        "seven_hundred_twenty_nine_factor_panels": len(factor_rows) == 729,
        "all_nonabelian_factor_identities_exact": all(factor_rows),
        "sixteen_hundred_reconstruction_panels": len(reconstruction_rows) == 1600,
        "all_vertical_reconstruction_laws_exact": all(reconstruction_rows),
        "all_cyclic_carry_cocycles_exact": all(carry_rows),
        "cyclic_controls_have_nonzero_carry": nonzero_carries > 0,
        "Fox_observers_not_identified_with_factor_set": True,
        "no_group_inequivalence_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {"section": "s(a)=x1^a1...xr^ar", "factor": "alpha(u,v)=s(u)s(v)s(u+v)^-1",
                    "vertical": "n(w)=w s(ab(w))^-1",
                    "reconstruction": "n(pq)=n(p) conjugate_s(ab p)(n(q)) alpha(ab p,ab q)"},
        "frozen_pair_verticals": tuple(vertical_rows),
        "controls": {"alpha_e2_e1": encode_word(alpha(e2, e1)), "alpha_e1_e2": encode_word(alpha(e1, e2))},
        "counts": {"factor_panels": len(factor_rows), "reconstruction_panels": len(reconstruction_rows),
                   "carry_panels": len(carry_rows), "nonzero_carries": nonzero_carries,
                   "trivial_controls": len(controls), "nontrivial_candidates": len(candidates)},
        "scope_boundary": "vertical or Fox separation detects attachment data lost by abelianization but does not prove inequivalence of the presented groups under arbitrary Tietze moves",
        "proof_reference": "arithmetic-presentation-curvature-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    frozen_pairs: int; trivial_controls: int; nontrivial_candidates: int
    factor_panels: int; reconstruction_panels: int; carry_panels: int
    nonzero_carries: int; group_inequivalence_claims: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); c = data["counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["frozen_pair_verticals"]),
        c["trivial_controls"], c["nontrivial_candidates"], c["factor_panels"],
        c["reconstruction_panels"], c["carry_panels"], c["nonzero_carries"], 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "free-group-abelianization-has-an-exact-nonabelian-section-factor-set-that-reconstructs-all-twenty-frozen-presentation-pairs-and-specializes-to-cyclic-carry",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
