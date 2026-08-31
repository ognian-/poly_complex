"""Work 556: quotient census of a sparse 2x3 Laurent matrix grammar.

The grammar and quotient are fixed before candidate scoring.  The census does
not contain a preferred pair or a theorem oracle.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations, permutations, product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work556-bounded-laurent-matrix-census/v1"
EXPECTED_REPORT_DIGEST = "39202e8ffa0aa419f64b1e8161752fe5265398227c3f31071dbe67a1140c6cb2"
ARCHIVE_PATH = "evidence/bounded-laurent-matrix-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e5718eef9645c81de4ecace9c6d46858dc7bfbebedaaaf30466eda8e75cfb540"
SOURCE_PINS = (
    ("work-555.md", "0f249545cd0b98fbf4c78b70dca04f21c6692ba6ab603cdae2e50c006a56bbb1"),
    ("apoly/reflective_resolution_proof_complex.py", "b783f7d91ac1ebcc205df4975bde4b5e2d0357faacbe89b526b974cea207f978"),
    ("evidence/reflective-resolution-proof-complex-r1.json", "fe944aac45ec8242145ae0e80e5bd9c83d77f650573fba5ba6a1e7177c02cd25"),
)
PALETTE = ("0", "1", "2", "3", "q")
NONZERO_PALETTE = PALETTE[1:]
SHAPE = (2, 3)
NONZERO_ENTRIES = 4


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def entry(token):
    return {"0": (), "1": (1,), "2": (2,), "3": (3,), "q": (0, 1)}[token]


def ptrim(value):
    result = list(value)
    while result and result[-1] == 0:
        result.pop()
    return tuple(result)


def padd(left, right):
    return ptrim(tuple((left[i] if i < len(left) else 0) +
                       (right[i] if i < len(right) else 0)
                       for i in range(max(len(left), len(right)))))


def pneg(value):
    return tuple(-coefficient for coefficient in value)


def pmul(left, right):
    if not left or not right:
        return ()
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return ptrim(tuple(result))


def matrix_rows(flat):
    return (tuple(flat[:3]), tuple(flat[3:]))


def signed_minors(flat):
    rows = matrix_rows(flat)
    (a, b, c), (d, e, f) = tuple(tuple(entry(token) for token in row) for row in rows)
    return (padd(pmul(b, f), pneg(pmul(c, e))),
            padd(pmul(c, d), pneg(pmul(a, f))),
            padd(pmul(a, e), pneg(pmul(b, d))))


def generic_rank_two(flat):
    return any(signed_minors(flat))


def support_connected(flat):
    # Connected bipartite graph on the two rows and three columns.
    edges = {(index // 3, index % 3) for index, token in enumerate(flat) if token != "0"}
    pending = {("r", 0)}
    seen = set()
    while pending:
        node = pending.pop()
        if node in seen:
            continue
        seen.add(node)
        side, index = node
        if side == "r":
            pending.update(("c", column) for row, column in edges if row == index)
        else:
            pending.update(("r", row) for row, column in edges if column == index)
    return len(seen) == 5


def transforms(flat):
    rows = matrix_rows(flat)
    for row_order in ((0, 1), (1, 0)):
        for column_order in permutations(range(3)):
            yield tuple(rows[row][column] for row in row_order for column in column_order)


def orbit_key(flat):
    return min(transforms(flat))


def orbit_size(flat):
    return len(set(transforms(flat)))


def q_zero_smith(flat):
    values = tuple(0 if token in ("0", "q") else int(token) for token in flat)
    minors = signed_minors(tuple(str(value) for value in values))
    entries_gcd = 0
    for value in values:
        entries_gcd = gcd(entries_gcd, abs(value))
    minors_gcd = 0
    for value in minors:
        constant = value[0] if value else 0
        minors_gcd = gcd(minors_gcd, abs(constant))
    if minors_gcd == 0:
        return (entries_gcd, 0)
    return (entries_gcd, minors_gcd // entries_gcd)


def field_rank(flat, prime, q_value):
    def value(token):
        return (q_value if token == "q" else int(token)) % prime
    (a, b, c), (d, e, f) = tuple(tuple(value(token) for token in row)
                                      for row in matrix_rows(flat))
    if all(item == 0 for item in (a, b, c, d, e, f)):
        return 0
    determinants = ((a * e - b * d) % prime,
                    (a * f - c * d) % prime,
                    (b * f - c * e) % prime)
    return 2 if any(determinants) else 1


def field_profile(flat):
    return tuple((prime, tuple(field_rank(flat, prime, q_value)
                               for q_value in range(prime)))
                 for prime in (2, 3, 5))


def raw_matrices():
    for positions in combinations(range(6), NONZERO_ENTRIES):
        for values in product(NONZERO_PALETTE, repeat=NONZERO_ENTRIES):
            flat = ["0"] * 6
            for position, value in zip(positions, values):
                flat[position] = value
            flat = tuple(flat)
            if support_connected(flat) and generic_rank_two(flat):
                yield flat


def census():
    orbit_members = {}
    raw_count = 0
    for matrix in raw_matrices():
        raw_count += 1
        key = orbit_key(matrix)
        orbit_members.setdefault(key, 0)
        orbit_members[key] += 1
    records = []
    for matrix in sorted(orbit_members):
        records.append({
            "matrix": list(matrix),
            "grammar_members_in_orbit": orbit_members[matrix],
            "full_permutation_orbit_size": orbit_size(matrix),
            "signed_minors": [list(value) for value in signed_minors(matrix)],
            "q_zero_smith": list(q_zero_smith(matrix)),
            "field_profile": [[prime, list(ranks)] for prime, ranks in field_profile(matrix)],
        })
    return raw_count, records


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 556 source pin changed")
    raw_count, records = census()
    payload = {
        "format_version": "Coh_poly/bounded-laurent-matrix-census/v1",
        "identifier": "Coh_poly/work556-bounded-laurent-matrix-census-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "grammar": {
            "shape": list(SHAPE), "palette": list(PALETTE),
            "nonzero_entries": NONZERO_ENTRIES,
            "filters": ["connected-bipartite-support", "generic-rank-two"],
        },
        "quotient": {
            "row_permutations": True, "column_permutations": True,
            "sign_quotient": False,
            "orientation_policy": "q denotes the based ideal direction z-1; orientation is recorded but not quotiented at matrix level",
            "general_GL_equivalence_claimed": False,
        },
        "raw_admissible_matrices": raw_count,
        "quotient_classes": len(records),
        "records": records,
        "preferred_pair": None,
        "candidate_score": None,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    palette: tuple[str, ...]
    shape: tuple[int, int]
    raw_admissible_matrices: int
    quotient_classes: int
    orbit_mass_exact: bool
    canonical_representatives_unique: bool
    every_representative_connected: bool
    every_representative_rank_two: bool
    q_zero_profiles: int
    field_profiles: int
    preferred_pairs: int
    seeded_candidate_scores: int
    general_GL_equivalence_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    records = payload["records"]
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    representatives = [tuple(row["matrix"]) for row in records]
    checks = (
        committed,
        sum(row["grammar_members_in_orbit"] for row in records) == payload["raw_admissible_matrices"],
        len(representatives) == len(set(representatives)),
        all(orbit_key(matrix) == matrix for matrix in representatives),
        all(support_connected(matrix) for matrix in representatives),
        all(generic_rank_two(matrix) for matrix in representatives),
        payload["preferred_pair"] is None and payload["candidate_score"] is None,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        PALETTE, SHAPE, payload["raw_admissible_matrices"], payload["quotient_classes"],
        checks[1], checks[2] and checks[3], checks[4], checks[5],
        len({tuple(row["q_zero_smith"]) for row in records}),
        len({_digest(row["field_profile"]) for row in records}),
        0, 0, False, sum(not check for check in checks),
        "the-declared-sparse-two-by-three-grammar-has-been-exhaustively-enumerated-and-quotiented-by-row-and-column-permutations-with-exact-minors-ordinary-Smith-shadows-and-bounded-field-rank-profiles-but-with-no-preferred-pair-score-or-general-linear-equivalence-claim",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.preferred_pairs or report.seeded_candidate_scores:
        raise AssertionError("Work 556 bounded Laurent census")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 556 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 556 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 556 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
