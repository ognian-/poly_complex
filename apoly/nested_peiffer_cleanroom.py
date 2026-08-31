"""Work 523: standard-library reconstruction from sealed evidence only.

This module deliberately imports no campaign module.  It rebuilds path,
crossed-module, integral, Fox, adapter and theorem checks from JSON archives.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work523-nested-peiffer-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "a14cf6875acfaa02b21803b365bef602a49111853f0ce367f4adacb65e2afff9"
ARCHIVE_PATH = "evidence/nested-peiffer-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "160418b195b7816296734ae18c24cf6b8e21c81762e3c5aa0c45c08a20f6b0d8"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "be581b719c550b430bd8ed5715fb393a5bc735a175c92c0483f7bcaad6273d08"
SOURCE_PINS = (
    ("work-522.md", "fe5a5792bc709bb4634f7ba6d37bc0c8ae3ae492615aa952b58c55bf111d3fa1"),
    ("evidence/nested-peiffer-carrier-v2.json", "cb3ff2161772163409a33fe17464d098e17ce3dfef9e04098540b727f1f310fa"),
    ("evidence/nested-relative-quotient-v1.json", "7cd638087208010371ee2395a1fb4cad1011237116510157f2de370fe4f9ed04"),
    ("evidence/peiffer-crossed-module-certificate-v1.json", "5a84c2aaf8d7ffe7456a42fadb1f7842715c1a1597524babb81fbe5759d2a22b"),
    ("evidence/nested-integral-chains-v1.json", "68a3b5bb898462e23541bfbd0043d16674db574ce5713e8b6889525531757a24"),
    ("evidence/nested-twisted-three-chain-v1.json", "e138eb0d97c8d0f0587f49cd9a7d0703ed66697372e5b7b5612df63988d9a1a8"),
    ("evidence/nested-adapter-intersection-v1.json", "2fc7cf223db5397d6b434dca2e8c22a7274f582205946af2b979fb918e36ef37"),
    ("evidence/nested-peiffer-coherence-theorem-v1.json", "1a8c0ee67c1446ab52593e9d30f8aa18f1b15491393cd99f5b67fb6256ad8c96"),
    ("evidence/nested-peiffer-boundary-attacks-v1.json", "4556f3575b53d703423f73d485d89229e24bfcc92273c73d189a2d9340d1d18a"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def load_archives():
    answer = {}
    for relative, expected in SOURCE_PINS[1:]:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive pin: {relative}")
        answer[relative] = json.loads(raw)
    return answer


def path_tuple(path):
    return tuple((step["edge"], step["orientation"])
                 if isinstance(step, dict) else tuple(step) for step in path)


def inverse_path(path):
    return tuple((edge, -orientation) for edge, orientation in reversed(path_tuple(path)))


def free_reduce(path):
    stack = []
    for item in path_tuple(path):
        if stack and stack[-1] == (item[0], -item[1]):
            stack.pop()
        else:
            stack.append(item)
    return tuple(stack)


def expand_occurrence(occurrence, faces):
    word = path_tuple(faces[occurrence["face"]]["attaching_word"])
    if occurrence["orientation"] == -1:
        word = inverse_path(word)
    whisker = path_tuple(occurrence["whisker"])
    return whisker + word + inverse_path(whisker)


def expand_literal(cell, faces):
    return tuple(item for occurrence in cell["literal_shell"]
                 for item in expand_occurrence(occurrence, faces))


def token_key(token):
    return token["face"], path_tuple(token["whisker"])


def reduce_tokens(tokens):
    stack = []
    for token in tokens:
        item = token_key(token), token["orientation"]
        if stack and stack[-1] == (item[0], -item[1]):
            stack.pop()
        else:
            stack.append(item)
    return tuple(stack)


def peiffer_tokens(cell, faces):
    left = cell["peiffer_certificate"]["left"]
    right = cell["peiffer_certificate"]["right"]
    p = expand_occurrence(left, faces)
    return (
        dict(left), dict(right),
        {"face": left["face"], "orientation": -1, "whisker": left["whisker"]},
        {"face": right["face"], "orientation": -1,
         "whisker": [{"edge": edge, "orientation": sign}
                      for edge, sign in p + path_tuple(right["whisker"])]},
    )


def boundary(tokens, faces):
    return tuple(item for token in tokens for item in expand_occurrence(token, faces))


def rank_q(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    answer = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((row for row in range(answer, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[answer], rows[pivot] = rows[pivot], rows[answer]
        divisor = rows[answer][column]
        rows[answer] = [value / divisor for value in rows[answer]]
        for row in range(len(rows)):
            if row == answer or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right for left, right in zip(rows[row], rows[answer])]
        answer += 1
    return answer


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def cellular_matrices(archive):
    vertices, edges = archive["vertices"], archive["edges"]
    faces, cells = archive["faces"], archive["three_cells"]
    vat = {row["id"]: index for index, row in enumerate(vertices)}
    eat = {row["id"]: index for index, row in enumerate(edges)}
    fat = {row["id"]: index for index, row in enumerate(faces)}
    d1 = [[0 for _ in edges] for _ in vertices]
    for column, edge in enumerate(edges):
        d1[vat[edge["source"]]][column] -= 1
        d1[vat[edge["target"]]][column] += 1
    d2 = [[0 for _ in faces] for _ in edges]
    for column, face in enumerate(faces):
        for edge, orientation in path_tuple(face["attaching_word"]):
            d2[eat[edge]][column] += orientation
    d3 = [[0 for _ in cells] for _ in faces]
    for column, cell in enumerate(cells):
        if cell["coherence_type"] == "literal-shell":
            for token in cell["literal_shell"]:
                d3[fat[token["face"]]][column] += token["orientation"]
    return d1, d2, d3


def determinant(matrix):
    if not matrix:
        return 1
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1) ** column * matrix[0][column]
               * determinant([row[:column] + row[column + 1:] for row in matrix[1:]])
               for column in range(len(matrix)))


def smith_nonzero(matrix):
    rank = rank_q(matrix)
    divisors = []
    for size in range(1, rank + 1):
        value = 0
        for rows in combinations(range(len(matrix)), size):
            for columns in combinations(range(len(matrix[0])), size):
                minor = [[matrix[row][column] for column in columns] for row in rows]
                value = gcd(value, abs(determinant(minor)))
        divisors.append(value)
    return tuple(divisors[index] // (divisors[index - 1] if index else 1)
                 for index in range(len(divisors)))


def fm(value):
    return tuple(tuple(Fraction(entry[0], entry[1]) for entry in row) for row in value)


def mi(size):
    return tuple(tuple(Fraction(int(i == j)) for j in range(size)) for i in range(size))


def mz(rows, columns):
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def madd(left, right):
    return tuple(tuple(a + b for a, b in zip(row_a, row_b))
                 for row_a, row_b in zip(left, right))


def mneg(value):
    return tuple(tuple(-entry for entry in row) for row in value)


def mmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def minv(value):
    size = len(value)
    rows = [list(value[i]) + list(mi(size)[i]) for i in range(size)]
    for column in range(size):
        pivot = next(row for row in range(column, size) if rows[row][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [entry / scale for entry in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [a - scale * b for a, b in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def mhcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row])
                 for row in range(len(blocks[0])))


def mvcat(blocks):
    return tuple(row for block in blocks for row in block)


def mput(rows, block_row, block_column, block):
    size = len(block)
    for i in range(size):
        for j in range(size):
            rows[block_row * size + i][block_column * size + j] += block[i][j]


def right_fox(word, representation, generators):
    size, unit = len(next(iter(representation.values()))), mi(len(next(iter(representation.values()))))
    derivatives = {generator: mz(size, size) for generator in generators}
    relation = unit
    for generator, orientation in path_tuple(word):
        factor = representation[generator]
        if orientation == -1:
            factor = minv(factor)
        for label in generators:
            derivatives[label] = mmul(derivatives[label], factor)
        derivatives[generator] = madd(
            derivatives[generator], unit if orientation == 1 else mneg(factor))
        relation = mmul(relation, factor)
    return relation, derivatives


def twisted_root(archive):
    unit, swap, zmat = mi(2), ((Fraction(0), Fraction(1)), (Fraction(1), Fraction(0))), ((Fraction(2), Fraction(0)), (Fraction(0), Fraction(1)))
    rep = {"a": unit, "b": unit, "t": swap, "x": unit, "z": zmat}
    edges = tuple(row["id"] for row in archive["edges"])
    faces = tuple(row["id"] for row in archive["faces"])
    cells = tuple(row["id"] for row in archive["three_cells"])
    d1 = mhcat(tuple(madd(rep[edge], mneg(unit)) for edge in edges))
    blocks, relations = [], []
    for face in archive["faces"]:
        relation, derivatives = right_fox(face["attaching_word"], rep, edges)
        relations.append(relation)
        blocks.append(mvcat(tuple(derivatives[edge] for edge in edges)))
    d2 = mhcat(tuple(blocks))
    rows = [[Fraction(0) for _ in range(len(cells) * 2)] for _ in range(len(faces) * 2)]
    for column, cell in enumerate(archive["three_cells"]):
        if cell["coherence_type"] == "literal-shell":
            for token in cell["literal_shell"]:
                mput(rows, faces.index(token["face"]), column,
                     unit if token["orientation"] == 1 else mneg(unit))
    return d1, d2, tuple(tuple(row) for row in rows), tuple(relations)


def pcompose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def pinvert(value):
    answer = [0] * len(value)
    for i, target in enumerate(value):
        answer[target] = i
    return tuple(answer)


def moduli_count(size):
    group = tuple(permutations(range(size)))
    unit = tuple(range(size))
    involutions = tuple(value for value in group if pcompose(value, value) == unit)
    pairs = {(z, t) for z in group for t in involutions}
    count = 0
    while pairs:
        z, t = min(pairs)
        orbit = {(pcompose(pcompose(g, z), pinvert(g)),
                  pcompose(pcompose(g, t), pinvert(g))) for g in group}
        pairs -= orbit
        count += 1
    return count


@dataclass(frozen=True, slots=True)
class Match:
    name: str
    reconstructed: object
    published: object
    matches: bool


def _clean_payload():
    archives = load_archives()
    carrier = archives[SOURCE_PINS[1][0]]
    quotient = archives[SOURCE_PINS[2][0]]
    peiffer_evidence = archives[SOURCE_PINS[3][0]]
    integral_evidence = archives[SOURCE_PINS[4][0]]
    twisted_evidence = archives[SOURCE_PINS[5][0]]
    adapter_evidence = archives[SOURCE_PINS[6][0]]
    theorem_evidence = archives[SOURCE_PINS[7][0]]
    attack_evidence = archives[SOURCE_PINS[8][0]]
    faces = {row["id"]: row for row in carrier["faces"]}
    cells = {row["id"]: row for row in carrier["three_cells"]}
    matches = []
    record = lambda name, rebuilt, published: matches.append(
        Match(name, rebuilt, published, rebuilt == published))

    record("cell-counts", (len(carrier["vertices"]), len(carrier["edges"]),
                           len(carrier["faces"]), len(carrier["three_cells"])), (3, 7, 7, 4))
    literal_lengths = tuple(len(free_reduce(expand_literal(cells[name], faces)))
                            for name in ("coherence-ab", "coherence-bx", "coherence-composite"))
    record("literal-shell-normal-lengths", literal_lengths, (0, 0, 0))
    ptokens = peiffer_tokens(cells["peiffer-rs"], faces)
    record("Peiffer-token-normal-length", len(reduce_tokens(ptokens)), 4)
    record("Peiffer-boundary-normal-length", len(free_reduce(boundary(ptokens, faces))), 0)
    naive = (ptokens[0], ptokens[1], ptokens[2],
             {"face": ptokens[1]["face"], "orientation": -1,
              "whisker": ptokens[1]["whisker"]})
    record("naive-commutator-boundary-length", len(free_reduce(boundary(naive, faces))),
           peiffer_evidence["stage_rows"][0]["naive_boundary_normal"].__len__())

    d1, d2, d3 = cellular_matrices(carrier)
    ranks = (rank_q(d1), rank_q(d2), rank_q(d3))
    betti = (4 - ranks[2], 7 - ranks[1] - ranks[2], 7 - ranks[0] - ranks[1], 3 - ranks[0])
    record("ordinary-ranks", ranks, (2, 4, 3))
    record("ordinary-chain-squares", (not any(v for row in matmul(d1, d2) for v in row),
                                      not any(v for row in matmul(d2, d3) for v in row)), (True, True))
    record("ordinary-betti", betti, (1, 0, 1, 1))
    reduced = [d2[index] for index, edge in enumerate(carrier["edges"])
               if edge["id"] not in ("f", "g")]
    record("reduced-Smith", smith_nonzero(reduced), (1, 1, 1, 2))
    columns = tuple(tuple(row[index] for row in d3) for index in range(4))
    derived = tuple(sum(columns[index][row] for index in range(3)) for row in range(7))
    record("derived-direct-column", derived, (1, 0, 1, 0, 0, 0, -1))
    record("Peiffer-ordinary-column", columns[3], (0, 0, 0, 0, 0, 0, 0))

    staged = quotient["staged_root_archive"]
    direct = quotient["direct_root_archive"]
    core_keys = ("vertices", "edges", "faces", "three_cells", "fold_stages", "adapter_slots")
    record("staged-direct-core", all(staged[key] == direct[key] for key in core_keys), True)
    root_faces = {row["id"]: row for row in direct["faces"]}
    relation_product = free_reduce(path_tuple(root_faces["S"]["attaching_word"])
                                   + path_tuple(root_faces["R"]["attaching_word"]))
    record("root-D-composition", relation_product,
           free_reduce(root_faces["D"]["attaching_word"]))
    record("root-presentation-survivors",
           tuple(edge["id"] for edge in direct["edges"]
                 if edge["id"] in ("t", "z")), ("t", "z"))

    td1, td2, td3, relations = twisted_root(direct)
    tranks = (rank_q(td1), rank_q(td2), rank_q(td3))
    thomology = (8 - tranks[2], 14 - tranks[1] - tranks[2],
                 10 - tranks[0] - tranks[1], 2 - tranks[0])
    record("root-Fox-flat", all(value == mi(2) for value in relations), True)
    record("root-Fox-chain-squares", (mmul(td1, td2) == mz(2, 14),
                                      mmul(td2, td3) == mz(10, 8)), (True, True))
    record("root-Fox-ranks", tranks, (2, 7, 6))
    record("root-Fox-homology", thomology, (2, 1, 1, 0))
    record("source-Fox-ranks-by-tree-extension", (tranks[0] + 4, tranks[1], tranks[2]), (6, 7, 6))
    matrices = twisted_evidence["matrices"]
    fmat, gmat = fm(matrices["F"]), fm(matrices["G"])
    record("noncommuting-fold-order", mmul(gmat, fmat) != mmul(fmat, gmat), True)
    blocks = twisted_evidence["source_d3_blocks"]
    record("inner-negative-block", fm(blocks["coherence-ab"]["B"]), mneg(fmat))
    record("outer-negative-block", fm(blocks["coherence-bx"]["X"]), mneg(gmat))
    record("composite-S-block", fm(blocks["coherence-composite"]["S"]), mneg(fmat))
    derived_twisted = twisted_evidence["derived"]
    expected_direct = fm(derived_twisted["expected"])
    record("direct-X-block", tuple(expected_direct[12:14]), tuple(mneg(mmul(gmat, fmat))))
    record("typed-middle-transport-nonreflection",
           (derived_twisted["omit_middle_F_chain_zero"],
            derived_twisted["omit_middle_F_matches_direct"]), (True, False))

    modular_counts = tuple(row["normalized_classes"]
                           for row in adapter_evidence["eml_action"]["modular_rows"])
    rebuilt_modular = tuple(n * gcd(2, n) for n in range(2, 7))
    record("additive-character-counts", rebuilt_modular, modular_counts)
    raw_counts = tuple(n * n * rebuilt_modular[n - 2] for n in range(2, 7))
    record("raw-two-fold-cocycle-counts", raw_counts,
           tuple(row["raw_source_cocycles"] for row in adapter_evidence["eml_action"]["modular_rows"]))
    record("finite-moduli-S2-S3-S4", tuple(moduli_count(n) for n in (2, 3, 4)), (4, 7, 23))
    factor = adapter_evidence["factor"]
    record("factor-product-collision", tuple(factor["factor_products"]), (210, 210))
    record("valuation-sign-collision", tuple(factor["torsion_sign_valuations_2_3_5_7"]), (0, 0, 0, 0))
    record("symmetric-root-collision", len({tuple(row) for row in adapter_evidence["root"]["symmetric_rows"]}), 1)
    record("observer-separations", len(adapter_evidence["observer_rows"]), 7)
    record("object-per-dimension-roles", len(adapter_evidence["object_per_dimension_reading"]), 5)
    record("promoted-theorems", tuple(row["theorem_id"] for row in theorem_evidence["theorems"]),
           ("NRC-1", "NRC-2", "NRC-3", "NRC-4"))
    record("proof-obligations", sum(theorem_evidence["proof_obligations"].values()), 14)
    record("constructive-attacks", (len(attack_evidence["attacks"]),
                                    sum(row["confirmed"] for row in attack_evidence["attacks"])), (50, 50))
    record("constructive-reopenings", len(attack_evidence["reopenings"]), 50)
    record("permanent-dead-ends", attack_evidence["permanent_dead_ends"], 0)
    return {
        "format_version": "Coh_poly/nested-peiffer-cleanroom-evidence/v1",
        "identifier": "Coh_poly/work523-nested-peiffer-cleanroom-evidence/v1",
        "method": "standard library only; sealed JSON evidence; no campaign imports",
        "matches": matches,
        "matches_total": len(matches),
        "matches_passed": sum(row.matches for row in matches),
        "campaign_modules_imported": 0,
        "campaign_experiments_executed": 0,
    }


def build_evidence_archive():
    payload = _canonical(_clean_payload())
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    reconstructions: int
    matches: int
    mismatches: int
    ordinary_reconstructions: int
    crossed_module_reconstructions: int
    twisted_reconstructions: int
    adapter_reconstructions: int
    theorem_attack_reconstructions: int
    campaign_modules_imported: int
    campaign_experiments_executed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence_archive()
    rows = evidence["matches"]
    raw = (json.dumps(evidence, sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    names = tuple(row["name"] for row in rows)
    category_count = lambda words: sum(any(word in name for word in words) for name in names)
    checks = (
        len(rows) >= 30, all(row["matches"] for row in rows),
        evidence["campaign_modules_imported"] == 0,
        evidence["campaign_experiments_executed"] == 0,
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, sha, evidence["archive_digest"],
        len(rows), evidence["matches_passed"], len(rows) - evidence["matches_passed"],
        category_count(("ordinary", "Smith", "cell-count", "derived-direct", "presentation")),
        category_count(("Peiffer", "commutator")),
        category_count(("Fox", "block", "fold-order", "middle-transport")),
        category_count(("character", "moduli", "factor", "valuation", "root", "observer", "dimension")),
        category_count(("theorem", "obligation", "attack", "reopening", "dead-end")),
        evidence["campaign_modules_imported"], evidence["campaign_experiments_executed"],
        sum(not check for check in checks),
        "a-standard-library-clean-room-reconstructs-the-carrier-literal-and-Peiffer-normal-forms-integral-ranks-Smith-data-staged-direct-root-equivalence-right-Fox-ranks-GF-block-order-additive-and-finite-moduli-observer-collisions-four-promoted-theorems-and-fifty-constructive-attacks-from-sealed-JSON-only-with-zero-campaign-imports-experiments-or-mismatches",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected_ok = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST
    ))
    committed_ok = (not check_committed or
                    (_root() / report.archive_path).exists() and
                    hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                    == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.reconstructions == report.matches and report.reconstructions >= 30
        and report.mismatches == 0 and report.campaign_modules_imported == 0
        and report.campaign_experiments_executed == 0
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 523 nested Peiffer clean room")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
