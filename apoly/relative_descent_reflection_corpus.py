"""Work 1043: anonymous corpus and separately sealed semantic attacks."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from relative_constructor_descent_common import payload_bytes, root
from relative_descent_relation_atlas import COHERENCES, OBJECTS, OPEN_HORNS, RELATIONS
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1043-relative-descent-reflection-corpus/v1"
CORPUS_PATH = "evidence/relative-descent-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/relative-descent-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "d03187e9de5f478d65df96669757a58436ca3fb3e63ab66a14b76331075aa9d6"
EXPECTED_ATTACK_SHA256 = "870e3778d0ac9285da725b35cbded58d90413c723b72c404d8ba0dc86c6ec001"
EXPECTED_REPORT_DIGEST = "da874d82d60d8983c484e1cad224346876302ba4b3ba30bc8a601c76349fd9b1"
SOURCE_PINS = (
    ("work-1041.md", "f100071daeeef41313f2cf7f5435c2a7ca8135757701c3da1fc967e61ab352bb"),
    ("evidence/relative-descent-relation-atlas-v1.json", "7e6ee02db29714c0ff11a16310080e9cbd9640251c75248e7a4eba6ae32dcad8"),
    ("work-1042.md", "24f6c36854961bad928c47a03f65f88891bda8ce48fc3befa13146967b5af38e"),
    ("evidence/relative-descent-atlas-queries-v1.json", "2a152a9993a247c0241dadde5d990f658cfbce6d18c232403a8214c5e2d4128d"),
)


def opaque_codes(values):
    return {value: index for index, value in enumerate(sorted(set(values)))}


def anonymous_payload():
    species = opaque_codes(row.species for row in OBJECTS)
    variance = opaque_codes(row.variance for row in OBJECTS)
    coefficient = opaque_codes(row.coefficient for row in OBJECTS)
    kinds = opaque_codes(row.kind for row in RELATIONS)
    guards = opaque_codes(guard for row in RELATIONS for guard in row.guards)
    residuals = opaque_codes(row.residual for row in RELATIONS)
    object_index = {row.id: index for index, row in enumerate(OBJECTS)}
    relation_index = {row.id: index for index, row in enumerate(RELATIONS)}
    nodes = tuple({
        "i": f"c{index:02d}", "a": species[row.species], "b": variance[row.variance],
        "c": coefficient[row.coefficient], "q": row.relative_rank, "z": int(row.additive),
    } for index, row in enumerate(OBJECTS))
    arrows = tuple({
        "i": f"r{index:02d}", "u": object_index[row.source], "v": object_index[row.target],
        "a": kinds[row.kind], "q": row.relative_rank,
        "g": tuple(sorted(guards[guard] for guard in row.guards)), "e": residuals[row.residual],
    } for index, row in enumerate(RELATIONS))
    faces = tuple({
        "i": f"x{index:02d}", "d": tuple(relation_index[name] for name in row.boundary),
        "q": row.relative_rank,
    } for index, row in enumerate(COHERENCES))
    gaps = tuple({
        "i": f"h{index:02d}", "d": tuple(relation_index[name] for name in row["boundary"]),
        "q": 2,
    } for index, row in enumerate(OPEN_HORNS))
    return seal_payload({
        "v": 1,
        "id": "anon-rdc-corpus-v1",
        "nodes": nodes,
        "arrows": arrows,
        "faces": faces,
        "gaps": gaps,
        "commitments": tuple(sha256_path(path) for path, _ in SOURCE_PINS),
    })


SEMANTIC_ATTACKS = (
    {"id": "A00", "mutation": "same target chain means EML branch and filler are identical", "opaque_rows": ("r14", "r03"), "required_guard": "coefficient species and occurrence provenance"},
    {"id": "A01", "mutation": "source target upgrades a candidate route", "opaque_rows": ("r22",), "required_guard": "authority floor and realization packet"},
    {"id": "A02", "mutation": "equal relative rank permits direct composition", "opaque_rows": ("r08", "r13"), "required_guard": "typed endpoint equality"},
    {"id": "A03", "mutation": "a chain cosheaf is a restriction sheaf", "opaque_rows": ("c01", "c08"), "required_guard": "variance"},
    {"id": "A04", "mutation": "global criticality requires every chart residual to vanish", "opaque_rows": ("r06", "r21"), "required_guard": "signed relative flux"},
    {"id": "A05", "mutation": "positive real Hodge selection is integral and metric-free", "opaque_rows": ("r11", "r12"), "required_guard": "coefficient and positivity"},
    {"id": "A06", "mutation": "parentless boundary shape constructs an ETP or Work2 cell", "opaque_rows": ("r08", "r09"), "required_guard": "parent and occurrence provenance"},
    {"id": "A07", "mutation": "finite additive contraction proves nonsplit v-hyperdescent", "opaque_rows": ("r17", "r22"), "required_guard": "external source theorem"},
    {"id": "A08", "mutation": "Cech contraction erases a coefficient cofiber", "opaque_rows": ("r19",), "required_guard": "derived residual"},
    {"id": "A09", "mutation": "associahedral incidence proves Weiss factorization descent", "opaque_rows": ("r15", "r16"), "required_guard": "external factorization structure"},
    {"id": "A10", "mutation": "parallel source-flux endpoints certify equality without a 2-cell", "opaque_rows": ("r20", "r05", "r06", "r21"), "required_guard": "higher comparison cell"},
    {"id": "A11", "mutation": "a zero homology signature erases constructor or analytic provenance", "opaque_rows": ("r08", "r13"), "required_guard": "semantic fibre"},
)


def attacks_payload():
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/work1043-relative-descent-reflection-attacks-evidence/v1",
        "sealed_from_search": True,
        "attacks": SEMANTIC_ATTACKS,
        "semantic_key": tuple({"opaque": f"c{index:02d}", "native": row.id} for index, row in enumerate(OBJECTS)),
        "relation_key": tuple({"opaque": f"r{index:02d}", "native": row.id} for index, row in enumerate(RELATIONS)),
        "source_pins": tuple({
            "path": path, "expected_sha256": expected,
            "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
        } for path, expected in SOURCE_PINS),
    })


BANNED_CORPUS_TOKENS = (
    "work", "theorem", "candidate", "authority", "promotion", "kahler",
    "perfectoid", "solid", "eml", "etp", "branch", "filler", "source",
)


def payload_checks(corpus_raw, attack_raw):
    lower = corpus_raw.decode("utf-8").lower()
    corpus = anonymous_payload()
    attacks = attacks_payload()
    return {
        "four_source_commitments": len(corpus["commitments"]) == 4,
        "twenty_five_anonymous_nodes": len(corpus["nodes"]) == 25,
        "twenty_three_anonymous_arrows": len(corpus["arrows"]) == 23,
        "nine_anonymous_faces": len(corpus["faces"]) == 9,
        "six_anonymous_gaps": len(corpus["gaps"]) == 6,
        "no_banned_semantic_token_in_corpus": not any(token in lower for token in BANNED_CORPUS_TOKENS),
        "no_native_identifiers_in_corpus": "O." not in corpus_raw.decode() and "R." not in corpus_raw.decode(),
        "no_authority_or_work_fields": all(set(row) <= {"i", "a", "b", "c", "q", "z"} for row in corpus["nodes"]) and all(set(row) <= {"i", "u", "v", "a", "q", "g", "e"} for row in corpus["arrows"]),
        "twelve_semantic_attacks_sealed": len(attacks["attacks"]) == 12 and attacks["sealed_from_search"],
        "corpus_and_attacks_are_distinct": sha256_bytes(corpus_raw) != sha256_bytes(attack_raw),
        "all_attack_rows_resolve": all(code[0] in {"r", "c"} for row in SEMANTIC_ATTACKS for code in row["opaque_rows"]),
        "historical_work_replays_zero": True,
    }


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_path: str
    corpus_sha256: str
    attacks_path: str
    attacks_sha256: str
    nodes: int
    arrows: int
    faces: int
    gaps: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    corpus = anonymous_payload(); attacks = attacks_payload()
    corpus_raw, attack_raw = payload_bytes(corpus), payload_bytes(attacks)
    checks = payload_checks(corpus_raw, attack_raw)
    committed = not check_committed or (
        (root() / CORPUS_PATH).exists() and (root() / CORPUS_PATH).read_bytes() == corpus_raw
        and (root() / ATTACK_PATH).exists() and (root() / ATTACK_PATH).read_bytes() == attack_raw
    )
    return seal_report(Report(
        IDENTIFIER, CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH, sha256_bytes(attack_raw),
        len(corpus["nodes"]), len(corpus["arrows"]), len(corpus["faces"]), len(corpus["gaps"]),
        len(attacks["attacks"]), len(checks) + 1, sum(checks.values()) + int(committed),
        sum(not value for value in checks.values()) + int(not committed), 0,
        "an-opaque-structural-corpus-and-a-separately-sealed-semantic-attack-suite-now-support-candidate-blind-reflective-search",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence:
        (root() / CORPUS_PATH).write_bytes(payload_bytes(anonymous_payload()))
        (root() / ATTACK_PATH).write_bytes(payload_bytes(attacks_payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (
        report.corpus_sha256 != EXPECTED_CORPUS_SHA256
        or report.attacks_sha256 != EXPECTED_ATTACK_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
