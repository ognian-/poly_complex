"""Work 318: Hurwitz presentation 2-complexes with right Fox boundaries."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from .cycle_branch_attachments import rank_q
from .finite_cut_base_local_system import (
    build_report as build_cut_base_report,
    identity_matrix,
    matrix_multiply,
    matrix_subtract,
    permutation_matrix,
)
from .multibranch_continuation import identity, product

IDENTIFIER = "Coh_poly/work318-hurwitz-fox-complex/v1"
EXPECTED_REPORT_DIGEST = "ee23b578abee1938c2ca8c020d768453a982a9dfbb1935496a212e8a20d28334"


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


def _hcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row]) for row in range(len(blocks[0])))


def _vcat(blocks):
    return tuple(row for block in blocks for row in block)


def _zero(rows, columns):
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def right_fox_suffixes(permutations):
    """Evaluate right Fox derivatives of r=g_1...g_m: suffix after g_j."""
    if not permutations:
        return ()
    n = len(permutations[0])
    suffix = identity_matrix(n)
    blocks = [None] * len(permutations)
    for index in range(len(permutations) - 1, -1, -1):
        blocks[index] = suffix
        suffix = matrix_multiply(permutation_matrix(permutations[index]), suffix)
    return tuple(blocks)


def prefix_blocks(permutations):
    if not permutations:
        return ()
    n = len(permutations[0])
    prefix = identity_matrix(n)
    blocks = []
    for permutation in permutations:
        blocks.append(prefix)
        prefix = matrix_multiply(prefix, permutation_matrix(permutation))
    return tuple(blocks)


@dataclass(frozen=True, slots=True)
class FoxPanel:
    name: str
    degree: int
    generator_labels: tuple[str, ...]
    permutations: tuple[tuple[int, ...], ...]
    relation_word: str
    right_fox_words: tuple[str, ...]
    d1: tuple[tuple[Fraction, ...], ...]
    d2: tuple[tuple[Fraction, ...], ...]
    relation_matrix: tuple[tuple[Fraction, ...], ...]
    d1d2: tuple[tuple[Fraction, ...], ...]
    chain_zero: bool
    ranks: tuple[int, int]
    twisted_homology: tuple[int, int, int]
    untwisted_homology: tuple[int, int, int]
    wrong_prefix_zero: bool
    global_orbits: int


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    presentation: str
    orientation: str
    module_convention: str
    fox_rule: str
    fundamental_formula: str
    panels: tuple[FoxPanel, ...]
    chain_checks: int
    rank_checks: int
    failures: int
    orientation_mutations_exposed: int
    nonclaims: tuple[str, ...]
    digest: str


def build_panel(name, labels, permutations, global_orbits):
    permutations = tuple(tuple(permutation) for permutation in permutations)
    n, m = len(permutations[0]), len(permutations)
    matrices = tuple(permutation_matrix(permutation) for permutation in permutations)
    differences = tuple(matrix_subtract(matrix, identity_matrix(n)) for matrix in matrices)
    suffixes = right_fox_suffixes(permutations)
    d1 = _hcat(differences)
    d2 = _vcat(suffixes)
    relation = identity_matrix(n)
    for matrix in matrices:
        relation = matrix_multiply(relation, matrix)
    composite = matrix_multiply(d1, d2)
    rank1, rank2 = rank_q(d1), rank_q(d2)
    prefix_d2 = _vcat(prefix_blocks(permutations))
    wrong = matrix_multiply(d1, prefix_d2)
    words = tuple(" ".join(labels[index + 1:]) or "1" for index in range(m))
    return FoxPanel(
        name,
        n,
        tuple(labels),
        permutations,
        " ".join(labels) + " = 1",
        words,
        d1,
        d2,
        relation,
        composite,
        composite == _zero(n, n),
        (rank1, rank2),
        (n - rank1, m * n - rank1 - rank2, n - rank2),
        (1, m - 1, 0),
        wrong == _zero(n, n),
        global_orbits,
    )


def build_report():
    cut_base = build_cut_base_report()
    panels = tuple(
        build_panel(
            diagram.name,
            tuple(f"g_{index + 1}:{label}" for index, label in enumerate(diagram.seams)),
            tuple(stalk.permutation for stalk in diagram.branch_stalks),
            diagram.sheet_orbits,
        )
        for diagram in cut_base.diagrams
    )
    failures = 0
    for panel in panels:
        m, n = len(panel.permutations), panel.degree
        failures += not panel.chain_zero
        failures += panel.relation_matrix != identity_matrix(n)
        failures += panel.ranks[0] != n - panel.global_orbits
        failures += panel.ranks[1] != n
        failures += panel.twisted_homology != (panel.global_orbits, n * (m - 2) + panel.global_orbits, 0)
        failures += panel.untwisted_homology != (1, m - 1, 0)
    exposed = sum(not panel.wrong_prefix_zero for panel in panels)
    return _seal(
        Report(
            IDENTIFIER,
            "one vertex, one positively oriented meridian edge g_j per branch seam (including infinity), and one 2-cell attached by r=g_1...g_m",
            "the attaching boundary reads the ordered positive meridians counterclockwise; changing order or orientation changes the Fox matrix",
            "column vectors with a left permutation representation and the right Fox derivative",
            "d^R(uv)/dg=d^R(u)/dg*v+d^R(v)/dg; d^R r/dg_j=g_(j+1)...g_m",
            "r-1=sum_j (g_j-1) d^Rr/dg_j, hence d1*d2=M_1...M_m-I",
            panels,
            len(panels) * 2,
            len(panels) * 4,
            failures,
            exposed,
            (
                "prefix Fox blocks belong to the opposite module/orientation convention and cannot be mixed here",
                "the Fox 2-cell records a presentation relation, not an ETP proof constructor",
                "twisted homology dimensions do not identify ordered monodromy tuples",
                "the bounded presentation complexes do not assert a finite complete rewrite theory",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    cubic = next(panel for panel in report.panels if panel.name == "two-branch-cubic")
    return (
        report.identifier == IDENTIFIER
        and len(report.panels) == 7
        and report.chain_checks == 14
        and report.rank_checks == 28
        and report.failures == 0
        and report.orientation_mutations_exposed == 4
        and cubic.twisted_homology == (1, 4, 0)
        and all(panel.chain_zero for panel in report.panels)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 318 Hurwitz-Fox complex")
    return report
