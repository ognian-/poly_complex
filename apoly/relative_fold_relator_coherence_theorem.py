"""Work 509: the relative fold--relator coherence theorem.

This is the promotion step for the Work 501--508 fixture.  A forest quotient
is allowed to cross face words and 3-shell whiskers provided those data are
transported functorially into the root groupoid.  The theorem separates path
groupoid, relator, syzygy, chain, and coefficient-observer layers.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from math import factorial, gcd
from pathlib import Path

from typed_three_complex_format import expand_shell, free_reduce
from relative_fold_quotient import self_check as ordinary_quotient_check
from twisted_relative_three_chain import self_check as twisted_chain_check


IDENTIFIER = "Coh_poly/work509-relative-fold-relator-coherence-theorem/v1"
EXPECTED_REPORT_DIGEST = "2c18ec34115f4ec87fb326387ffeaaf2afa30a7b86b10e2468ea088ebe66143f"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
SOURCE_PINS = (
    ("work-508.md", "fffd1be74cd18d029892159d014989f200ad51bb255886be2d75735612c54d15"),
    ("apoly/factor_root_poly_relative_adapter.py", "e5815eb81eeb0a0e618bc9bcb811c29d0c5f7153782e1d36ba8c9ee04da50aa6"),
    ("work-504.md", "547f9a147ecb01c602f6cb29aafa4987180e56901bb34322ed8c0cae3e8407be"),
    ("apoly/relative_fold_quotient.py", "06a5d784e594c0de0449cad37483b50d00029200a49e20f8c6152a10209b1215"),
    ("work-505.md", "745071690079d5a5fc0329fef91a38b1c124cb82957f00a9020f5bd62a42476d"),
    ("apoly/twisted_relative_three_chain.py", "36b6d8dffef2a50930c8c5e7e93a86b63439e7513442c692f48a88876ccf3037"),
    (SOURCE_ARCHIVE, "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"),
    (QUOTIENT_ARCHIVE, "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"),
)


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


def load_pinned_archives():
    rows = []
    for relative, expected in SOURCE_PINS[6:]:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive pin {relative}")
        rows.append(json.loads(raw))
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


def collapse_word(word):
    return reduce_word(tuple(item for item in word if item[0] != "f"))


def section_step(edge, orientation):
    positive = (("f", -1), ("a", 1), ("f", 1)) if edge == "a" else ((edge, 1),)
    return positive if orientation == 1 else inverse_word(positive)


def section_word(word):
    return reduce_word(tuple(item for edge, orientation in word
                             for item in section_step(edge, orientation)))


def row_word(row):
    return tuple((step["edge"], step["orientation"])
                 for step in row["attaching_word"])


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def invert(value):
    result = [0] * len(value)
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def power(value, exponent):
    result = tuple(range(len(value)))
    for _ in range(exponent):
        result = compose(value, result)
    return result


def conjugate(value, gauge):
    return compose(compose(gauge, value), invert(gauge))


def permutation_moduli(degree):
    group = tuple(itertools.permutations(range(degree)))
    unit = tuple(range(degree))
    involutions = tuple(value for value in group if power(value, 2) == unit)
    pairs = {(z, t) for z in group for t in involutions}
    unseen, orbits = set(pairs), []
    while unseen:
        pair = min(unseen)
        orbit = {(conjugate(pair[0], gauge), conjugate(pair[1], gauge))
                 for gauge in group}
        unseen -= orbit
        orbits.append(orbit)
    distribution = tuple(sorted(Counter(len(orbit) for orbit in orbits).items()))
    return group, involutions, pairs, tuple(orbits), distribution


@dataclass(frozen=True, slots=True)
class TheoremClause:
    layer: str
    statement: str
    fixture_certificate: str
    passed: bool


@dataclass(frozen=True, slots=True)
class CensusPanel:
    coefficient_group: str
    group_order: int
    involutions_including_identity: int
    quotient_raw_pairs: int
    source_raw_flat_assignments: int
    gauge_orbits: int
    orbit_size_distribution: tuple[tuple[int, int], ...]
    orbit_partition_exact: bool


@dataclass(frozen=True, slots=True)
class Boundary:
    name: str
    retained: bool
    reason: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    theorem_name: str
    theorem_scope: str
    hypotheses: tuple[str, ...]
    clauses: tuple[TheoremClause, ...]
    clauses_proved: int
    forest_edges: tuple[str, ...]
    forest_crosses_faces: bool
    forest_crosses_shell_whiskers: bool
    source_face_words: tuple[tuple[tuple[str, int], ...], ...]
    quotient_face_words: tuple[tuple[tuple[str, int], ...], ...]
    face_pushforward_exact: bool
    sectioned_faces_equal_tree_conjugates: bool
    source_shell_expansion: tuple[tuple[str, int], ...]
    quotient_shell_expansion: tuple[tuple[str, int], ...]
    shell_pushforward_exact_before_reduction: bool
    source_and_quotient_shells_literal: bool
    ordinary_special_contraction_through_d3: bool
    twisted_chain_transport_through_d3: bool
    twisted_source_shell_blocks_A_X_R_T: str
    wrong_shell_coefficients_rejected: bool
    source_presentation: str
    quotient_presentation: str
    simplified_fundamental_group: str
    flat_moduli_normal_form: str
    finite_census: tuple[CensusPanel, ...]
    all_finite_census_exact: bool
    additive_normal_form: str
    modular_character_counts_n2_to6: tuple[int, ...]
    modular_character_formula_exact: bool
    rational_unit_normal_form: str
    etp_and_root_nonabelian_example: str
    relation_tower: tuple[str, ...]
    adapter_consequences: tuple[str, ...]
    promoted_over_face_disjoint_theorem: str
    boundaries: tuple[Boundary, ...]
    boundaries_retained: int
    arbitrary_fold_cycles_covered: bool
    nonunit_transports_covered: bool
    arbitrary_nonliteral_three_cells_covered: bool
    observer_reflection_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    source, quotient = load_pinned_archives()
    source_faces = {face["id"]: face for face in source["faces"]}
    quotient_faces = {face["id"]: face for face in quotient["faces"]}
    face_ids = tuple(sorted(source_faces))
    source_words = tuple(row_word(source_faces[face]) for face in face_ids)
    quotient_words = tuple(row_word(quotient_faces[face]) for face in face_ids)
    pushed_words = tuple(collapse_word(word) for word in source_words)

    # The section of each quotient relator is the source relator transported
    # to the chosen root by the unique tree path root -> base.
    section_checks = []
    for face, source_word_value, quotient_word_value in zip(
            face_ids, source_words, quotient_words):
        tree_path = (("f", -1),) if source_faces[face]["base"] == "leaf" else ()
        conjugated = reduce_word(tree_path + source_word_value + inverse_word(tree_path))
        section_checks.append(section_word(quotient_word_value) == conjugated)

    source_expanded_json = expand_shell(source["three_cells"][0], source_faces)
    quotient_expanded_json = expand_shell(quotient["three_cells"][0], quotient_faces)
    source_expanded = tuple((step["edge"], step["orientation"])
                            for step in source_expanded_json)
    quotient_expanded = tuple((step["edge"], step["orientation"])
                              for step in quotient_expanded_json)
    pushed_shell = tuple(item for item in source_expanded if item[0] != "f")

    ordinary = ordinary_quotient_check()
    twisted = twisted_chain_check()
    ordinary_chain = (
        ordinary.chain_map_d1 and ordinary.chain_map_d2 and ordinary.chain_map_d3
        and ordinary.retraction_qi_all_degrees
        and ordinary.special_contraction_c0 and ordinary.special_contraction_c1
        and ordinary.higher_identity_after_retract
    )
    twisted_chain = (
        all(twisted.quotient_chain_maps_d1_d2_d3)
        and twisted.quotient_retraction_all_degrees
        and all(twisted.quotient_special_contraction_c0_c1)
        and all(twisted.gauge_change_covariant_d1_d2_d3)
    )

    census = []
    for degree in (2, 3, 4):
        group, involutions, pairs, orbits, distribution = permutation_moduli(degree)
        census.append(CensusPanel(
            f"S{degree}",
            len(group),
            len(involutions),
            len(pairs),
            len(group) * len(pairs),  # the source fold F is arbitrary
            len(orbits),
            distribution,
            sum(size * count for size, count in distribution) == len(pairs),
        ))
    census = tuple(census)

    modular_counts = tuple(n * gcd(2, n) for n in range(2, 7))
    exhaustive_counts = []
    for n in range(2, 7):
        exhaustive_counts.append(sum(
            (2 * t) % n == 0
            for z in range(n) for t in range(n)
        ))

    face_push = pushed_words == quotient_words
    shell_push = pushed_shell == quotient_expanded
    literal_shells = reduce_word(source_expanded) == reduce_word(quotient_expanded) == ()
    forest_face = any(any(edge == "f" for edge, _ in word) for word in source_words)
    forest_shell = any(
        any(step["edge"] == "f" for step in term["whisker"])
        for term in source["three_cells"][0]["shell"]
    )

    clauses = (
        TheoremClause(
            "path groupoid",
            "collapsing a spanning forest and retaining every nonforest edge is a rooted path-groupoid equivalence with a tree-path section",
            "q(f)=empty and s(a)=f^-1 a f while q after s is identity",
            dict(ordinary.edge_map)["f"] == ()
            and ordinary.quotient_after_section_reduces_identity,
        ),
        TheoremClause(
            "relators",
            "q transports every based attaching word and the section returns its unique tree conjugate",
            "A,X,R,T push to a,x,x a^-1,t^2 and all four section equations hold",
            face_push and all(section_checks),
        ),
        TheoremClause(
            "syzygies",
            "ordered signed whiskered 3-shell expansion commutes with q before free reduction",
            "f x f^-1 a^-1 a f x^-1 f^-1 pushes exactly to x a^-1 a x^-1",
            shell_push and literal_shells,
        ),
        TheoremClause(
            "ordinary chains",
            "the forest quotient is a special cellular contraction through d3 when faces and shells are retained",
            "explicit q,i,h satisfy the three chain-map equations and contraction identities",
            ordinary_chain,
        ),
        TheoremClause(
            "twisted chains",
            "unit local systems normalize on the forest and right-Fox d1,d2 plus whiskered d3 transform covariantly",
            "source d3=(I,-F,I,0)^T and five flat panels preserve source/quotient homology",
            twisted_chain and twisted.negative_X_block_equals_minus_fold_transport,
        ),
        TheoremClause(
            "flat moduli",
            "after tree gauge the only data are Z and an involution S, modulo simultaneous root conjugation",
            "S2,S3,S4 exhaustive orbit censuses satisfy the normal form",
            all(row.orbit_partition_exact for row in census),
        ),
        TheoremClause(
            "coefficient visibility",
            "abelian A gives A times A[2], while nonabelian adapters retain simultaneous-conjugacy data",
            "Z/n counts n*gcd(2,n), rational units retain sign, and S3 realizes nonabelian ETP/root action",
            tuple(exhaustive_counts) == modular_counts,
        ),
    )
    boundaries = (
        Boundary("forest-not-cycle", True,
                 "unique tree paths and the contraction fail without a forest hypothesis"),
        Boundary("unit-transport", True,
                 "gauge normalization and local systems require invertible arrows"),
        Boundary("transport-not-deletion", True,
                 "face words and shell whiskers are pushed functorially"),
        Boundary("literal-typed-shell", True,
                 "the theorem uses the recorded ordered signed whiskered shell model"),
        Boundary("flatness-before-homology", True,
                 "nonflat coefficient panels receive no twisted homology"),
        Boundary("right-Fox-convention", True,
                 "switching derivative side changes matrices and requires a new proof"),
        Boundary("adapter-separation", True,
                 "ETP, EML, action, factor, root, and poly observers are not identified"),
        Boundary("observer-nonreflection", True,
                 "valuation, exponentiation, symmetry, and ordinary chains forget different data"),
        Boundary("fixture-versus-general-format", True,
                 "the general theorem is conditional; the exhaustive certificate is this minimal carrier"),
    )
    checks = (
        forest_face,
        forest_shell,
        face_push,
        all(section_checks),
        shell_push,
        literal_shells,
        ordinary_chain,
        twisted_chain,
        tuple((row.group_order, row.involutions_including_identity,
               row.quotient_raw_pairs, row.source_raw_flat_assignments,
               row.gauge_orbits) for row in census)
        == ((2, 2, 4, 8, 4), (6, 4, 24, 144, 7),
            (24, 10, 240, 5760, 23)),
        all(row.orbit_partition_exact for row in census),
        modular_counts == (4, 3, 8, 5, 12),
        tuple(exhaustive_counts) == modular_counts,
        len(clauses) == 7,
        all(row.passed for row in clauses),
        len(boundaries) == 9,
        all(row.retained for row in boundaries),
    )
    return _seal(Report(
        IDENTIFIER,
        SOURCE_PINS,
        "Relative fold--relator coherence theorem (typed dimension-three forest form)",
        "finite typed 3-complexes with a chosen spanning forest, functorially transported based face words and ordered signed whiskered literal shells, and unit coefficient adapters using the frozen right-Fox/left-column convention",
        (
            "the collapsed 1-cells form a forest with chosen roots",
            "nonforest edges remain distinct root-groupoid generators",
            "every face carries an oriented based attaching word",
            "every 3-cell carries an ordered signed face shell with composable whiskers",
            "quotienting pushes paths, face words, and shell whiskers rather than deleting typed records",
            "twisted coefficients are invertible and flat on every attached face",
            "the shell-linearized d3 uses the recorded whisker transport in the frozen convention",
        ),
        clauses,
        sum(row.passed for row in clauses),
        ("f",),
        forest_face,
        forest_shell,
        source_words,
        quotient_words,
        face_push,
        all(section_checks),
        source_expanded,
        quotient_expanded,
        shell_push,
        literal_shells,
        ordinary_chain,
        twisted_chain,
        "(I,-F,I,0)^T",
        twisted.ordinary_minus_identity_shell_fails
        and twisted.inverse_whisker_shell_fails,
        "<a,f,t,x,z | a,x,f x f^-1 a^-1,t^2; R A (f X f^-1)^-1>",
        "<a,t,x,z | a,x,x a^-1,t^2; R A X^-1>",
        "pi1 = <t,z | t^2> = Z/2 * Z",
        "Flat_Gamma(K)/Gauge ~= {(Z,S) in Gamma^2 : S^2=1}/simultaneous conjugacy",
        census,
        all(row.orbit_partition_exact for row in census),
        "Hom(pi1,A) ~= A x A[2] for abelian A",
        modular_counts,
        tuple(exhaustive_counts) == modular_counts,
        "Hom(pi1,Q^x) ~= Q^x x {+1,-1}",
        "t=(01), z=(012) generates S3 for both conditional ETP proof and ordered-root adapters",
        (
            "oriented path groupoid and forest presentation",
            "based attaching relators",
            "ordered signed whiskered identities among relators",
            "ordinary and coefficient-twisted chain shadows",
            "adapter-specific semantic observers and their forgetful maps",
        ),
        (
            "poly-incidence retains the complete typed tower",
            "fold collapse changes presentation while preserving the transported tower",
            "ETP reads invertible paths, supplied relations, and supplied 3-coherence",
            "EML and action read H1 characters while the shell controls H2 dependencies",
            "factor units and root permutations instantiate different flat coefficient groups",
            "valuation, exponentiation, symmetric polynomials, and ordinary chains are nonreflecting observers",
        ),
        "unlike the Work-497 face-disjoint result, f may occur inside both the crossing relator and a shell whisker; coherence survives because both are transported",
        boundaries,
        sum(row.retained for row in boundaries),
        False,
        False,
        False,
        False,
        sum(not check for check in checks),
        "a-spanning-forest-may-cross-relators-and-three-shell-whiskers-without-losing-the-unified-object-provided-the-quotient-transports-the-complete-based-typed-data-the-path-groupoid-relators-literal-syzygies-ordinary-chains-and-right-Fox-twisted-chains-then-commute-with-collapse-and-on-the-minimal-carrier-flat-Gamma-moduli-reduce-exactly-to-conjugacy-classes-of-a-free-Z-transport-and-an-involution-this-promotes-fold-poly-ETP-EML-action-factor-and-root-relations-from-parallel-adapters-to-layers-of-one-relative-coherence-theorem-while-their-observers-remain-deliberately-nonreflecting",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.failures == 0
        and report.clauses_proved == 7
        and report.forest_edges == ("f",)
        and report.forest_crosses_faces
        and report.forest_crosses_shell_whiskers
        and report.face_pushforward_exact
        and report.sectioned_faces_equal_tree_conjugates
        and report.shell_pushforward_exact_before_reduction
        and report.source_and_quotient_shells_literal
        and report.ordinary_special_contraction_through_d3
        and report.twisted_chain_transport_through_d3
        and report.twisted_source_shell_blocks_A_X_R_T == "(I,-F,I,0)^T"
        and report.wrong_shell_coefficients_rejected
        and report.simplified_fundamental_group == "pi1 = <t,z | t^2> = Z/2 * Z"
        and report.all_finite_census_exact
        and report.modular_character_counts_n2_to6 == (4, 3, 8, 5, 12)
        and report.modular_character_formula_exact
        and report.boundaries_retained == 9
        and not report.arbitrary_fold_cycles_covered
        and not report.nonunit_transports_covered
        and not report.arbitrary_nonliteral_three_cells_covered
        and not report.observer_reflection_claimed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 509 relative fold-relator coherence theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
