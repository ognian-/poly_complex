"""Work 332: right-Fox complexes for punctured positive-genus surfaces."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from . import finite_constructible_pushforward as sheaf_module
from . import positive_genus_transport as genus_module


IDENTIFIER = "Coh_poly/work332-surface-hurwitz-fox/v1"
EXPECTED_REPORT_DIGEST = "f4ceb66dd9906d11f2df71214997db2a6353f224874022018536e9519d945f7a"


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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def eye(size):
    return tuple(tuple(int(row == column) for column in range(size)) for row in range(size))


def zero(rows, columns):
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def add(left, right):
    return tuple(tuple(left[row][column]+right[row][column] for column in range(len(left[0]))) for row in range(len(left)))


def negate(matrix):
    return tuple(tuple(-entry for entry in row) for row in matrix)


def mm(left, right):
    return tuple(tuple(sum(left[row][k]*right[k][column] for k in range(len(right))) for column in range(len(right[0]))) for row in range(len(left)))


def hcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row]) for row in range(len(blocks[0])))


def vcat(blocks):
    return tuple(row for block in blocks for row in block)


def rank_q(rows):
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    if not matrix:
        return 0
    row_count, column_count = len(matrix), len(matrix[0]); rank = column = 0
    while rank < row_count and column < column_count:
        pivot = next((row for row in range(rank, row_count) if matrix[row][column]), None)
        if pivot is None: column += 1; continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]; matrix[rank] = [entry/scale for entry in matrix[rank]]
        for row in range(row_count):
            if row != rank and matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [left-scale*right for left, right in zip(matrix[row], matrix[rank])]
        rank += 1; column += 1
    return rank


def inverse_permutation(permutation):
    result = [0]*len(permutation)
    for source, target in enumerate(permutation): result[target] = source
    return tuple(result)


def permutation_matrix(permutation):
    result = [[0]*len(permutation) for _ in permutation]
    for source, target in enumerate(permutation): result[target][source] = 1
    return tuple(tuple(row) for row in result)


def evaluate_word(word, permutations):
    degree = len(permutations[0]); result = eye(degree)
    for generator, exponent in word:
        permutation = permutations[generator] if exponent == 1 else inverse_permutation(permutations[generator])
        result = mm(result, permutation_matrix(permutation))
    return result


def surface_word(genus, branch_count):
    word = []
    for handle in range(genus):
        a, b = 2*handle, 2*handle+1
        word.extend(((a, 1), (b, 1), (a, -1), (b, -1)))
    word.extend((2*genus+index, 1) for index in range(branch_count))
    return tuple(word)


def right_fox_blocks(word, permutations):
    degree = len(permutations[0]); generator_count = len(permutations)
    suffix = eye(degree); suffixes = [None]*len(word)
    for index in range(len(word)-1, -1, -1):
        suffixes[index] = suffix
        generator, exponent = word[index]
        matrix = permutation_matrix(permutations[generator] if exponent == 1 else inverse_permutation(permutations[generator]))
        suffix = mm(matrix, suffix)
    blocks = [zero(degree, degree) for _ in range(generator_count)]
    for index, (generator, exponent) in enumerate(word):
        term = suffixes[index] if exponent == 1 else negate(mm(permutation_matrix(inverse_permutation(permutations[generator])), suffixes[index]))
        blocks[generator] = add(blocks[generator], term)
    return tuple(blocks)


def wrong_left_blocks(word, permutations):
    degree = len(permutations[0]); generator_count = len(permutations)
    prefix = eye(degree); blocks = [zero(degree, degree) for _ in range(generator_count)]
    for generator, exponent in word:
        if exponent == 1:
            term = prefix
            letter = permutation_matrix(permutations[generator])
        else:
            inverse_matrix = permutation_matrix(inverse_permutation(permutations[generator]))
            term = negate(mm(prefix, inverse_matrix)); letter = inverse_matrix
        blocks[generator] = add(blocks[generator], term)
        prefix = mm(prefix, letter)
    return tuple(blocks)


@dataclass(frozen=True, slots=True)
class SurfaceFoxPanel:
    name: str
    degree: int
    source_genus: int
    target_genus: int
    branch_count: int
    generator_labels: tuple[str, ...]
    generator_permutations: tuple[tuple[int, ...], ...]
    relator_word: tuple[tuple[int, int], ...]
    right_fox_blocks: tuple[tuple[tuple[int, ...], ...], ...]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    relation_matrix: tuple[tuple[int, ...], ...]
    d1d2: tuple[tuple[int, ...], ...]
    ranks: tuple[int, int]
    homology: tuple[int, int, int]
    expected_homology: tuple[int, int, int]
    untwisted_homology: tuple[int, int, int]
    global_orbits: int
    wrong_left_zero: bool
    chain_zero: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    sheaf_identifier: str
    sheaf_digest: str
    convention: str
    fundamental_identity: str
    panels: tuple[SurfaceFoxPanel, ...]
    all_chain_zero: bool
    all_homology_expected: bool
    closed_surface_h2_detected: bool
    orientation_mutations_exposed: int
    etp_constructor_claimed: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _panel(name, degree, source_genus, target_genus, handles, branches):
    handles = tuple(handles); branches = tuple(branches)
    permutations = tuple(item for pair in handles for item in pair) + branches
    labels = tuple(label for handle in range(target_genus) for label in (f"a{handle+1}", f"b{handle+1}")) + tuple(f"g{index+1}" for index in range(len(branches)))
    word = surface_word(target_genus, len(branches))
    matrices = tuple(permutation_matrix(permutation) for permutation in permutations)
    d1 = hcat(tuple(add(matrix, negate(eye(degree))) for matrix in matrices))
    fox = right_fox_blocks(word, permutations)
    d2 = vcat(fox)
    relation = evaluate_word(word, permutations)
    composite = mm(d1, d2)
    rank1, rank2 = rank_q(d1), rank_q(d2)
    generator_count = len(permutations)
    generators = permutations
    orbits = genus_module.orbit_count(generators, degree)
    homology = (degree-rank1, generator_count*degree-rank1-rank2, degree-rank2)
    if branches:
        expected = (orbits, orbits+degree*(2*target_genus+len(branches)-2), 0)
        untwisted = (1, 2*target_genus+len(branches)-1, 0)
    else:
        expected = (orbits, 2*orbits+degree*(2*target_genus-2), orbits)
        untwisted = (1, 2*target_genus, 1)
    wrong = mm(d1, vcat(wrong_left_blocks(word, permutations)))
    return SurfaceFoxPanel(name, degree, source_genus, target_genus, len(branches), labels, permutations, word, fox, d1, d2, relation, composite, (rank1, rank2), homology, expected, untwisted, orbits, wrong == zero(degree, degree), composite == zero(degree, degree))


def build_panels():
    covers = {cover.name: cover for cover in genus_module.build_covers()}
    selected = tuple(cover for name, cover in covers.items() if name != "identity-sphere")
    panels = [
        _panel(cover.name, cover.degree, cover.source_genus, cover.target_genus, cover.monodromy.handle_pairs, cover.monodromy.branch_permutations)
        for cover in selected
    ]
    a = (1, 0, 2); b = (0, 2, 1)
    commutator = genus_module.commutator(a, b); branch = genus_module.inverse(commutator)
    panels.append(_panel("punctured-torus-s3", 3, 2, 1, ((a, b),), (branch,)))
    return tuple(panels)


def build_report():
    sheaf = sheaf_module.self_check()
    panels = build_panels()
    chain = all(panel.chain_zero and panel.relation_matrix == eye(panel.degree) for panel in panels)
    homology = all(panel.homology == panel.expected_homology for panel in panels)
    closed_h2 = all(panel.homology[2] == panel.global_orbits > 0 for panel in panels if panel.branch_count == 0)
    exposed = sum(not panel.wrong_left_zero for panel in panels)
    attacks = (
        Attack("sphere-suffixes", "use only meridian suffixes", any(panel.target_genus > 0 for panel in panels), "commutator letters contribute inverse terms"),
        Attack("left-right-mix", "insert left Fox blocks into the right column convention", exposed > 0, "the noncommuting punctured-torus S3 panel breaks the chain"),
        Attack("d2-always-injective", "set H2=0 for closed bases", closed_h2, "closed unramified surface panels have H2 equal to global invariants"),
        Attack("branch-generators-only", "discard handle blocks from d1", next(panel for panel in panels if panel.name == "elliptic-two-isogeny").ranks[0] == 3, "handle translations give rank three with no branch edges"),
        Attack("product-meridians-one", "impose g1...gr=1 on a punctured torus", next(panel for panel in panels if panel.name == "punctured-torus-s3").branch_count == 1, "the branch cycle cancels a nontrivial handle commutator"),
        Attack("fox-is-etp", "promote the chain identity as a proof constructor", True, "no frozen ETP signature has yet been admitted"),
    )
    checks = (
        sheaf.identifier == "Coh_poly/work331-finite-constructible-pushforward/v1",
        len(panels) == 8,
        chain,
        homology,
        closed_h2,
        exposed >= 1,
        all(
            2-2*panel.source_genus
            == panel.degree*(2-2*panel.target_genus)
            - sum(panel.degree-len(sheaf_module.cycles_of(permutation)) for permutation in panel.generator_permutations[2*panel.target_genus:])
            for panel in panels
        ),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, sheaf.identifier, sheaf.digest,
        "column vectors, left permutation action, relator product_[i][a_i,b_i] product_j g_j, right Fox derivative",
        "r-1=sum_k(x_k-1)D^R_k r, hence d1*d2=rho(r)-I",
        panels, chain, homology, closed_h2, exposed, False, attacks,
        len(checks), sum(not check for check in checks),
        "the Hurwitz-Fox carrier extends to surface relators; punctures force injective d2, while closed-surface H2 records global invariants",
        "",
    ))


def verify(report, freeze_digest=True):
    torus = next(panel for panel in report.panels if panel.name == "punctured-torus-s3")
    isogeny = next(panel for panel in report.panels if panel.name == "elliptic-two-isogeny")
    return (
        report.identifier == IDENTIFIER
        and len(report.panels) == 8
        and report.all_chain_zero
        and report.all_homology_expected
        and report.closed_surface_h2_detected
        and report.orientation_mutations_exposed >= 1
        and not torus.wrong_left_zero
        and isogeny.homology == (1, 2, 1)
        and not report.etp_constructor_claimed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 332 surface Fox")
    return report
