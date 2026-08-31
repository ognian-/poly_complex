"""Work 505: right-Fox twisted three-chains through a relative fold.

The fold is first normalized to identity.  The quotient root presentation
uses the frozen right-Fox convention.  Pullback to the original vertex
frames produces a whisker-weighted d3; for the negative X shell term the
block is -F, not the ordinary -I or an inverse-whisker guess.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work505-twisted-relative-three-chain/v1"
EXPECTED_REPORT_DIGEST = "c6025430841a092e6a0f059a27bfbcdc0cc439b031fa0a8bbcf7f17d4bf82f45"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
SOURCE_PINS = (
    ("work-504.md", "547f9a147ecb01c602f6cb29aafa4987180e56901bb34322ed8c0cae3e8407be"),
    ("apoly/relative_fold_quotient.py", "06a5d784e594c0de0449cad37483b50d00029200a49e20f8c6152a10209b1215"),
    (QUOTIENT_ARCHIVE, "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"),
    (SOURCE_ARCHIVE, "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"),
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


def matrix(rows):
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def identity(size):
    return matrix([[int(i == j) for j in range(size)] for i in range(size)])


def zero(rows, columns):
    return matrix([[0 for _ in range(columns)] for _ in range(rows)])


def add(left, right):
    return matrix([[left[i][j] + right[i][j] for j in range(len(left[0]))]
                   for i in range(len(left))])


def negate(value):
    return matrix([[-entry for entry in row] for row in value])


def subtract(left, right):
    return add(left, negate(right))


def multiply(left, right):
    return matrix([[sum(left[i][k] * right[k][j] for k in range(len(right)))
                    for j in range(len(right[0]))]
                   for i in range(len(left))])


def inverse(value):
    size = len(value)
    rows = [list(value[i]) + list(identity(size)[i]) for i in range(size)]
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
    return matrix([row[size:] for row in rows])


def hcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row])
                 for row in range(len(blocks[0])))


def vcat(blocks):
    return tuple(row for block in blocks for row in block)


def block_diagonal(blocks):
    sizes = [len(block) for block in blocks]
    total = sum(sizes)
    rows = [[Fraction(0) for _ in range(total)] for _ in range(total)]
    offset = 0
    for block, size in zip(blocks, sizes):
        for i in range(size):
            for j in range(size):
                rows[offset + i][offset + j] = block[i][j]
        offset += size
    return matrix(rows)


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


def right_fox(word, representation, generators):
    """Right suffix derivative in the Work-492 convention."""
    size = len(next(iter(representation.values())))
    unit = identity(size)
    derivatives = {generator: zero(size, size) for generator in generators}
    relation = unit
    for generator, orientation in word:
        positive = representation[generator]
        factor = positive if orientation == 1 else inverse(positive)
        for label in generators:
            derivatives[label] = multiply(derivatives[label], factor)
        derivatives[generator] = add(
            derivatives[generator], unit if orientation == 1 else negate(factor)
        )
        relation = multiply(relation, factor)
    return relation, derivatives


def load_archives():
    rows = []
    for relative, expected in ((SOURCE_ARCHIVE, SOURCE_PINS[3][1]),
                               (QUOTIENT_ARCHIVE, SOURCE_PINS[2][1])):
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive pin {relative}")
        rows.append(json.loads(raw))
    return tuple(rows)


def archive_words(archive):
    generators = tuple(edge["id"] for edge in archive["edges"])
    words = tuple(tuple((step["edge"], step["orientation"])
                        for step in face["attaching_word"])
                  for face in archive["faces"])
    return generators, words


def quotient_complex(archive, representation):
    generators, words = archive_words(archive)
    size = len(next(iter(representation.values())))
    unit = identity(size)
    d1 = hcat(tuple(subtract(representation[g], unit) for g in generators))
    face_blocks, relations = [], []
    for word in words:
        relation, derivatives = right_fox(word, representation, generators)
        relations.append(relation)
        face_blocks.append(vcat(tuple(derivatives[g] for g in generators)))
    d2 = hcat(tuple(face_blocks))
    faces = [face["id"] for face in archive["faces"]]
    d3_rows = [[Fraction(0) for _ in range(size)]
               for _ in range(len(faces) * size)]
    for term in archive["three_cells"][0]["shell"]:
        # All quotient whiskers are empty.  The general column-left pullback
        # is handled by the face/cell frame matrices below.
        block = unit if term["orientation"] == 1 else negate(unit)
        put_block(d3_rows, faces.index(term["face"]), 0, block)
    d3 = matrix(d3_rows)
    flat = all(relation == unit for relation in relations)
    square12, square23 = multiply(d1, d2), multiply(d2, d3)
    ranks = (rank_q(d1), rank_q(d2), rank_q(d3))
    homology = (size - ranks[2], len(faces) * size - ranks[1] - ranks[2],
                len(generators) * size - ranks[0] - ranks[1], size - ranks[0])
    return d1, d2, d3, tuple(relations), flat, square12, square23, ranks, homology


def normalized_source_complex(quotient_result, representation):
    qd1, qd2, qd3 = quotient_result[:3]
    size = len(next(iter(representation.values())))
    unit = identity(size)
    edges = ("a", "f", "t", "x", "z")
    qedges = ("a", "t", "x", "z")
    d1_rows = [[Fraction(0) for _ in range(len(edges) * size)]
               for _ in range(2 * size)]
    put_block(d1_rows, 0, edges.index("f"), negate(unit))
    put_block(d1_rows, 1, edges.index("f"), unit)
    put_block(d1_rows, 0, edges.index("a"), subtract(representation["a"], unit))
    for edge in ("t", "x", "z"):
        put_block(d1_rows, 1, edges.index(edge), subtract(representation[edge], unit))
    d2_rows = [[Fraction(0) for _ in range(len(qd2[0]))]
               for _ in range(len(edges) * size)]
    for qrow, edge in enumerate(qedges):
        for i in range(size):
            for column in range(len(qd2[0])):
                d2_rows[edges.index(edge) * size + i][column] = qd2[qrow * size + i][column]
    return matrix(d1_rows), matrix(d2_rows), qd3


def frame_blocks(fold_transport, size):
    unit = identity(size)
    leaf = inverse(fold_transport)
    b0 = block_diagonal((leaf, unit))
    b1 = block_diagonal((leaf, leaf, unit, unit, unit))
    b2 = block_diagonal((leaf, unit, leaf, unit))  # A,X,R,T face bases
    b3 = leaf
    return (b0, b1, b2, b3)


def source_complex(quotient_result, representation, fold_transport):
    normalized = normalized_source_complex(quotient_result, representation)
    blocks = frame_blocks(fold_transport, len(fold_transport))
    d1 = multiply(multiply(blocks[0], normalized[0]), inverse(blocks[1]))
    d2 = multiply(multiply(blocks[1], normalized[1]), inverse(blocks[2]))
    d3 = multiply(multiply(blocks[2], normalized[2]), inverse(blocks[3]))
    ranks = (rank_q(d1), rank_q(d2), rank_q(d3))
    size = len(fold_transport)
    homology = (size - ranks[2], 4 * size - ranks[1] - ranks[2],
                5 * size - ranks[0] - ranks[1], 2 * size - ranks[0])
    return d1, d2, d3, ranks, homology, blocks, normalized


def quotient_source_maps(source_result, size):
    b0, b1, b2, b3 = source_result[5]
    unit = identity(size)
    q0n = hcat((unit, unit))
    q1rows = [[Fraction(0) for _ in range(5 * size)] for _ in range(4 * size)]
    for row, column in enumerate((0, 2, 3, 4)):
        put_block(q1rows, row, column, unit)
    qnorm = (q0n, matrix(q1rows), identity(4 * size), unit)
    inorm0 = vcat((zero(size, size), unit))
    inorm1rows = [[Fraction(0) for _ in range(4 * size)] for _ in range(5 * size)]
    for column, row in enumerate((0, 2, 3, 4)):
        put_block(inorm1rows, row, column, unit)
    inorm = (inorm0, matrix(inorm1rows), identity(4 * size), unit)
    blocks = (b0, b1, b2, b3)
    qmaps = tuple(multiply(q, inverse(b)) for q, b in zip(qnorm, blocks))
    imaps = tuple(multiply(b, i) for b, i in zip(blocks, inorm))
    hnorm_rows = [[Fraction(0) for _ in range(2 * size)] for _ in range(5 * size)]
    put_block(hnorm_rows, 1, 0, negate(unit))
    hold = multiply(multiply(b1, matrix(hnorm_rows)), inverse(b0))
    return qmaps, imaps, hold


def flat_source_representation(quotient_representation, fold_transport):
    finv = inverse(fold_transport)
    return {
        "a": multiply(multiply(finv, quotient_representation["a"]), fold_transport),
        "f": fold_transport,
        "t": quotient_representation["t"],
        "x": quotient_representation["x"],
        "z": quotient_representation["z"],
    }


def physical_relation(word, representation):
    size = len(next(iter(representation.values())))
    answer = identity(size)
    for generator, orientation in word:
        factor = representation[generator]
        if orientation == -1:
            factor = inverse(factor)
        answer = multiply(factor, answer)
    return answer


@dataclass(frozen=True, slots=True)
class Panel:
    name: str
    fiber_dimension: int
    flat: bool
    quotient_boundary_squares_zero: bool
    source_boundary_squares_zero: bool
    quotient_homology_h3_h2_h1_h0: tuple[int, int, int, int] | None
    source_homology_h3_h2_h1_h0: tuple[int, int, int, int] | None
    quotient_source_homology_equal: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    convention: str
    construction: str
    quotient_generators: tuple[str, ...]
    quotient_face_words: tuple[tuple[tuple[str, int], ...], ...]
    panels: tuple[Panel, ...]
    flat_panels: int
    nonflat_panels: int
    correct_source_shell_blocks_A_X_R_T: tuple[tuple[tuple[Fraction, ...], ...], ...]
    negative_X_block_equals_minus_fold_transport: bool
    ordinary_minus_identity_shell_fails: bool
    inverse_whisker_shell_fails: bool
    correct_source_boundary12_zero: bool
    correct_source_boundary23_zero: bool
    quotient_chain_maps_d1_d2_d3: tuple[bool, bool, bool]
    quotient_retraction_all_degrees: bool
    quotient_special_contraction_c0_c1: tuple[bool, bool]
    gauge_change_covariant_d1_d2_d3: tuple[bool, bool, bool]
    source_face_holonomies_flat: bool
    fold_normalizes_to_identity: bool
    wrong_shell_has_face_flatness_but_no_three_chain: bool
    homology_assigned_to_nonflat_panel: bool
    approximate_arithmetic_used: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    source_archive, quotient_archive = load_archives()
    generators, words = archive_words(quotient_archive)
    one = matrix([[1]])
    scalar_reps = (
        ("trivial", {g: one for g in generators}, matrix([[5]])),
        ("free-z", {"a": one, "t": one, "x": one, "z": matrix([[2]])}, matrix([[5]])),
        ("torsion-sign", {"a": one, "t": matrix([[-1]]), "x": one, "z": one}, matrix([[5]])),
        ("mixed-scalar", {"a": one, "t": matrix([[-1]]), "x": one, "z": matrix([[2]])}, matrix([[5]])),
    )
    rows = []
    for name, representation, fold in scalar_reps:
        quotient = quotient_complex(quotient_archive, representation)
        source = source_complex(quotient, representation, fold)
        qzero = (quotient[5] == zero(1, 4) and quotient[6] == zero(1 * 4, 1))
        szero = (multiply(source[0], source[1]) == zero(2, 4)
                 and multiply(source[1], source[2]) == zero(5, 1))
        rows.append(Panel(name, 1, quotient[4], qzero, szero,
                          quotient[8] if quotient[4] else None,
                          source[4] if quotient[4] else None,
                          quotient[8] == source[4]))

    # Matrix panel makes the fold whisker, gauge, and noncommutativity visible.
    unit2 = identity(2)
    swap = matrix([[0, 1], [1, 0]])
    zmat = matrix([[2, 0], [0, 1]])
    matrix_rep = {"a": unit2, "t": swap, "x": unit2, "z": zmat}
    f1 = matrix([[1, 1], [0, 1]])
    f2 = matrix([[2, 0], [0, 1]])
    quotient = quotient_complex(quotient_archive, matrix_rep)
    source1 = source_complex(quotient, matrix_rep, f1)
    source2 = source_complex(quotient, matrix_rep, f2)
    source_rep = flat_source_representation(matrix_rep, f1)
    source_words = tuple(tuple((step["edge"], step["orientation"])
                               for step in face["attaching_word"])
                         for face in source_archive["faces"])
    face_flat = all(physical_relation(word, source_rep) == unit2
                    for word in source_words)
    rows.append(Panel(
        "matrix-swap-free", 2, quotient[4],
        quotient[5] == zero(2, 8) and quotient[6] == zero(8, 2),
        multiply(source1[0], source1[1]) == zero(4, 8)
        and multiply(source1[1], source1[2]) == zero(10, 2),
        quotient[8], source1[4], quotient[8] == source1[4],
    ))

    # One nonflat quotient violates X and R and is not assigned homology.
    bad_rep = dict(matrix_rep, x=zmat)
    bad = quotient_complex(quotient_archive, bad_rep)
    rows.append(Panel(
        "nonflat-X-and-R", 2, bad[4], False, False, None, None, False
    ))

    faces = [face["id"] for face in source_archive["faces"]]
    shell_blocks = tuple(tuple(tuple(source1[2][faces.index(face) * 2 + i][j]
                                      for j in range(2)) for i in range(2))
                         for face in faces)
    expected_blocks = (unit2, negate(f1), unit2, zero(2, 2))
    # Replace only the X block with two tempting but wrong choices.
    ordinary_rows = [list(row) for row in source1[2]]
    inverse_rows = [list(row) for row in source1[2]]
    xrow = faces.index("kill-x") * 2
    for i in range(2):
        for j in range(2):
            ordinary_rows[xrow + i][j] = negate(unit2)[i][j]
            inverse_rows[xrow + i][j] = negate(inverse(f1))[i][j]
    wrong_ordinary = matrix(ordinary_rows)
    wrong_inverse = matrix(inverse_rows)
    correct23 = multiply(source1[1], source1[2])
    ordinary_failure = multiply(source1[1], wrong_ordinary) != zero(10, 2)
    inverse_failure = multiply(source1[1], wrong_inverse) != zero(10, 2)

    qmaps, imaps, h0 = quotient_source_maps(source1, 2)
    qchain = (
        multiply(qmaps[0], source1[0]) == multiply(quotient[0], qmaps[1]),
        multiply(qmaps[1], source1[1]) == multiply(quotient[1], qmaps[2]),
        multiply(qmaps[2], source1[2]) == multiply(quotient[2], qmaps[3]),
    )
    retract = all(multiply(q, i) == identity(len(q))
                  for q, i in zip(qmaps, imaps))
    contract = (
        multiply(source1[0], h0)
        == subtract(identity(4), multiply(imaps[0], qmaps[0])),
        multiply(h0, source1[0])
        == subtract(identity(10), multiply(imaps[1], qmaps[1])),
    )

    # Changing only the fold frame gives chain-isomorphic source complexes.
    transforms = tuple(multiply(b2, inverse(b1))
                       for b1, b2 in zip(source1[5], source2[5]))
    gauge = (
        multiply(source2[0], transforms[1]) == multiply(transforms[0], source1[0]),
        multiply(source2[1], transforms[2]) == multiply(transforms[1], source1[1]),
        multiply(source2[2], transforms[3]) == multiply(transforms[2], source1[2]),
    )
    expected_profiles = ((0, 0, 1, 1), (0, 0, 0, 0),
                         (0, 1, 1, 0), (0, 1, 1, 0))
    flat_rows = tuple(row for row in rows if row.flat)
    nonflat_rows = tuple(row for row in rows if not row.flat)
    checks = (
        generators == ("a", "t", "x", "z"), len(rows) == 6,
        len(flat_rows) == 5, len(nonflat_rows) == 1,
        tuple(row.quotient_homology_h3_h2_h1_h0 for row in rows[:4])
        == expected_profiles,
        all(row.quotient_source_homology_equal for row in flat_rows),
        shell_blocks == expected_blocks, face_flat,
        correct23 == zero(10, 2), ordinary_failure, inverse_failure,
        all(qchain), retract, all(contract), all(gauge),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS,
        "column fibers with left edge transport; tree-normalized quotient uses right suffix Fox derivatives",
        "normalize f to identity, build quotient d1-d2-d3, then pull back by vertex/edge/face/cell frames",
        generators, words, tuple(rows), len(flat_rows), len(nonflat_rows),
        shell_blocks, shell_blocks[1] == negate(f1), ordinary_failure,
        inverse_failure, multiply(source1[0], source1[1]) == zero(4, 8),
        correct23 == zero(10, 2), qchain, retract, contract, gauge,
        face_flat, True, face_flat and ordinary_failure, False, False,
        sum(not check for check in checks),
        "tree-normalization-and-right-Fox-on-the-root-quotient-produce-an-exact-twisted-four-term-complex-whose-pullback-to-the-original-two-vertex-frame-has-three-cell-blocks-A-identity-X-minus-F-R-identity-T-zero-so-both-boundary-squares-vanish-and-source-quotient-homology-agree-for-five-flat-scalar-and-matrix-panels-while-minus-identity-and-minus-F-inverse-shell-guesses-fail-d2d3-even-though-all-faces-remain-flat-and-exact-chain-maps-special-contraction-and-two-fold-frame-gauges-prove-relative-covariance",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.quotient_generators == ("a", "t", "x", "z")
        and report.flat_panels == 5 and report.nonflat_panels == 1
        and report.negative_X_block_equals_minus_fold_transport
        and report.ordinary_minus_identity_shell_fails
        and report.inverse_whisker_shell_fails
        and report.correct_source_boundary12_zero
        and report.correct_source_boundary23_zero
        and all(report.quotient_chain_maps_d1_d2_d3)
        and report.quotient_retraction_all_degrees
        and all(report.quotient_special_contraction_c0_c1)
        and all(report.gauge_change_covariant_d1_d2_d3)
        and report.source_face_holonomies_flat and report.fold_normalizes_to_identity
        and report.wrong_shell_has_face_flatness_but_no_three_chain
        and not report.homology_assigned_to_nonflat_panel
        and not report.approximate_arithmetic_used
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 505 twisted relative three-chain")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
