"""Work 492: right-Fox twisted chains on the intersection carrier.

Column fibers carry a left representation.  The right Fox rule is
 D^R(uv)=D^R(u)v+D^R(v), so
 r-I=sum_g (g-I) D^R_g(r) and d1*d2=0 for flat face words.
All arithmetic is exact over Q.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work492-twisted-fox-intersection/v1"
EXPECTED_REPORT_DIGEST = "2ed7ee8187a9d51750890b9aa606cd4d47c9c1098332d5dd75cc3c0a44888c34"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-491.md", "4667a84752ea8adf23cc49e60857a759f791e83a587eeb596eebbc8435e426a9"),
    ("apoly/higher_incidence_carrier.py", "01c440147e73af89c56bdb711f774079aa228620b3741c8710144ee183c9d92e"),
    ("evidence/higher-incidence-carrier-v1.json", ARCHIVE_SHA256),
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
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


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


def block_diagonal(block, copies):
    size = len(block)
    rows = [[Fraction(0) for _ in range(size * copies)]
            for _ in range(size * copies)]
    for copy in range(copies):
        for i in range(size):
            for j in range(size):
                rows[copy * size + i][copy * size + j] = block[i][j]
    return matrix(rows)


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
    size = len(next(iter(representation.values())))
    unit = identity(size)
    derivatives = {generator: zero(size, size) for generator in generators}
    product = unit
    for generator, orientation in word:
        positive = representation[generator]
        factor = positive if orientation == 1 else inverse(positive)
        for label in generators:
            derivatives[label] = multiply(derivatives[label], factor)
        if orientation == 1:
            derivatives[generator] = add(derivatives[generator], unit)
        else:
            derivatives[generator] = add(derivatives[generator], negate(factor))
        product = multiply(product, factor)
    return product, derivatives


def left_prefix_blocks(word, representation, generators):
    """Deliberately opposite convention, used only as a negative sentinel."""
    size = len(next(iter(representation.values())))
    unit = identity(size)
    derivatives = {generator: zero(size, size) for generator in generators}
    prefix = unit
    for generator, orientation in word:
        positive = representation[generator]
        factor = positive if orientation == 1 else inverse(positive)
        contribution = unit if orientation == 1 else negate(factor)
        derivatives[generator] = add(derivatives[generator],
                                     multiply(prefix, contribution))
        prefix = multiply(prefix, factor)
    return derivatives


def twisted_complex(representation, words, generators):
    size = len(next(iter(representation.values())))
    unit = identity(size)
    d1 = hcat(tuple(subtract(representation[g], unit) for g in generators))
    face_blocks, relations = [], []
    for word in words:
        relation, derivatives = right_fox(word, representation, generators)
        relations.append(relation)
        face_blocks.append(vcat(tuple(derivatives[g] for g in generators)))
    d2 = hcat(tuple(face_blocks))
    composite = multiply(d1, d2)
    rank1, rank2 = rank_q(d1), rank_q(d2)
    dimensions = (
        len(words) * size - rank2,
        len(generators) * size - rank1 - rank2,
        size - rank1,
    )
    return d1, d2, tuple(relations), composite, (rank1, rank2), dimensions


def _archive_words():
    raw = (_root() / "evidence/higher-incidence-carrier-v1.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("carrier archive pin")
    archive = json.loads(raw)
    generators = tuple(edge["id"] for edge in archive["edges"]
                       if edge["kind"] == "core-loop")
    words = tuple(tuple((step["edge"], step["orientation"])
                        for step in face["attaching_word"])
                  for face in archive["faces"])
    return generators, words


@dataclass(frozen=True, slots=True)
class Panel:
    name: str
    fiber_dimension: int
    flat: bool
    relation_identities: tuple[bool, ...]
    ranks_d1_d2: tuple[int, int]
    homology_h2_h1_h0: tuple[int, int, int] | None
    boundary_square_zero: bool


def build_panel(name, representation, words, generators):
    d1, d2, relations, composite, ranks, homology = twisted_complex(
        representation, words, generators
    )
    unit = identity(len(next(iter(representation.values()))))
    identities = tuple(relation == unit for relation in relations)
    flat = all(identities)
    return Panel(name, len(unit), flat, identities, ranks,
                 homology if flat else None,
                 composite == zero(len(unit), len(words) * len(unit)))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    convention: str
    fox_rule: str
    fundamental_formula: str
    generators: tuple[str, ...]
    relation_words: tuple[tuple[tuple[str, int], ...], ...]
    panels: tuple[Panel, ...]
    flat_panels: int
    nonflat_panels: int
    flat_chain_checks: int
    nonflat_chain_failures_exposed: int
    gauge_covariance_exact: bool
    gauge_homology_invariant: bool
    face_orientation_reversal_covariant: bool
    cyclic_basepoint_rotation_homology_invariant: bool
    right_versus_left_sentinel_exposed: bool
    attaching_words_used: bool
    ordinary_boundary_only_used: bool
    approximate_arithmetic_used: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    generators, words = _archive_words()
    if generators != ("k", "t", "x", "y"):
        raise ValueError("generator order")
    one = matrix([[1]])
    trivial = {g: one for g in generators}
    free_scalar = {"k": one, "t": one, "x": matrix([[2]]), "y": matrix([[3]])}
    sign_scalar = {"k": one, "t": matrix([[-1]]), "x": one, "y": one}
    eye = identity(2)
    swap = matrix([[0, 1], [1, 0]])
    swap_rep = {"k": eye, "t": swap, "x": eye, "y": eye}
    mixed_rep = {
        "k": eye,
        "t": swap,
        "x": matrix([[2, 0], [0, 1]]),
        "y": matrix([[3, 0], [0, 1]]),
    }
    nonflat_k = dict(trivial, k=matrix([[2]]))
    nonflat_t = dict(trivial, t=matrix([[2]]))
    shear = matrix([[1, 1], [0, 1]])
    diagonal = matrix([[2, 0], [0, 1]])
    nonflat_commutator = {"k": eye, "t": eye, "x": shear, "y": diagonal}
    representations = (
        ("trivial-rank-one", trivial),
        ("free-rational-character", free_scalar),
        ("torsion-sign-character", sign_scalar),
        ("torsion-swap-permutation", swap_rep),
        ("mixed-free-and-swap", mixed_rep),
        ("nonflat-k", nonflat_k),
        ("nonflat-t-square", nonflat_t),
        ("nonflat-commutator", nonflat_commutator),
    )
    panels = tuple(build_panel(name, representation, words, generators)
                   for name, representation in representations)
    flat = tuple(panel for panel in panels if panel.flat)
    nonflat = tuple(panel for panel in panels if not panel.flat)

    # Gauge covariance for the genuinely matrix-valued mixed representation.
    change = matrix([[1, 1], [1, 2]])
    change_inverse = inverse(change)
    gauged = {g: multiply(multiply(change_inverse, value), change)
              for g, value in mixed_rep.items()}
    old_d1, old_d2, _, _, _, old_h = twisted_complex(mixed_rep, words, generators)
    new_d1, new_d2, _, _, _, new_h = twisted_complex(gauged, words, generators)
    b1, b2 = block_diagonal(change, 4), block_diagonal(change, 3)
    b1_inverse = block_diagonal(change_inverse, 4)
    gauge_d1 = multiply(multiply(change_inverse, old_d1), b1)
    gauge_d2 = multiply(multiply(b1_inverse, old_d2), b2)
    gauge_exact = new_d1 == gauge_d1 and new_d2 == gauge_d2

    # Reverse the commutator face orientation.  Under flatness its Fox column
    # changes by an invertible face-frame factor and homology is unchanged.
    reversed_commutator = tuple((g, -orientation)
                                for g, orientation in reversed(words[0]))
    reversed_words = (reversed_commutator,) + words[1:]
    _, _, _, _, _, reversed_h = twisted_complex(mixed_rep, reversed_words, generators)

    # Move the commutator basepoint by one cyclic step.
    rotated_words = (words[0][1:] + words[0][:1],) + words[1:]
    _, _, rotated_relations, rotated_product, _, rotated_h = twisted_complex(
        mixed_rep, rotated_words, generators
    )
    basepoint_ok = (all(value == identity(2) for value in rotated_relations)
                    and rotated_product == zero(2, 6) and rotated_h == old_h)

    # Noncommuting orientation sentinel r=abc with C=(AB)^-1.
    a = matrix([[1, 1], [0, 1]])
    b = matrix([[1, 0], [1, 1]])
    c = inverse(multiply(a, b))
    sentinel_rep = {"a": a, "b": b, "c": c}
    sentinel_word = (("a", 1), ("b", 1), ("c", 1))
    sd1, _, srelations, _, _, _ = twisted_complex(
        sentinel_rep, (sentinel_word,), ("a", "b", "c")
    )
    wrong_derivatives = left_prefix_blocks(
        sentinel_word, sentinel_rep, ("a", "b", "c")
    )
    wrong_d2 = vcat(tuple(wrong_derivatives[g] for g in ("a", "b", "c")))
    wrong_composite = multiply(sd1, wrong_d2)
    sentinel_exposed = (
        srelations == (identity(2),) and wrong_composite != zero(2, 2)
    )
    expected = {
        "trivial-rank-one": (1, 2, 1),
        "free-rational-character": (0, 0, 0),
        "torsion-sign-character": (2, 2, 0),
        "torsion-swap-permutation": (3, 4, 1),
    }
    checks = (
        len(flat) == 5, len(nonflat) == 3,
        all(panel.boundary_square_zero for panel in flat),
        all(not panel.boundary_square_zero for panel in nonflat),
        all(next(panel for panel in panels if panel.name == name).homology_h2_h1_h0 == value
            for name, value in expected.items()),
        gauge_exact, new_h == old_h, reversed_h == old_h, basepoint_ok,
        sentinel_exposed,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS,
        "column fibers with a left representation and right Fox derivatives",
        "D^R_g(uv)=D^R_g(u)v+D^R_g(v); D^R_g(g^-1)=-g^-1",
        "r-I=sum_g (g-I)D^R_g(r)", generators, words, panels,
        len(flat), len(nonflat), sum(panel.boundary_square_zero for panel in flat),
        sum(not panel.boundary_square_zero for panel in nonflat),
        gauge_exact, new_h == old_h, reversed_h == old_h, basepoint_ok,
        sentinel_exposed, True, False, False, sum(not check for check in checks),
        "right-Fox-boundaries-built-from-the-three-literal-attaching-words-give-d1d2-zero-for-five-flat-rational-and-matrix-local-systems-expose-all-three-nonflat-relations-and-distinguish-trivial-free-sign-swap-and-mixed-twisted-homology-while-exact-gauge-face-reversal-and-cyclic-basepoint-covariance-hold-and-a-noncommuting-sentinel-rejects-the-opposite-prefix-convention",
        "",
    ))


def verify(report, freeze_digest=True):
    by_name = {panel.name: panel for panel in report.panels}
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.generators == ("k", "t", "x", "y")
        and report.flat_panels == 5 and report.nonflat_panels == 3
        and report.flat_chain_checks == 5
        and report.nonflat_chain_failures_exposed == 3
        and by_name["trivial-rank-one"].homology_h2_h1_h0 == (1, 2, 1)
        and by_name["free-rational-character"].homology_h2_h1_h0 == (0, 0, 0)
        and by_name["torsion-sign-character"].homology_h2_h1_h0 == (2, 2, 0)
        and by_name["torsion-swap-permutation"].homology_h2_h1_h0 == (3, 4, 1)
        and report.gauge_covariance_exact and report.gauge_homology_invariant
        and report.face_orientation_reversal_covariant
        and report.cyclic_basepoint_rotation_homology_invariant
        and report.right_versus_left_sentinel_exposed
        and report.attaching_words_used and not report.ordinary_boundary_only_used
        and not report.approximate_arithmetic_used
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 492 twisted Fox intersection")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
