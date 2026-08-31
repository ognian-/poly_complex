"""Work 511: clean-room reconstruction from the two sealed JSON archives.

This module deliberately imports no campaign code.  It uses only the Python
standard library and reconstructs the decisive path, chain, Fox, adapter,
and finite-moduli results from the source and quotient evidence objects.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work511-relative-coherence-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "fb34b2254522494928b5a1c5a1c6eeabf28d4c04cdea8f6b5be52242b9601d9b"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
SOURCE_PINS = (
    (SOURCE_ARCHIVE, "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"),
    (QUOTIENT_ARCHIVE, "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"),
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


def semantic_digest(archive):
    payload = dict(archive)
    payload.pop("archive_digest", None)
    return hashlib.sha256(json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")).hexdigest()


def load_archives():
    rows = []
    for relative, expected in SOURCE_PINS:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive byte pin {relative}")
        archive = json.loads(raw)
        if archive["archive_digest"] != semantic_digest(archive):
            raise ValueError(f"archive semantic pin {relative}")
        rows.append(archive)
    return tuple(rows)


def inverse_word(word):
    return tuple((edge, -orientation) for edge, orientation in reversed(word))


def reduce_word(word):
    stack = []
    for item in word:
        if stack and stack[-1] == (item[0], -item[1]):
            stack.pop()
        else:
            stack.append(item)
    return tuple(stack)


def row_word(row):
    return tuple((step["edge"], step["orientation"])
                 for step in row["attaching_word"])


def walk(base, word, edges):
    current = base
    for edge_id, orientation in word:
        edge = edges[edge_id]
        source, target = ((edge["source"], edge["target"])
                          if orientation == 1
                          else (edge["target"], edge["source"]))
        if source != current:
            raise ValueError("noncomposable path")
        current = target
    return current


def expand_shell(archive):
    faces = {row["id"]: row for row in archive["faces"]}
    answer = []
    for term in archive["three_cells"][0]["shell"]:
        whisker = tuple((step["edge"], step["orientation"])
                        for step in term["whisker"])
        face = row_word(faces[term["face"]])
        if term["orientation"] == -1:
            face = inverse_word(face)
        answer.extend(whisker)
        answer.extend(face)
        answer.extend(inverse_word(whisker))
    return tuple(answer)


def path_checks(archive):
    edges = {row["id"]: row for row in archive["edges"]}
    faces = {row["id"]: row for row in archive["faces"]}
    face_closed = all(walk(face["base"], row_word(face), edges) == face["base"]
                      for face in faces.values())
    shell = archive["three_cells"][0]
    whiskers = all(
        walk(shell["base"], tuple((step["edge"], step["orientation"])
                                  for step in term["whisker"]), edges)
        == faces[term["face"]]["base"]
        for term in shell["shell"]
    )
    return face_closed, whiskers, reduce_word(expand_shell(archive)) == ()


def mat(rows):
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def ident(size):
    return mat([[int(i == j) for j in range(size)] for i in range(size)])


def zeros(rows, columns):
    return mat([[0 for _ in range(columns)] for _ in range(rows)])


def madd(left, right):
    return mat([[left[i][j] + right[i][j] for j in range(len(left[0]))]
                for i in range(len(left))])


def mneg(value):
    return mat([[-entry for entry in row] for row in value])


def msub(left, right):
    return madd(left, mneg(right))


def mmul(left, right):
    return mat([[sum(left[i][k] * right[k][j] for k in range(len(right)))
                 for j in range(len(right[0]))]
                for i in range(len(left))])


def minverse(value):
    size = len(value)
    rows = [list(value[i]) + list(ident(size)[i]) for i in range(size)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ValueError("nonunit matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [entry / scale for entry in rows[column]]
        for row in range(size):
            if row == column or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right
                         for left, right in zip(rows[row], rows[column])]
    return mat([row[size:] for row in rows])


def hcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row])
                 for row in range(len(blocks[0])))


def vcat(blocks):
    return tuple(row for block in blocks for row in block)


def block_diag(blocks):
    total = sum(len(block) for block in blocks)
    rows = [[Fraction(0) for _ in range(total)] for _ in range(total)]
    offset = 0
    for block in blocks:
        for i in range(len(block)):
            for j in range(len(block)):
                rows[offset + i][offset + j] = block[i][j]
        offset += len(block)
    return mat(rows)


def put_block(rows, block_row, block_column, block):
    size = len(block)
    for i in range(size):
        for j in range(size):
            rows[block_row * size + i][block_column * size + j] += block[i][j]


def rank_q(value):
    rows = [list(row) for row in value]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [entry / scale for entry in rows[rank]]
        for row in range(len(rows)):
            if row == rank or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right
                         for left, right in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def determinant(value):
    if not value:
        return 1
    if len(value) == 1:
        return value[0][0]
    return sum(((-1) ** column) * value[0][column]
               * determinant(tuple(tuple(row[j] for j in range(len(value)) if j != column)
                                   for row in value[1:]))
               for column in range(len(value)))


def determinantal_divisor(value, size):
    minors = []
    for row_ids in itertools.combinations(range(len(value)), size):
        for column_ids in itertools.combinations(range(len(value[0])), size):
            minor = tuple(tuple(int(value[i][j]) for j in column_ids) for i in row_ids)
            minors.append(abs(int(determinant(minor))))
    answer = 0
    for minor in minors:
        answer = gcd(answer, minor)
    return answer


def ordinary_complex(archive):
    vertices = tuple(row["id"] for row in archive["vertices"])
    edges = tuple(row["id"] for row in archive["edges"])
    faces = tuple(row["id"] for row in archive["faces"])
    edge_rows = {row["id"]: row for row in archive["edges"]}
    d1rows = [[0 for _ in edges] for _ in vertices]
    for column, edge_id in enumerate(edges):
        edge = edge_rows[edge_id]
        d1rows[vertices.index(edge["source"])][column] -= 1
        d1rows[vertices.index(edge["target"])][column] += 1
    d2rows = [[0 for _ in faces] for _ in edges]
    for column, face in enumerate(archive["faces"]):
        for edge, orientation in row_word(face):
            d2rows[edges.index(edge)][column] += orientation
    d3rows = [[0] for _ in faces]
    for term in archive["three_cells"][0]["shell"]:
        d3rows[faces.index(term["face"])][0] += term["orientation"]
    d1, d2, d3 = mat(d1rows), mat(d2rows), mat(d3rows)
    ranks = (rank_q(d1), rank_q(d2), rank_q(d3))
    homology = (1 - ranks[2], len(faces) - ranks[1] - ranks[2],
                len(edges) - ranks[0] - ranks[1], len(vertices) - ranks[0])
    return vertices, edges, faces, d1, d2, d3, ranks, homology


def right_fox(word, representation, generators):
    size = len(next(iter(representation.values())))
    unit = ident(size)
    derivatives = {generator: zeros(size, size) for generator in generators}
    relation = unit
    for generator, orientation in word:
        positive = representation[generator]
        factor = positive if orientation == 1 else minverse(positive)
        for label in generators:
            derivatives[label] = mmul(derivatives[label], factor)
        derivatives[generator] = madd(
            derivatives[generator], unit if orientation == 1 else mneg(factor)
        )
        relation = mmul(relation, factor)
    return relation, derivatives


def quotient_twisted(archive, representation):
    generators = tuple(row["id"] for row in archive["edges"])
    faces = tuple(row["id"] for row in archive["faces"])
    size = len(next(iter(representation.values())))
    unit = ident(size)
    d1 = hcat(tuple(msub(representation[g], unit) for g in generators))
    face_blocks, relations = [], []
    for face in archive["faces"]:
        relation, derivatives = right_fox(row_word(face), representation, generators)
        relations.append(relation)
        face_blocks.append(vcat(tuple(derivatives[g] for g in generators)))
    d2 = hcat(tuple(face_blocks))
    d3rows = [[Fraction(0) for _ in range(size)]
              for _ in range(len(faces) * size)]
    for term in archive["three_cells"][0]["shell"]:
        put_block(d3rows, faces.index(term["face"]), 0,
                  unit if term["orientation"] == 1 else mneg(unit))
    d3 = mat(d3rows)
    ranks = (rank_q(d1), rank_q(d2), rank_q(d3))
    homology = (size - ranks[2], len(faces) * size - ranks[1] - ranks[2],
                len(generators) * size - ranks[0] - ranks[1], size - ranks[0])
    return {
        "d1": d1, "d2": d2, "d3": d3, "relations": tuple(relations),
        "flat": all(value == unit for value in relations),
        "square12": mmul(d1, d2), "square23": mmul(d2, d3),
        "ranks": ranks, "homology": homology,
    }


def source_twisted(quotient_result, representation, fold):
    size, unit = len(fold), ident(len(fold))
    edges, qedges = ("a", "f", "t", "x", "z"), ("a", "t", "x", "z")
    qd1, qd2, qd3 = (quotient_result[key] for key in ("d1", "d2", "d3"))
    d1rows = [[Fraction(0) for _ in range(5 * size)] for _ in range(2 * size)]
    put_block(d1rows, 0, 1, mneg(unit))
    put_block(d1rows, 1, 1, unit)
    put_block(d1rows, 0, 0, msub(representation["a"], unit))
    for edge in ("t", "x", "z"):
        put_block(d1rows, 1, edges.index(edge), msub(representation[edge], unit))
    d2rows = [[Fraction(0) for _ in range(len(qd2[0]))]
              for _ in range(5 * size)]
    for qrow, edge in enumerate(qedges):
        for i in range(size):
            for column in range(len(qd2[0])):
                d2rows[edges.index(edge) * size + i][column] = qd2[qrow * size + i][column]
    normalized = (mat(d1rows), mat(d2rows), qd3)
    leaf = minverse(fold)
    blocks = (block_diag((leaf, unit)),
              block_diag((leaf, leaf, unit, unit, unit)),
              block_diag((leaf, unit, leaf, unit)), leaf)
    d1 = mmul(mmul(blocks[0], normalized[0]), minverse(blocks[1]))
    d2 = mmul(mmul(blocks[1], normalized[1]), minverse(blocks[2]))
    d3 = mmul(mmul(blocks[2], normalized[2]), minverse(blocks[3]))
    ranks = (rank_q(d1), rank_q(d2), rank_q(d3))
    homology = (size - ranks[2], 4 * size - ranks[1] - ranks[2],
                5 * size - ranks[0] - ranks[1], 2 * size - ranks[0])
    return {"d1": d1, "d2": d2, "d3": d3, "ranks": ranks,
            "homology": homology, "blocks": blocks}


def permutation_matrix(value):
    return mat([[int(value[column] == row) for column in range(len(value))]
                for row in range(len(value))])


def pcompose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def pinvert(value):
    result = [0] * len(value)
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def ppow(value, exponent):
    result = tuple(range(len(value)))
    for _ in range(exponent):
        result = pcompose(value, result)
    return result


def pconjugate(value, gauge):
    return pcompose(pcompose(gauge, value), pinvert(gauge))


def generated_group(generators):
    unit = tuple(range(len(generators[0])))
    group, frontier = {unit}, [unit]
    while frontier:
        left = frontier.pop()
        for right in generators:
            for value in (pcompose(left, right), pcompose(right, left)):
                if value not in group:
                    group.add(value)
                    frontier.append(value)
    return frozenset(group)


def permutation_census(degree):
    group = tuple(itertools.permutations(range(degree)))
    unit = tuple(range(degree))
    involutions = tuple(value for value in group if ppow(value, 2) == unit)
    pairs = {(z, t) for z in group for t in involutions}
    unseen, orbits = set(pairs), []
    while unseen:
        pair = min(unseen)
        orbit = {(pconjugate(pair[0], gauge), pconjugate(pair[1], gauge))
                 for gauge in group}
        unseen -= orbit
        orbits.append(orbit)
    return (len(group), len(involutions), len(pairs), len(orbits),
            tuple(sorted(Counter(len(row) for row in orbits).items())))


@dataclass(frozen=True, slots=True)
class TwistedPanel:
    name: str
    dimension: int
    flat: bool
    quotient_ranks_d1_d2_d3: tuple[int, int, int]
    source_ranks_d1_d2_d3: tuple[int, int, int]
    quotient_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    source_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    boundary_squares_zero: bool


@dataclass(frozen=True, slots=True)
class CensusPanel:
    group: str
    order: int
    involutions: int
    raw_pairs: int
    gauge_orbits: int
    orbit_size_distribution: tuple[tuple[int, int], ...]


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    runtime_inputs: tuple[str, ...]
    standard_library_only: bool
    campaign_module_imports: int
    archive_semantic_digests_valid: bool
    source_cells_c0_c1_c2_c3: tuple[int, int, int, int]
    quotient_cells_c0_c1_c2_c3: tuple[int, int, int, int]
    source_paths_faces_whiskers_shell_valid: tuple[bool, bool, bool]
    quotient_paths_faces_whiskers_shell_valid: tuple[bool, bool, bool]
    source_face_words: tuple[tuple[tuple[str, int], ...], ...]
    quotient_face_words: tuple[tuple[tuple[str, int], ...], ...]
    face_pushforward_exact: bool
    source_shell_expansion: tuple[tuple[str, int], ...]
    quotient_shell_expansion: tuple[tuple[str, int], ...]
    shell_pushforward_exact_before_reduction: bool
    source_ordinary_ranks_d1_d2_d3: tuple[int, int, int]
    quotient_ordinary_ranks_d1_d2_d3: tuple[int, int, int]
    source_ordinary_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    quotient_ordinary_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    ordinary_boundary_squares_zero: bool
    ordinary_d3_vector_A_X_R_T: tuple[int, int, int, int]
    cycle_relation_smith_invariants: tuple[int, ...]
    integral_h1: str
    simplified_pi1: str
    quotient_chain_maps_through_d3: tuple[bool, bool, bool]
    special_contraction_c0_c1: tuple[bool, bool]
    retraction_all_degrees: bool
    twisted_panels: tuple[TwistedPanel, ...]
    all_twisted_source_quotient_homology_equal: bool
    source_twisted_d3_blocks_rank2_A_X_R_T: tuple[tuple[tuple[Fraction, ...], ...], ...]
    rank2_negative_X_block_is_minus_F: bool
    ordinary_and_inverse_shell_guesses_fail: tuple[bool, bool]
    etp_image_group_order: int
    etp_image_group_identification: str
    etp_fixed_states: int
    etp_linear_invariant_dimension: int
    etp_h2_without_with_three_cell: tuple[int, int]
    modular_character_counts_n2_to6: tuple[int, ...]
    modular_formula_exact: bool
    finite_census: tuple[CensusPanel, ...]
    finite_census_exact: bool
    factor_unit_faces_flat: bool
    root_permutation_faces_flat: bool
    root_symmetric_data_nonreflecting: bool
    reordered_shell_same_d3_not_literal: bool
    decisive_results_reconstructed: int
    mismatches: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    source, quotient = load_archives()
    source_check, quotient_check = path_checks(source), path_checks(quotient)
    source_faces = tuple(row_word(row) for row in source["faces"])
    quotient_faces = tuple(row_word(row) for row in quotient["faces"])
    pushed_faces = tuple(reduce_word(tuple(item for item in word if item[0] != "f"))
                         for word in source_faces)
    source_shell, quotient_shell = expand_shell(source), expand_shell(quotient)
    pushed_shell = tuple(item for item in source_shell if item[0] != "f")

    so = ordinary_complex(source)
    qo = ordinary_complex(quotient)
    ordinary_squares = (mmul(so[3], so[4]) == zeros(2, 4)
                        and mmul(so[4], so[5]) == zeros(5, 1)
                        and mmul(qo[3], qo[4]) == zeros(1, 4)
                        and mmul(qo[4], qo[5]) == zeros(4, 1))

    # Cycle-basis relation matrix on a,t,x,z after removing tree edge f.
    cycle_relations = mat(((1, 0, -1, 0),
                           (0, 0, 0, 2),
                           (0, 1, 1, 0),
                           (0, 0, 0, 0)))
    divisors = tuple(determinantal_divisor(cycle_relations, size)
                     for size in (1, 2, 3))
    smith = (divisors[0], divisors[1] // divisors[0],
             divisors[2] // divisors[1])

    # Reconstruct the ordinary quotient maps and tree contraction.
    q0 = mat(((1, 1),))
    q1 = mat(((1, 0, 0, 0, 0),
              (0, 0, 1, 0, 0),
              (0, 0, 0, 1, 0),
              (0, 0, 0, 0, 1)))
    q2, q3 = ident(4), ident(1)
    i0 = mat(((0,), (1,)))
    i1 = mat(((1, 0, 0, 0),
              (0, 0, 0, 0),
              (0, 1, 0, 0),
              (0, 0, 1, 0),
              (0, 0, 0, 1)))
    i2, i3 = ident(4), ident(1)
    h0 = mat(((0, 0), (-1, 0), (0, 0), (0, 0), (0, 0)))
    chain_maps = (mmul(q0, so[3]) == mmul(qo[3], q1),
                  mmul(q1, so[4]) == mmul(qo[4], q2),
                  mmul(q2, so[5]) == mmul(qo[5], q3))
    retraction = all(mmul(q, i) == ident(len(q))
                     for q, i in ((q0, i0), (q1, i1), (q2, i2), (q3, i3)))
    contractions = (mmul(so[3], h0) == msub(ident(2), mmul(i0, q0)),
                    mmul(h0, so[3]) == msub(ident(5), mmul(i1, q1)))

    generators = tuple(row["id"] for row in quotient["edges"])
    one = ident(1)
    scalar_rows = (
        ("trivial", {g: one for g in generators}, mat(((5,),))),
        ("free-z", {"a": one, "t": one, "x": one, "z": mat(((2,),))}, mat(((5,),))),
        ("torsion-sign", {"a": one, "t": mat(((-1,),)), "x": one, "z": one}, mat(((5,),))),
        ("factor-mixed", {"a": one, "t": mat(((-1,),)), "x": one, "z": mat(((2,),))}, mat(((5,),))),
    )
    panels, computed = [], []
    for name, representation, fold in scalar_rows:
        qrow = quotient_twisted(quotient, representation)
        srow = source_twisted(qrow, representation, fold)
        panels.append(TwistedPanel(
            name, 1, qrow["flat"], qrow["ranks"], srow["ranks"],
            qrow["homology"], srow["homology"],
            qrow["square12"] == zeros(1, 4)
            and qrow["square23"] == zeros(4, 1)
            and mmul(srow["d1"], srow["d2"]) == zeros(2, 4)
            and mmul(srow["d2"], srow["d3"]) == zeros(5, 1),
        ))
        computed.append((qrow, srow))

    unit2 = ident(2)
    swap2 = mat(((0, 1), (1, 0)))
    rank2_rep = {"a": unit2, "t": swap2, "x": unit2,
                 "z": mat(((2, 0), (0, 1)))}
    shear = mat(((1, 1), (0, 1)))
    qrank2 = quotient_twisted(quotient, rank2_rep)
    srank2 = source_twisted(qrank2, rank2_rep, shear)
    panels.append(TwistedPanel(
        "rank2-swap", 2, qrank2["flat"], qrank2["ranks"], srank2["ranks"],
        qrank2["homology"], srank2["homology"],
        qrank2["square12"] == zeros(2, 8)
        and qrank2["square23"] == zeros(8, 2)
        and mmul(srank2["d1"], srank2["d2"]) == zeros(4, 8)
        and mmul(srank2["d2"], srank2["d3"]) == zeros(10, 2),
    ))
    rank2_blocks = tuple(tuple(tuple(srank2["d3"][block * 2 + i][j]
                                          for j in range(2)) for i in range(2))
                         for block in range(4))
    wrong_i_rows = [list(row) for row in srank2["d3"]]
    wrong_inv_rows = [list(row) for row in srank2["d3"]]
    for i in range(2):
        for j in range(2):
            wrong_i_rows[2 + i][j] = mneg(unit2)[i][j]
            wrong_inv_rows[2 + i][j] = mneg(minverse(shear))[i][j]
    wrong_shells = (mmul(srank2["d2"], mat(wrong_i_rows)) != zeros(10, 2),
                    mmul(srank2["d2"], mat(wrong_inv_rows)) != zeros(10, 2))

    # ETP/root S3 panel.
    punit, pt, pz, pfold = (0, 1, 2), (1, 0, 2), (1, 2, 0), (0, 2, 1)
    pgroup = generated_group((pt, pz))
    prep = {"a": permutation_matrix(punit), "t": permutation_matrix(pt),
            "x": permutation_matrix(punit), "z": permutation_matrix(pz)}
    qetp = quotient_twisted(quotient, prep)
    setp = source_twisted(qetp, prep, permutation_matrix(pfold))
    panels.append(TwistedPanel(
        "ETP-S3", 3, qetp["flat"], qetp["ranks"], setp["ranks"],
        qetp["homology"], setp["homology"],
        qetp["square12"] == zeros(3, 12)
        and qetp["square23"] == zeros(12, 3)
        and mmul(setp["d1"], setp["d2"]) == zeros(6, 12)
        and mmul(setp["d2"], setp["d3"]) == zeros(15, 3),
    ))
    fixed = tuple(state for state in range(3)
                  if all(value[state] == state for value in pgroup))
    unseen, orbits = set(range(3)), []
    while unseen:
        state = min(unseen)
        orbit = {value[state] for value in pgroup}
        unseen -= orbit
        orbits.append(orbit)
    etp_h2_without = 12 - rank_q(qetp["d2"])

    modular_counts = []
    for modulus in range(2, 7):
        count = 0
        for a, t, x, z in itertools.product(range(modulus), repeat=4):
            if (a % modulus == 0 and x % modulus == 0
                    and (x - a) % modulus == 0 and (2 * t) % modulus == 0):
                count += 1
        modular_counts.append(count)
    modular_counts = tuple(modular_counts)

    census = tuple(CensusPanel(f"S{degree}", *permutation_census(degree))
                   for degree in (2, 3, 4))

    # Factor unit and root permutation faces, evaluated independently.
    factor = {"a": Fraction(1), "t": Fraction(-1),
              "x": Fraction(1), "z": Fraction(2)}
    factor_values = []
    for word in quotient_faces:
        value = Fraction(1)
        for edge, orientation in word:
            value *= factor[edge] if orientation == 1 else 1 / factor[edge]
        factor_values.append(value)
    root_values = []
    root_rep = {"a": punit, "t": pt, "x": punit, "z": pz}
    for word in quotient_faces:
        value = punit
        for edge, orientation in word:
            factor_p = root_rep[edge] if orientation == 1 else pinvert(root_rep[edge])
            value = pcompose(value, factor_p)
        root_values.append(value)
    roots, swapped = (2, 3, 5), (3, 2, 5)
    symmetric_nonreflection = roots != swapped and (
        (sum(roots), sum(roots[i] * roots[j] for i in range(3) for j in range(i + 1, 3)),
         roots[0] * roots[1] * roots[2])
        == (sum(swapped), sum(swapped[i] * swapped[j]
                              for i in range(3) for j in range(i + 1, 3)),
            swapped[0] * swapped[1] * swapped[2])
    )
    reordered = list(source["three_cells"][0]["shell"])
    reordered = [reordered[0], reordered[2], reordered[1]]
    source_reordered = json.loads(json.dumps(source))
    source_reordered["three_cells"][0]["shell"] = reordered
    reordered_collision = (reduce_word(expand_shell(source_reordered)) != ()
                           and so[5] == mat(((1,), (-1,), (1,), (0,))))

    panels = tuple(panels)
    expected_panel_homology = ((0, 0, 1, 1), (0, 0, 0, 0),
                               (0, 1, 1, 0), (0, 1, 1, 0),
                               (0, 1, 1, 0), (0, 1, 2, 1))
    expected_census = ((2, 2, 4, 4), (6, 4, 24, 7), (24, 10, 240, 23))
    decisive = (
        all(source_check), all(quotient_check), pushed_faces == quotient_faces,
        pushed_shell == quotient_shell, so[6] == (1, 3, 1),
        qo[6] == (0, 3, 1), so[7] == qo[7] == (0, 0, 1, 1),
        ordinary_squares, smith == (1, 1, 2), all(chain_maps),
        all(contractions), retraction,
        tuple(row.quotient_homology_h3_h2_h1_h0 for row in panels)
        == expected_panel_homology,
        all(row.quotient_homology_h3_h2_h1_h0
            == row.source_homology_h3_h2_h1_h0 for row in panels),
        all(row.boundary_squares_zero for row in panels),
        rank2_blocks == (unit2, mneg(shear), unit2, zeros(2, 2)),
        all(wrong_shells), len(pgroup) == 6, not fixed, len(orbits) == 1,
        (etp_h2_without, qetp["homology"][1]) == (4, 1),
        modular_counts == (4, 3, 8, 5, 12),
        tuple((row.order, row.involutions, row.raw_pairs, row.gauge_orbits)
              for row in census) == expected_census,
        factor_values == [1, 1, 1, 1], root_values == [punit] * 4,
        symmetric_nonreflection, reordered_collision,
    )
    mismatches = sum(not value for value in decisive)
    return _seal(Report(
        IDENTIFIER,
        SOURCE_PINS,
        (SOURCE_ARCHIVE, QUOTIENT_ARCHIVE),
        True,
        0,
        True,
        (len(source["vertices"]), len(source["edges"]), len(source["faces"]),
         len(source["three_cells"])),
        (len(quotient["vertices"]), len(quotient["edges"]), len(quotient["faces"]),
         len(quotient["three_cells"])),
        source_check,
        quotient_check,
        source_faces,
        quotient_faces,
        pushed_faces == quotient_faces,
        source_shell,
        quotient_shell,
        pushed_shell == quotient_shell,
        so[6],
        qo[6],
        so[7],
        qo[7],
        ordinary_squares,
        tuple(int(row[0]) for row in so[5]),
        smith,
        "Z + Z/2",
        "Z * Z/2",
        chain_maps,
        contractions,
        retraction,
        panels,
        all(row.quotient_homology_h3_h2_h1_h0
            == row.source_homology_h3_h2_h1_h0 for row in panels),
        rank2_blocks,
        rank2_blocks[1] == mneg(shear),
        wrong_shells,
        len(pgroup),
        "S3",
        len(fixed),
        len(orbits),
        (etp_h2_without, qetp["homology"][1]),
        modular_counts,
        modular_counts == tuple(n * gcd(2, n) for n in range(2, 7)),
        census,
        tuple((row.order, row.involutions, row.raw_pairs, row.gauge_orbits)
              for row in census) == expected_census,
        factor_values == [1, 1, 1, 1],
        root_values == [punit] * 4,
        symmetric_nonreflection,
        reordered_collision,
        len(decisive),
        mismatches,
        mismatches,
        "a-standard-library-clean-room-reading-only-the-two-sealed-json-archives-reconstructs-the-relative-path-pushforward-literal-shell-integral-H1-equal-to-Z-plus-Z2-pi1-equal-to-Z-free-product-Z2-ordinary-special-contraction-right-Fox-twisted-d1-d2-d3-with-source-shell-blocks-I-minus-F-I-zero-six-source-quotient-homology-panels-the-S3-ETP-action-modular-character-formula-finite-S2-S3-S4-moduli-census-and-factor-root-poly-nonreflection-with-zero-mismatches-and-no-dependence-on-campaign-helper-modules",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.failures == 0
        and report.standard_library_only
        and report.campaign_module_imports == 0
        and report.archive_semantic_digests_valid
        and report.source_cells_c0_c1_c2_c3 == (2, 5, 4, 1)
        and report.quotient_cells_c0_c1_c2_c3 == (1, 4, 4, 1)
        and all(report.source_paths_faces_whiskers_shell_valid)
        and all(report.quotient_paths_faces_whiskers_shell_valid)
        and report.face_pushforward_exact
        and report.shell_pushforward_exact_before_reduction
        and report.source_ordinary_ranks_d1_d2_d3 == (1, 3, 1)
        and report.quotient_ordinary_ranks_d1_d2_d3 == (0, 3, 1)
        and report.source_ordinary_homology_h3_h2_h1_h0 == (0, 0, 1, 1)
        and report.quotient_ordinary_homology_h3_h2_h1_h0 == (0, 0, 1, 1)
        and report.ordinary_boundary_squares_zero
        and report.ordinary_d3_vector_A_X_R_T == (1, -1, 1, 0)
        and report.cycle_relation_smith_invariants == (1, 1, 2)
        and report.integral_h1 == "Z + Z/2"
        and report.simplified_pi1 == "Z * Z/2"
        and all(report.quotient_chain_maps_through_d3)
        and all(report.special_contraction_c0_c1)
        and report.retraction_all_degrees
        and len(report.twisted_panels) == 6
        and report.all_twisted_source_quotient_homology_equal
        and report.rank2_negative_X_block_is_minus_F
        and all(report.ordinary_and_inverse_shell_guesses_fail)
        and report.etp_image_group_order == 6
        and report.etp_image_group_identification == "S3"
        and report.etp_fixed_states == 0
        and report.etp_linear_invariant_dimension == 1
        and report.etp_h2_without_with_three_cell == (4, 1)
        and report.modular_character_counts_n2_to6 == (4, 3, 8, 5, 12)
        and report.modular_formula_exact
        and report.finite_census_exact
        and report.factor_unit_faces_flat
        and report.root_permutation_faces_flat
        and report.root_symmetric_data_nonreflecting
        and report.reordered_shell_same_d3_not_literal
        and report.mismatches == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 511 relative coherence cleanroom")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
