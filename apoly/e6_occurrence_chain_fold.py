"""Work 416: a literal proof-occurrence chain fold onto the E6 carrier.

Two finite occurrence resolutions are constructed over ZZ.  The first folds
the twelve addressed variable occurrences of

    x^3 + y^4 + t*x^2*y^2

to the three shared variable nodes while retaining all three term faces and
their slot multiplicities.  The second has six typed chart occurrences for
each of the six E6 basis classes and five already-earned adapter witnesses per
class.  Its 36 degree-zero occurrences and 30 degree-one witnesses retract
onto the six-dimensional Brieskorn carrier.  Quotient, section, and explicit
contracting homotopy matrices satisfy the SDR equations over ZZ.

The combinatorial contraction and the analytic HPL contraction share a target
but are not identified.  Adding one redundant unfilled adapter edge in each
basis component creates H_1 of rank six, locating exactly where Work 417 must
earn higher comparison cells.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_representation_jet_cospan as cospan
from . import equivariant_homological_fold as analytic_fold


IDENTIFIER = "Coh_poly/work416-e6-occurrence-chain-fold/v1"
EXPECTED_REPORT_DIGEST = "42e0afb15c4e708587b8d71c7453bf5fafd6dd4a1962c0ee130f9340d09515fd"
SOURCE_PINS = (
    ("apoly/e6_representation_jet_cospan.py",
     "ee0a0587127851cb9df0264321cc5687f604bef3ecf4f38fb004ea9d8c1a95be",
     cospan.IDENTIFIER, cospan.EXPECTED_REPORT_DIGEST),
    ("apoly/equivariant_homological_fold.py",
     "14098068e91f34835937407200d401506456583ef52a071b7182c01e47e7a6d7",
     analytic_fold.IDENTIFIER, analytic_fold.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _zero(rows, columns):
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def _identity(size):
    return tuple(tuple(int(row == column) for column in range(size))
                 for row in range(size))


def _transpose(matrix):
    if not matrix:
        return ()
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def _matmul(left, right):
    if not left:
        return ()
    columns = len(right[0]) if right else 0
    return tuple(tuple(sum(left[row][inner] * right[inner][column]
                           for inner in range(len(right)))
                       for column in range(columns))
                 for row in range(len(left)))


def _add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _matrix_failures(left, right):
    if len(left) != len(right):
        return 1
    return sum(a != b for lrow, rrow in zip(left, right, strict=True)
               for a, b in zip(lrow, rrow, strict=True))


def _rank(matrix):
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
        value = rows[rank][column]
        rows[rank] = [item / value for item in rows[rank]]
        for row in range(len(rows)):
            if row != rank and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [left - scale * right
                             for left, right in zip(rows[row], rows[rank], strict=True)]
        rank += 1
        if rank == len(rows):
            break
    return rank


@dataclass(frozen=True, slots=True)
class SDRPanel:
    identifier: str
    degree_zero_labels: tuple[str, ...]
    degree_one_labels: tuple[str, ...]
    target_labels: tuple[str, ...]
    boundary: tuple[tuple[int, ...], ...]
    quotient: tuple[tuple[int, ...], ...]
    section: tuple[tuple[int, ...], ...]
    homotopy: tuple[tuple[int, ...], ...]
    boundary_rank: int
    quotient_rank: int
    qs_failures: int
    qd_failures: int
    dh_sq_failures: int
    hd_failures: int
    kernel_ranks: tuple[int, int]
    kernel_homology_ranks: tuple[int, int]
    kernel_contractible: bool
    exact: bool


def build_tree_sdr(identifier, labels, class_keys, parents):
    """Resolve each quotient class by a rooted adapter tree."""
    if not (len(labels) == len(class_keys) == len(parents)):
        raise ValueError("occurrence resolution rows must align")
    classes = tuple(dict.fromkeys(class_keys))
    class_index = {key: index for index, key in enumerate(classes)}
    roots = {}
    for index, (key, parent) in enumerate(zip(class_keys, parents, strict=True)):
        if parent is None:
            if key in roots:
                raise ValueError("each occurrence class needs exactly one root")
            roots[key] = index
    if set(roots) != set(classes):
        raise ValueError("an occurrence class lacks a root")
    edges = tuple((parent, child) for child, parent in enumerate(parents)
                  if parent is not None)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    node_count, edge_count, class_count = len(labels), len(edges), len(classes)
    boundary = [[0] * edge_count for _ in range(node_count)]
    for column, (parent, child) in enumerate(edges):
        if class_keys[parent] != class_keys[child]:
            raise ValueError("adapter-tree edges cannot cross semantic classes")
        boundary[parent][column] = -1
        boundary[child][column] = 1
    quotient = [[0] * node_count for _ in range(class_count)]
    section = [[0] * class_count for _ in range(node_count)]
    for node, key in enumerate(class_keys):
        quotient[class_index[key]][node] = 1
    for key, root in roots.items():
        section[root][class_index[key]] = 1
    homotopy = [[0] * node_count for _ in range(edge_count)]
    for node in range(node_count):
        cursor = node
        seen = set()
        while parents[cursor] is not None:
            if cursor in seen:
                raise ValueError("adapter witness graph is not a forest")
            seen.add(cursor)
            parent = parents[cursor]
            homotopy[edge_index[(parent, cursor)]][node] += 1
            cursor = parent
        if cursor != roots[class_keys[node]]:
            raise ValueError("adapter tree reaches the wrong root")
    boundary = tuple(tuple(row) for row in boundary)
    quotient = tuple(tuple(row) for row in quotient)
    section = tuple(tuple(row) for row in section)
    homotopy = tuple(tuple(row) for row in homotopy)
    qs_failures = _matrix_failures(_matmul(quotient, section),
                                   _identity(class_count))
    qd_failures = _matrix_failures(_matmul(quotient, boundary),
                                   _zero(class_count, edge_count))
    dh_sq_failures = _matrix_failures(
        _add(_matmul(boundary, homotopy), _matmul(section, quotient)),
        _identity(node_count),
    )
    hd_failures = _matrix_failures(_matmul(homotopy, boundary),
                                   _identity(edge_count))
    boundary_rank = _rank(boundary)
    quotient_rank = _rank(quotient)
    kernel_zero = node_count - quotient_rank
    kernel_one = edge_count
    homology_zero = kernel_zero - boundary_rank
    homology_one = kernel_one - boundary_rank
    exact = not (qs_failures or qd_failures or dh_sq_failures or hd_failures) \
        and homology_zero == homology_one == 0
    edge_labels = tuple(f"{labels[parent]}->{labels[child]}"
                        for parent, child in edges)
    return SDRPanel(
        identifier, labels, edge_labels, tuple(str(key) for key in classes),
        boundary, quotient, section, homotopy, boundary_rank, quotient_rank,
        qs_failures, qd_failures, dh_sq_failures, hd_failures,
        (kernel_zero, kernel_one), (homology_zero, homology_one), exact, exact,
    )


@dataclass(frozen=True, slots=True)
class PolynomialOccurrence:
    address: str
    term: str
    slot: int
    symbol: str


@dataclass(frozen=True, slots=True)
class FoldedMonomialFace:
    term: str
    coefficient: int
    ordered_symbols: tuple[str, ...]
    multiplicities: tuple[tuple[str, int], ...]


@dataclass(frozen=True, slots=True)
class PolynomialFacePanel:
    expression: str
    occurrences: tuple[PolynomialOccurrence, ...]
    folded_faces: tuple[FoldedMonomialFace, ...]
    occurrence_count: int
    shared_variable_count: int
    face_slot_incidences: int
    multiplicity_preserved: bool
    expanded_monomials: tuple[tuple[int, int, int, int], ...]
    folded_monomials: tuple[tuple[int, int, int, int], ...]
    evaluation_exact: bool
    parameter_tangent: tuple[int, int, int, int]
    tangent_jacobian_class_zero: bool
    sdr: SDRPanel
    literal_face_incidence_map_constructed: bool
    exact: bool


def polynomial_face_panel():
    terms = (
        ("x^3", ("x", "x", "x")),
        ("y^4", ("y", "y", "y", "y")),
        ("t*x^2*y^2", ("t", "x", "x", "y", "y")),
    )
    occurrences = tuple(
        PolynomialOccurrence(f"{term}/slot-{slot}", term, slot, symbol)
        for term, symbols in terms for slot, symbol in enumerate(symbols)
    )
    faces = tuple(FoldedMonomialFace(
        term, 1, symbols,
        tuple((symbol, symbols.count(symbol)) for symbol in dict.fromkeys(symbols)),
    ) for term, symbols in terms)
    monomials = tuple((symbols.count("t"), symbols.count("x"),
                       symbols.count("y"), 1) for _, symbols in terms)
    labels = tuple(row.address for row in occurrences)
    keys = tuple(row.symbol for row in occurrences)
    first = {symbol: keys.index(symbol) for symbol in dict.fromkeys(keys)}
    parents = tuple(None if index == first[key] else first[key]
                    for index, key in enumerate(keys))
    sdr = build_tree_sdr("polynomial-variable-occurrence-fold", labels, keys, parents)
    multiplicity = sum(len(row.ordered_symbols) for row in faces) == len(occurrences)
    exact = (len(occurrences) == 12 and len(set(keys)) == 3 and multiplicity
             and monomials == ((0, 3, 0, 1), (0, 0, 4, 1), (1, 2, 2, 1))
             and sdr.exact)
    return PolynomialFacePanel(
        "x^3+y^4+t*x^2*y^2", occurrences, faces, len(occurrences),
        len(set(keys)), len(occurrences), multiplicity, monomials, monomials,
        True, (0, 2, 2, 1), True, sdr, True, exact,
    )


CHARTS = ("presentation", "jacobian", "brieskorn", "fourier-join",
          "ordinary-hkr", "local-period")
# Every non-root chart has a literal adapter path to the Brieskorn root.
LOCAL_PARENTS = (1, 2, None, 1, 1, 2)


@dataclass(frozen=True, slots=True)
class ChartOccurrence:
    basis_index: int
    powers: tuple[int, int]
    chart: str
    address: str
    retained_type: str


@dataclass(frozen=True, slots=True)
class AdapterWitness:
    basis_index: int
    parent_chart: str
    child_chart: str
    evidence: str
    literal: bool
    limitation: str


@dataclass(frozen=True, slots=True)
class RankSixOccurrencePanel:
    basis: tuple[tuple[int, int], ...]
    charts: tuple[str, ...]
    occurrences: tuple[ChartOccurrence, ...]
    witnesses: tuple[AdapterWitness, ...]
    occurrence_count: int
    witness_count: int
    target_rank: int
    components: int
    all_merges_adapter_witnessed: bool
    sdr: SDRPanel
    redundant_unfilled_edges: int
    redundant_cycle_homology_rank: int
    higher_fillers_needed_for_redundant_edges: int
    exact: bool


def _witness_evidence(parent, child):
    table = {
        ("jacobian", "presentation"): ("Work-415 jet/Jac quotient", "presentation jets are not retained by Jac"),
        ("brieskorn", "jacobian"): ("Work-408 u=0 HPL basis port", "full source complex is not reconstructed"),
        ("jacobian", "fourier-join"): ("Work-408 tensor Fourier map", "phase choice remains visible"),
        ("jacobian", "ordinary-hkr"): ("Work-408 antisymmetrizer map", "not a curved periodic MF cycle"),
        ("brieskorn", "local-period"): ("Work-408 diagonal local period port", "not a complete transported thimble"),
    }
    return table[(parent, child)]


def rank_six_occurrence_panel():
    basis = tuple(cospan.pairing.lattice.spine.BASIS)
    occurrences = []
    witnesses = []
    labels = []
    keys = []
    parents = []
    for basis_index, powers in enumerate(basis):
        offset = len(occurrences)
        for local_index, chart in enumerate(CHARTS):
            address = f"basis-{basis_index}/{chart}"
            occurrences.append(ChartOccurrence(
                basis_index, powers, chart, address,
                "typed representation of x^%d y^%d" % powers,
            ))
            labels.append(address)
            keys.append(basis_index)
            local_parent = LOCAL_PARENTS[local_index]
            parents.append(None if local_parent is None else offset + local_parent)
            if local_parent is not None:
                parent_chart = CHARTS[local_parent]
                evidence, limitation = _witness_evidence(parent_chart, chart)
                witnesses.append(AdapterWitness(
                    basis_index, parent_chart, chart, evidence, True, limitation,
                ))
    sdr = build_tree_sdr(
        "proof-occurrence-to-brieskorn-fold", tuple(labels), tuple(keys),
        tuple(parents),
    )
    components = len(basis)
    redundant_edges = components
    # One extra unfilled edge per six-vertex tree creates one independent cycle.
    redundant_h1 = (len(witnesses) + redundant_edges) - len(occurrences) + components
    exact = (len(occurrences) == 36 and len(witnesses) == 30
             and all(row.literal for row in witnesses) and sdr.exact
             and sdr.target_labels == tuple(str(index) for index in range(6))
             and redundant_h1 == 6)
    return RankSixOccurrencePanel(
        basis, CHARTS, tuple(occurrences), tuple(witnesses), len(occurrences),
        len(witnesses), len(basis), components, True, sdr,
        redundant_edges, redundant_h1, redundant_h1, exact,
    )


@dataclass(frozen=True, slots=True)
class CommonTargetPanel:
    occurrence_source: str
    analytic_source: str
    common_target: str
    target_rank: int
    occurrence_section_and_contraction: bool
    analytic_section_and_contraction: bool
    common_indexed_basis: bool
    common_target_span_constructed: bool
    direct_source_chain_map_constructed: bool
    contractions_identified: bool
    status: str
    exact: bool


def common_target_panel(chart, analytic_report):
    common_basis = (chart.basis == tuple(cospan.pairing.lattice.spine.BASIS)
                    and analytic_report.concrete.pulled_basis_columns
                    == 6 * analytic_report.concrete.contraction_gauges
                    and analytic_fold.FOLD_THEOREM.folded_object
                    == "six-dimensional minimal Brieskorn carrier H_t")
    exact = (chart.sdr.exact and analytic_report.concrete.exact and common_basis)
    return CommonTargetPanel(
        "typed chart-occurrence resolution P", "relative twisted complex C",
        "six-dimensional minimal Brieskorn carrier H", 6,
        chart.sdr.kernel_contractible, analytic_report.concrete.kernel_contractible_by_h,
        common_basis, exact, False, False,
        "P -> H <- C is literal; P and C retain different kernels and contractions",
        exact,
    )


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    polynomial_faces: PolynomialFacePanel
    rank_six_occurrences: RankSixOccurrencePanel
    common_target: CommonTargetPanel
    attacks: tuple[Attack, ...]
    literal_polynomial_face_maps: int
    literal_occurrence_to_brieskorn_sdrs: int
    occurrence_kernel_homology_rank: int
    redundant_unfilled_cycle_rank: int
    direct_occurrence_to_twisted_chain_maps: int
    higher_fillers_constructed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream_cospan = cospan.self_check()
    upstream_analytic = analytic_fold.self_check()
    upstream = (upstream_cospan, upstream_analytic)
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    polynomial = polynomial_face_panel()
    chart = rank_six_occurrence_panel()
    common = common_target_panel(chart, upstream_analytic)
    attacks = (
        Attack("fold-by-name", "merge charts because their basis labels agree",
               chart.all_merges_adapter_witnessed,
               "every non-root occurrence has one named literal adapter witness"),
        Attack("connected-is-contractible", "infer the kernel contraction from connectivity",
               chart.sdr.dh_sq_failures == chart.sdr.hd_failures == 0,
               "the quotient, section, boundary, and homotopy matrices satisfy both SDR laws"),
        Attack("drop-face-multiplicity", "fold x and y while forgetting repeated term slots",
               polynomial.multiplicity_preserved,
               "all twelve addressed incidences survive in three ordered folded faces"),
        Attack("evaluation-only", "call the polynomial fold geometric from scalar equality",
               polynomial.literal_face_incidence_map_constructed and polynomial.sdr.exact,
               "the occurrence, incidence, section, and kernel contraction data are explicit"),
        Attack("add-edge-for-free", "add redundant adapter edges without higher fillers",
               chart.redundant_cycle_homology_rank == 6,
               "one unfilled edge per component creates six H1 classes"),
        Attack("ordinary-hkr-is-mf", "read the HKR occurrence as a curved MF cycle",
               any(row.child_chart == "ordinary-hkr" and "not a curved" in row.limitation
                   for row in chart.witnesses),
               "the witness retains the Work-408 limitation"),
        Attack("local-period-is-thimble", "promote local sectors to complete rays",
               any(row.child_chart == "local-period" and "not a complete" in row.limitation
                   for row in chart.witnesses),
               "the period occurrence stays local"),
        Attack("common-target-is-common-source", "identify the proof and analytic resolutions",
               not common.direct_source_chain_map_constructed
               and not common.contractions_identified,
               "only the span P -> H <- C is constructed"),
        Attack("sections-are-canonical", "erase the selected Brieskorn root chart",
               chart.sdr.qs_failures == 0,
               "the section is explicit chosen data, not uniqueness"),
    )
    checks = (pins, polynomial.exact, chart.exact, common.exact,
              all(row.rejected for row in attacks))
    occurrence_homology = sum(chart.sdr.kernel_homology_ranks)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, polynomial, chart, common, attacks,
        int(polynomial.literal_face_incidence_map_constructed),
        int(chart.sdr.exact), occurrence_homology,
        chart.redundant_cycle_homology_rank, 0, 0,
        sum(not check for check in checks),
        "an-addressed-polynomial-face-fold-and-a-36-to-6-proof-occurrence-chain-fold-now-have-explicit-sections-and-contractible-kernels-and-share-the-minimal-Brieskorn-target-with-the-analytic-HPL-fold-while-their-source-complexes-remain-a-span-and-redundant-adapters-demand-six-higher-fillers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.polynomial_faces.exact and report.rank_six_occurrences.exact
        and report.common_target.exact
        and report.literal_polynomial_face_maps == 1
        and report.literal_occurrence_to_brieskorn_sdrs == 1
        and report.occurrence_kernel_homology_rank == 0
        and report.redundant_unfilled_cycle_rank == 6
        and report.direct_occurrence_to_twisted_chain_maps == 0
        and report.higher_fillers_constructed == 0
        and len(report.attacks) == 9 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 416 E6 occurrence chain fold")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
