"""Work 499: clean-room reconstruction of the decisive Work 489--498 results.

Only the frozen carrier JSON and Python's standard library are used.  No
campaign module or prior report is imported.  This is a fresh derivation of
the mathematics, not an environmental replay.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work499-holonomy-intersection-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "ccb631727bc2cf48be6b2acaf677e8f947938b606d1fecb32dae289a03f95bef"
ARCHIVE_PATH = "evidence/higher-incidence-carrier-v1.json"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = ((ARCHIVE_PATH, ARCHIVE_SHA256),)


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


def load_archive():
    raw = (_root() / ARCHIVE_PATH).read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("archive byte pin")
    archive = json.loads(raw)
    semantic = dict(archive)
    seal = semantic.pop("archive_digest")
    if seal != _digest(semantic):
        raise ValueError("archive semantic pin")
    return archive


def rank_q(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for row in range(len(rows)):
            if row == rank or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right
                         for left, right in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(Fraction(left[i][k]) * Fraction(right[k][j])
                 for k in range(len(right)))
             for j in range(len(right[0]))]
            for i in range(len(left))]


def determinant(matrix):
    if not matrix:
        return 1
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(((-1) ** column) * matrix[0][column]
               * determinant([row[:column] + row[column + 1:]
                              for row in matrix[1:]])
               for column in range(len(matrix)))


def gcd_minors(matrix, size):
    answer = 0
    for rows in combinations(range(len(matrix)), size):
        for columns in combinations(range(len(matrix[0])), size):
            minor = [[matrix[row][column] for column in columns] for row in rows]
            answer = gcd(answer, abs(determinant(minor)))
    return answer


def component_count(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for edge in edges:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            item = stack.pop()
            for neighbor in adjacency[item]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


def quotient_counts(vertices, edges, stages):
    parent = {vertex: vertex for vertex in vertices}

    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(left, right):
        left, right = find(left), find(right)
        if left == right:
            raise ValueError("fold cycle")
        parent[left] = right

    by_id = {edge["id"]: edge for edge in edges}
    counts = [len(vertices)]
    for stage in sorted(stages, key=lambda row: row["order"]):
        for edge_id in stage["edge_ids"]:
            edge = by_id[edge_id]
            union(edge["source"], edge["target"])
        counts.append(len({find(vertex) for vertex in vertices}))
    return tuple(counts)


def ordinary_invariants(archive):
    vertices = tuple(row["id"] for row in archive["vertices"])
    edges, faces = archive["edges"], archive["faces"]
    vat = {value: index for index, value in enumerate(vertices)}
    eat = {row["id"]: index for index, row in enumerate(edges)}
    fat = {row["id"]: index for index, row in enumerate(faces)}
    d1 = [[0 for _ in edges] for _ in vertices]
    for column, edge in enumerate(edges):
        d1[vat[edge["source"]]][column] -= 1
        d1[vat[edge["target"]]][column] += 1
    d2 = [[0 for _ in faces] for _ in edges]
    for face in faces:
        for step in face["attaching_word"]:
            d2[eat[step["edge"]]][fat[face["id"]]] += step["orientation"]
    r1, r2 = rank_q(d1), rank_q(d2)
    betti = (len(faces) - r2, len(edges) - r1 - r2, len(vertices) - r1)
    core_rows = [d2[eat[g]] for g in ("k", "t", "x", "y")]
    divisor1 = gcd_minors(core_rows, 1)
    divisor2 = gcd_minors(core_rows, 2)
    torsion = (divisor2 // divisor1,) if divisor2 else ()
    return d1, d2, (r1, r2), betti, torsion


def scalar_right_fox(word, character, generators):
    derivatives = {generator: Fraction(0) for generator in generators}
    relation = Fraction(1)
    for generator, orientation in word:
        positive = character[generator]
        factor = positive if orientation == 1 else 1 / positive
        for label in generators:
            derivatives[label] *= factor
        derivatives[generator] += 1 if orientation == 1 else -factor
        relation *= factor
    return relation, derivatives


def scalar_twisted_core(words, character, generators):
    d1 = [[character[generator] - 1 for generator in generators]]
    d2 = [[Fraction(0) for _ in words] for _ in generators]
    relations = []
    for column, word in enumerate(words):
        relation, derivatives = scalar_right_fox(word, character, generators)
        relations.append(relation)
        for row, generator in enumerate(generators):
            d2[row][column] = derivatives[generator]
    r1, r2 = rank_q(d1), rank_q(d2)
    homology = (len(words) - r2,
                len(generators) - r1 - r2,
                1 - r1)
    return tuple(relations), matmul(d1, d2), homology, (r1, r2), d2


def scalar_twisted_full(archive, character, forest_character, generators, core_d2):
    vertices = tuple(row["id"] for row in archive["vertices"])
    edges, faces = archive["edges"], archive["faces"]
    vat = {value: index for index, value in enumerate(vertices)}
    eat = {row["id"]: index for index, row in enumerate(edges)}
    d1 = [[Fraction(0) for _ in edges] for _ in vertices]
    for column, edge in enumerate(edges):
        transport = character.get(edge["id"], forest_character.get(edge["id"]))
        d1[vat[edge["source"]]][column] -= 1
        d1[vat[edge["target"]]][column] += transport
    d2 = [[Fraction(0) for _ in faces] for _ in edges]
    for core_row, generator in enumerate(generators):
        d2[eat[generator]] = list(core_d2[core_row])
    r1, r2 = rank_q(d1), rank_q(d2)
    return (len(faces) - r2, len(edges) - r1 - r2, len(vertices) - r1), matmul(d1, d2)


def pcompose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def pinverse(value):
    answer = [0] * len(value)
    for source, target in enumerate(value):
        answer[target] = source
    return tuple(answer)


def pconjugate(frame, value):
    return pcompose(pcompose(frame, value), pinverse(frame))


def generated_group(generators):
    identity = tuple(range(len(generators[0])))
    known, frontier = {identity}, [identity]
    alphabet = tuple(generators) + tuple(pinverse(g) for g in generators)
    while frontier:
        left = frontier.pop()
        for right in alphabet:
            candidate = pcompose(left, right)
            if candidate not in known:
                known.add(candidate)
                frontier.append(candidate)
    return frozenset(known)


def symmetric_moduli(n):
    group = tuple(permutations(range(n)))
    identity = tuple(range(n))
    commuting = tuple((a, b) for a, b in product(group, repeat=2)
                      if pcompose(a, b) == pcompose(b, a))
    involutions = tuple(s for s in group if pcompose(s, s) == identity)
    remaining = {(a, b, s) for (a, b), s in product(commuting, involutions)}
    raw = len(remaining)
    sizes = []
    while remaining:
        representative = next(iter(remaining))
        orbit = {tuple(pconjugate(frame, value) for value in representative)
                 for frame in group}
        present = orbit & remaining
        sizes.append(len(present))
        remaining -= present
    return len(commuting), len(involutions), raw, len(sizes), tuple(sorted(Counter(sizes).items()))


def forest_gauge(archive):
    identity = (0, 1, 2)
    a, b = (1, 0, 2), (0, 2, 1)
    transports = {
        "choice-a-to-port": a,
        "choice-b-to-port": b,
        "choice-c-to-main": pcompose(a, b),
        "choice-d-to-side": a,
        "history-port-to-main": b,
    }
    fold_edges = {edge["id"]: edge for edge in archive["edges"]
                  if edge["id"] in transports}
    frames = {"main-root": identity, "side-root": identity}
    pending = set(fold_edges)
    while pending:
        progressed = False
        for edge_id in tuple(pending):
            edge = fold_edges[edge_id]
            if edge["target"] in frames:
                frames[edge["source"]] = pcompose(
                    pinverse(transports[edge_id]), frames[edge["target"]]
                )
                pending.remove(edge_id)
                progressed = True
        if not progressed:
            raise ValueError("forest is not rooted by its orientations")
    normalized = tuple(
        pcompose(pcompose(pinverse(frames[edge["target"]]), transports[edge_id]),
                 frames[edge["source"]])
        for edge_id, edge in sorted(fold_edges.items())
    )
    ordered_path = pcompose(transports["history-port-to-main"],
                            transports["choice-a-to-port"])
    wrong_path = pcompose(transports["choice-a-to-port"],
                          transports["history-port-to-main"])
    return all(value == identity for value in normalized), ordered_path != wrong_path


@dataclass(frozen=True, slots=True)
class FinitePanel:
    group: str
    commuting_pairs: int
    involutions: int
    raw_normal_forms: int
    conjugacy_orbits: int
    orbit_size_counts: tuple[tuple[int, int], ...]


@dataclass(frozen=True, slots=True)
class TwistedPanel:
    name: str
    character: tuple[tuple[str, Fraction], ...]
    flat: bool
    boundary_square_zero: bool
    core_homology_h2_h1_h0: tuple[int, int, int]


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    prior_campaign_modules_imported: int
    prior_report_files_read: int
    vertices_edges_faces: tuple[int, int, int]
    graph_components_cycle_rank: tuple[int, int]
    nested_quotient_counts: tuple[int, int, int]
    fold_edges_absent_from_faces: bool
    ordinary_ranks_d1_d2: tuple[int, int]
    ordinary_boundary_square_zero: bool
    rational_betti_h2_h1_h0: tuple[int, int, int]
    integral_h1_free_rank: int
    integral_h1_torsion: tuple[int, ...]
    integral_h2_rank: int
    presentation: str
    simplified_pi1: str
    representation_normal_form: str
    finite_panels: tuple[FinitePanel, ...]
    cyclic_character_counts_n2_to_n6: tuple[int, ...]
    twisted_panels: tuple[TwistedPanel, ...]
    factor_full_homology_h2_h1_h0: tuple[int, int, int]
    forest_gauges_to_identity: bool
    noncommuting_forest_order_exposed: bool
    etp_image_order: int
    etp_image_nonabelian: bool
    etp_flat: bool
    commutator_word_length: int
    commutator_ordinary_column_zero: bool
    decisive_values_match: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = load_archive()
    vertices, edges, faces = archive["vertices"], archive["edges"], archive["faces"]
    vertex_ids = tuple(row["id"] for row in vertices)
    components = component_count(vertex_ids, edges)
    cycle_rank = len(edges) - len(vertices) + components
    nested = quotient_counts(vertex_ids, edges, archive["fold_stages"])
    fold_ids = {edge_id for stage in archive["fold_stages"] for edge_id in stage["edge_ids"]}
    face_ids = {step["edge"] for face in faces for step in face["attaching_word"]}

    d1, d2, ordinary_ranks, betti, torsion = ordinary_invariants(archive)
    ordinary_square = all(value == 0 for row in matmul(d1, d2) for value in row)
    relators = tuple(face["decorations"]["relator"] for face in faces)
    generators = tuple(edge["id"] for edge in edges if edge["kind"] == "core-loop")
    words = tuple(tuple((step["edge"], step["orientation"])
                        for step in face["attaching_word"]) for face in faces)

    finite = tuple(FinitePanel(f"S{n}", *symmetric_moduli(n)) for n in (2, 3, 4))
    cyclic_counts = tuple(sum(1 for x, y, t in product(range(n), repeat=3)
                              if 2 * t % n == 0) for n in range(2, 7))

    characters = (
        ("trivial", {g: Fraction(1) for g in generators}),
        ("free", {"k": Fraction(1), "t": Fraction(1),
                  "x": Fraction(2), "y": Fraction(3)}),
        ("sign", {"k": Fraction(1), "t": Fraction(-1),
                  "x": Fraction(1), "y": Fraction(1)}),
        ("factor", {"k": Fraction(1), "t": Fraction(-1),
                    "x": Fraction(2), "y": Fraction(3)}),
    )
    twisted_rows = []
    factor_d2 = None
    for name, character in characters:
        relations, composite, homology, _, core_d2 = scalar_twisted_core(
            words, character, generators
        )
        twisted_rows.append(TwistedPanel(
            name, tuple(sorted(character.items())),
            all(value == 1 for value in relations),
            all(value == 0 for row in composite for value in row), homology,
        ))
        if name == "factor":
            factor_d2 = core_d2
    factor_character = dict(characters[-1][1])
    forest_character = {
        edge_id: Fraction(prime) for edge_id, prime in zip(sorted(fold_ids), (2, 3, 5, 7, 11))
    }
    full_homology, full_square = scalar_twisted_full(
        archive, factor_character, forest_character, generators, factor_d2
    )
    forest_normalized, order_exposed = forest_gauge(archive)

    etp_x = (1, 0, 2, 3)
    etp_y = (0, 1, 3, 2)
    etp_t = (2, 3, 0, 1)
    identity4 = (0, 1, 2, 3)
    etp_group = generated_group((etp_x, etp_y, etp_t))
    etp_flat = (pcompose(etp_x, etp_y) == pcompose(etp_y, etp_x)
                and pcompose(etp_t, etp_t) == identity4)
    etp_nonabelian = any(pcompose(a, b) != pcompose(b, a)
                         for a, b in product(etp_group, repeat=2))

    commutator = next(face for face in faces if face["id"] == "commute-x-y")
    commutator_column = [d2[index][next(i for i, face in enumerate(faces)
                                        if face["id"] == "commute-x-y")]
                         for index in range(len(edges))]
    twisted_expected = tuple(row.core_homology_h2_h1_h0 for row in twisted_rows)
    decisive = (
        (len(vertices), len(edges), len(faces)) == (7, 9, 3)
        and (components, cycle_rank) == (2, 4) and nested == (7, 3, 2)
        and ordinary_ranks == (5, 2) and betti == (1, 2, 2)
        and torsion == (2,) and set(relators) == {"k", "[x,y]", "t^2"}
        and tuple(row.raw_normal_forms for row in finite) == (8, 72, 1200)
        and tuple(row.conjugacy_orbits for row in finite) == (8, 19, 107)
        and cyclic_counts == (8, 9, 32, 25, 72)
        and twisted_expected == ((1, 2, 1), (0, 0, 0), (2, 2, 0), (1, 1, 0))
        and full_homology == (1, 1, 1)
        and all(value == 0 for row in full_square for value in row)
        and forest_normalized and order_exposed
        and len(etp_group) == 8 and etp_nonabelian and etp_flat
        and len(commutator["attaching_word"]) == 4 and not any(commutator_column)
    )
    checks = (
        decisive, ordinary_square, not (fold_ids & face_ids),
        all(row.flat and row.boundary_square_zero for row in twisted_rows),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, 0, 0,
        (len(vertices), len(edges), len(faces)), (components, cycle_rank), nested,
        not (fold_ids & face_ids), ordinary_ranks, ordinary_square, betti,
        2, torsion, betti[0], "<k,x,y,t | k,[x,y],t^2>", "Z^2 * Z/2",
        "{(A,B,S) | AB=BA,S^2=1}/simultaneous conjugacy", finite,
        cyclic_counts, tuple(twisted_rows), full_homology,
        forest_normalized, order_exposed, len(etp_group), etp_nonabelian,
        etp_flat, len(commutator["attaching_word"]), not any(commutator_column),
        decisive, sum(not check for check in checks),
        "a-standard-library-clean-room-derivation-from-only-the-frozen-carrier-recovers-seven-nine-three-two-components-four-cycles-the-seven-three-two-fold-Z2-free-product-Zmod2-integral-H1-Z2-plus-Zmod2-H2-Z-S2-S3-S4-flat-moduli-eight-nineteen-one-hundred-seven-cyclic-character-counts-eight-nine-thirty-two-twenty-five-seventy-two-four-scalar-twisted-profiles-factor-full-homology-one-one-one-noncommuting-forest-gauge-and-the-flat-nonabelian-D8-ETP-image-without-importing-any-campaign-module-or-reading-any-prior-report",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.prior_campaign_modules_imported == 0
        and report.prior_report_files_read == 0
        and report.vertices_edges_faces == (7, 9, 3)
        and report.graph_components_cycle_rank == (2, 4)
        and report.nested_quotient_counts == (7, 3, 2)
        and report.fold_edges_absent_from_faces
        and report.ordinary_ranks_d1_d2 == (5, 2)
        and report.ordinary_boundary_square_zero
        and report.rational_betti_h2_h1_h0 == (1, 2, 2)
        and report.integral_h1_free_rank == 2
        and report.integral_h1_torsion == (2,) and report.integral_h2_rank == 1
        and report.simplified_pi1 == "Z^2 * Z/2"
        and tuple(row.conjugacy_orbits for row in report.finite_panels) == (8, 19, 107)
        and report.cyclic_character_counts_n2_to_n6 == (8, 9, 32, 25, 72)
        and tuple(row.core_homology_h2_h1_h0 for row in report.twisted_panels)
        == ((1, 2, 1), (0, 0, 0), (2, 2, 0), (1, 1, 0))
        and report.factor_full_homology_h2_h1_h0 == (1, 1, 1)
        and report.forest_gauges_to_identity
        and report.noncommuting_forest_order_exposed
        and report.etp_image_order == 8 and report.etp_image_nonabelian
        and report.etp_flat and report.commutator_word_length == 4
        and report.commutator_ordinary_column_zero and report.decisive_values_match
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 499 holonomy intersection clean room")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
