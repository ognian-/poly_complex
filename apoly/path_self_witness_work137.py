"""Work 137: conditional path self-witnessing and sharp controls.

The positive fixture is the literal Work-126 E4 short/long path family already
imported by Work 135.  Only its internal occurrence-class graph is used:
namespaced source and target collars are explicitly forgotten.  The source
class histories are independently reconstructed from the quotient map, closed
under nonempty contiguous intervals, and checked against an exhaustive
all-directed-path enumeration.  The promoted scope is therefore explicitly a
source-interval language, not an assertion about arbitrary carrier patches.

The remaining fixtures are negative controls, not proposed fold mutations:

* the shared final occurrence naturally duplicates one singleton source
  interval, so multiplicity exactness fails while the set theorem holds;
* one hypothetical quotient edge breaks path-set exactness and creates a
  reach-only pair;
* a Work-132 corolla jointly displays incomparable siblings;
* the Work-136 parity spine has the correct pair shadow but 16 extra interval
  words, four of them complete paths;
* the Work-44 exact-edge arm scope has 47 reach-only pairs.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, product
from typing import Callable

from . import operation_fold as of
from . import operation_fold_work135 as w135
from . import joint_display_work136 as w136
from . import path_self_witness as psw


__all__ = [
    "WORK137_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "MultiplicityControl",
    "HypothesisFailureControl", "TreeBranchingControl", "PairConverseControl",
    "Work44PathControl", "Work137PathSelfWitnessingReport",
    "build_work126_path_scope", "build_work137_path_self_witnessing_report",
    "verify_work137_path_self_witnessing_report", "self_check",
]


WORK137_IDENTIFIER = "Coh_poly/work137-path-self-witnessing/v1"
EXPECTED_REPORT_DIGEST = "6711798b2392c88c0737c6264aee3204a7f726cf5f99c0cb8b7d613e471b7e7e"


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


@dataclass(frozen=True, slots=True)
class MultiplicityControl:
    scope_digest: str
    repeated_source_intervals: tuple[tuple[str, ...], ...]
    source_interval_records: int
    source_interval_support: int
    terminal_path_records: int
    terminal_path_support: int
    path_set_exact: bool
    path_multiset_exact: bool
    certificate_digest: str
    amplified_scope: psw.PathScope
    amplified_interval: tuple[str, ...]
    amplified_pair_source_count: int
    amplified_pair_terminal_count: int
    amplified_boolean_support_unchanged: bool
    amplified_certificate_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class HypothesisFailureControl:
    base_scope_digest: str
    mutated_scope: psw.PathScope
    hypothetical_added_edges: tuple[tuple[str, str], ...]
    source_image_valid: bool
    path_set_exact: bool
    extra_terminal_paths: tuple[tuple[str, ...], ...]
    reach_only_pairs: tuple[tuple[str, str], ...]
    certificate_rejected: bool
    admitted_fold_mutation: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TreeBranchingControl:
    source_history_id: str
    carrier_scope: str
    vertices: tuple[str, ...]
    edges: tuple[tuple[str, str], ...]
    whole_tree_display_pairs: tuple[tuple[str, str], ...]
    path_comparability_pairs: tuple[tuple[str, str], ...]
    common_descendant_pairs: tuple[tuple[str, str], ...]
    sibling_only_pairs: tuple[tuple[str, str], ...]
    path_certificate_applicable: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PairConverseControl:
    scope: psw.PathScope
    source_complete_path_count: int
    terminal_complete_path_count: int
    added_terminal_paths: tuple[tuple[str, ...], ...]
    added_complete_paths: tuple[tuple[str, ...], ...]
    internal_pair_count: int
    internal_pair_support_equal: bool
    pair_support_equal: bool
    path_set_exact: bool
    converse_refuted: bool
    provenance: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work44PathControl:
    upstream_adapter_digest: str
    scope: psw.PathScope
    source_arm_count: int
    direct_pair_count: int
    source_codisplay_pair_count: int
    terminal_comparability_pair_count: int
    reach_only_pairs: tuple[tuple[str, str], ...]
    source_only_pairs: tuple[tuple[str, str], ...]
    lineage_phantom_paths: int
    semantic_native_replay_phantoms: int
    disposition: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work137PathSelfWitnessingReport:
    identifier: str
    work135_report_digest: str
    work136_report_digest: str
    positive_scope: psw.PathScope
    certificate: psw.SelfWitnessingCertificate
    multiplicity_control: MultiplicityControl
    exactness_failure: HypothesisFailureControl
    branching_control: TreeBranchingControl
    converse_control: PairConverseControl
    work44_control: Work44PathControl
    positive_cross_component_arrows: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _internal_class_edges(fold: of.OperationFold) -> tuple[tuple[str, str], ...]:
    result = []
    for incidence in fold.incidences:
        ends = tuple(end for end in incidence.class_ends
                     if end.owner_kind == "class")
        if len(ends) == 2:
            # Operation-fold incidences preserve the ordered source/target ends.
            result.append((ends[0].owner_id, ends[1].owner_id))
    return tuple(result)


def _source_class_paths(fold: of.OperationFold) -> tuple[tuple[str, ...], ...]:
    class_of = dict(fold.quotient.occurrence_classes)
    paths = tuple(psw.normalize_path(
        class_of[occurrence.ref] for occurrence in history.occurrences
    ) for history in fold.histories)
    edges = set(_internal_class_edges(fold))
    if not all(all((path[index], path[index + 1]) in edges
                       for index in range(len(path) - 1)) for path in paths):
        raise AssertionError("source occurrence order is not an internal class path")
    return paths


@lru_cache(maxsize=1)
def build_work126_path_scope() -> psw.PathScope:
    report = w135.build_work135_operation_fold_report()
    fold = report.etp_fixture.certificate.fold
    vertices = tuple(row.identifier for row in fold.classes)
    edges = _internal_class_edges(fold)
    # Four remaining quotient incidences are the two separately namespaced
    # source and two separately namespaced target collars.  They do not belong
    # to this named internal occurrence-class scope.
    if len(fold.incidences) - len(edges) != 4:
        raise AssertionError("Work-126 collar cut changed")
    return psw.make_path_scope(
        "work137/work126-E4-internal-class-paths",
        "finite-DAG-directed-path-language",
        vertices, edges,
        tuple(interval for path in _source_class_paths(fold)
              for interval in psw.path_intervals(path)),
    )


def _multiplicity_control(
    scope: psw.PathScope, certificate: psw.SelfWitnessingCertificate,
) -> MultiplicityControl:
    counts = Counter(scope.source_paths)
    repeated = tuple(sorted(path for path, count in counts.items() if count > 1))
    amplified_interval = ("etp/short-0", "etp/common-final")
    amplified = psw.make_path_scope(
        "work137/nondegenerate-multiplicity-control", psw.PATH_SCOPE_KIND,
        scope.vertices, scope.edges, scope.source_paths + (amplified_interval,),
    )
    amplified_certificate = psw.derive_self_witnessing(
        "work137/nondegenerate-multiplicity-certificate", amplified,
    )
    row = next(item for item in amplified.pair_rows
               if (item.left, item.right) == amplified_interval)
    return of._seal(MultiplicityControl(
        scope.digest, repeated, len(scope.source_paths), len(scope.source_support),
        len(scope.terminal_paths), len(scope.terminal_support),
        scope.path_set_exact, scope.path_multiset_exact,
        certificate.digest, amplified, amplified_interval,
        row.source_witness_count, row.terminal_path_count,
        amplified.source_codisplay_pairs == scope.source_codisplay_pairs,
        amplified_certificate.digest, "",
    ))


def _exactness_failure(
    scope: psw.PathScope,
) -> HypothesisFailureControl:
    added = (("etp/short-0", "etp/long-1"),)
    mutation = psw.make_path_scope(
        "work137/hypothetical-cross-edge-control",
        "finite-DAG-directed-path-language",
        scope.vertices, scope.edges + added, scope.source_paths,
    )
    rejected = False
    try:
        psw.derive_self_witnessing("must-reject", mutation)
    except ValueError:
        rejected = True
    return of._seal(HypothesisFailureControl(
        scope.digest, mutation, added, mutation.source_image_valid,
        mutation.path_set_exact,
        tuple(sorted(set(mutation.terminal_support) - set(scope.terminal_support))),
        tuple(sorted(set(mutation.terminal_comparability_pairs)
                     - set(mutation.source_codisplay_pairs))),
        rejected, False, "",
    ))


def _branching_control(report135: w135.Work135OperationFoldReport) -> TreeBranchingControl:
    named = next(history for history in report135.scalar_fixture.related_histories
                 if history.identifier == "work132/named-pilot-source-tree")
    vertices = ("log", "y", "add")
    selected = set(vertices)
    edges = tuple(
        (ends[0].port.owner_id, ends[1].port.owner_id)
        for incidence in named.incidences
        for ends in (incidence.ends,)
        if len(ends) == 2
        and not ends[0].port.is_interface and not ends[1].port.is_interface
        and ends[0].port.owner_id in selected and ends[1].port.owner_id in selected
    )
    order = {vertex: index for index, vertex in enumerate(vertices)}
    display = tuple(combinations(vertices, 2))
    path_scope = psw.make_path_scope(
        "work137/work132-corolla-derived-path-ensemble",
        "finite-DAG-directed-path-language",
        vertices, edges,
        tuple(interval for path in (("log", "add"), ("y", "add"))
              for interval in psw.path_intervals(path)),
    )
    comparable = path_scope.terminal_comparability_pairs
    common = path_scope.common_descendant_pairs
    siblings = tuple(sorted(set(display) - set(comparable),
                            key=lambda pair: tuple(order[x] for x in pair)))
    return of._seal(TreeBranchingControl(
        named.identifier,
        "induced Work-132 source-tree corolla log->add<-y",
        vertices, edges, display, comparable, common, siblings, False, "",
    ))


def _converse_control() -> PairConverseControl:
    vertices = (
        "ROOT", "A0", "A1", "B0", "B1", "C0", "C1", "LEAF",
    )
    edges = (
        (("ROOT", "A0"), ("ROOT", "A1"))
        + tuple((f"A{left}", f"B{right}") for left, right in product((0, 1), repeat=2))
        + tuple((f"B{left}", f"C{right}") for left, right in product((0, 1), repeat=2))
        + (("C0", "LEAF"), ("C1", "LEAF"))
    )
    source = tuple(
        ("ROOT", f"A{a}", f"B{b}", f"C{c}", "LEAF")
        for a, b, c in product((0, 1), repeat=3)
        if (a + b + c) % 2 == 0
    )
    scope = psw.make_path_scope(
        "work137/work136-parity-spine-shadow",
        "finite-DAG-directed-path-language",
        vertices, edges,
        tuple(interval for path in source for interval in psw.path_intervals(path)),
    )
    added = tuple(sorted(set(scope.terminal_support) - set(scope.source_support)))
    added_complete = tuple(path for path in added if len(path) == 5)
    internal = {vertex for vertex in vertices if vertex not in ("ROOT", "LEAF")}
    source_internal = {pair for pair in scope.source_codisplay_pairs
                       if set(pair).issubset(internal)}
    terminal_internal = {pair for pair in scope.terminal_comparability_pairs
                         if set(pair).issubset(internal)}
    return of._seal(PairConverseControl(
        scope, len(source), 8, added, added_complete,
        len(source_internal), source_internal == terminal_internal,
        scope.source_codisplay_pairs == scope.terminal_comparability_pairs,
        scope.path_set_exact,
        (scope.source_codisplay_pairs == scope.terminal_comparability_pairs
         and not scope.path_set_exact and len(added) == 16
         and len(added_complete) == 4),
        "Work-136 even-parity support projected to an AB/BC path spine; the AC triangle seam is not used",
        "",
    ))


def _work44_control(adapter: w136.Work44Adapter) -> Work44PathControl:
    vertices = tuple(f"edge/{edge_id:03d}" for edge_id in range(adapter.exact_edge_classes))
    edge_name = lambda edge_id: f"edge/{edge_id:03d}"
    arms = tuple(
        tuple(map(edge_name, arm))
        for cell in adapter.native_cells
        for arm in (cell.left_edge_ids, cell.right_edge_ids)
    )
    singleton_orphans = tuple((edge_name(edge_id),)
                              for edge_id in adapter.orphan_edge_ids)
    edges = tuple(sorted({
        (edge_name(arm[index]), edge_name(arm[index + 1]))
        for cell in adapter.native_cells
        for arm in (cell.left_edge_ids, cell.right_edge_ids)
        for index in range(len(arm) - 1)
    }))
    scope = psw.make_path_scope(
        "work137/work44-exact-edge-arm-path-scope",
        "finite-DAG-directed-path-language",
        vertices, edges,
        tuple(interval for arm in arms for interval in psw.path_intervals(arm))
            + singleton_orphans,
    )
    source = set(scope.source_codisplay_pairs)
    terminal = set(scope.terminal_comparability_pairs)
    return of._seal(Work44PathControl(
        adapter.digest, scope, len(arms), len(edges), len(source), len(terminal),
        tuple(sorted(terminal - source)), tuple(sorted(source - terminal)),
        adapter.path_census.lineage_phantoms,
        adapter.path_census.semantic_native_replay_phantoms,
        "exact-edge reachability is not self-witnessing on the selected Work-44 arm lineage",
        "",
    ))


@lru_cache(maxsize=1)
def _assemble_report() -> Work137PathSelfWitnessingReport:
    report135 = w135.build_work135_operation_fold_report()
    work44_adapter = w136.build_work44_adapter()
    positive = build_work126_path_scope()
    certificate = psw.derive_self_witnessing(
        "work137/work126-E4-conditional-self-witnessing", positive,
    )
    return of._seal(Work137PathSelfWitnessingReport(
        WORK137_IDENTIFIER, report135.digest, w136.EXPECTED_REPORT_DIGEST,
        positive, certificate, _multiplicity_control(positive, certificate),
        _exactness_failure(positive), _branching_control(report135),
        _converse_control(), _work44_control(work44_adapter), 0,
        (
            "on the named Work-126 internal path scope, source-before equals final strict reachability",
            "on that scope, unordered source co-display equals final comparability",
            "source-interval/quotient-path support equality, not interval multiplicity equality, is sufficient",
        ),
        (
            "no self-witnessing theorem for trees, circuits, EML syntax, or polyhedral carriers",
            "no converse from pair-table equality to path-set exactness",
            "no recovery of witness counts, lift identities, or joint displays",
            "no common-descendant surrogate for terminal comparability",
            "no Work-44 fold mutation or semantic phantom promotion",
            "no cross-component semantic arrow",
        ), "",
    ))


def build_work137_path_self_witnessing_report() -> Work137PathSelfWitnessingReport:
    report = _assemble_report()
    if not verify_work137_path_self_witnessing_report(
        report, enforce_release_digest=False,
    ):
        raise AssertionError("invalid Work-137 report")
    return report


def verify_work137_path_self_witnessing_report(
    report: object, *, enforce_release_digest: bool = True,
) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(report, Work137PathSelfWitnessingReport)
            and report == _assemble_report()
            and report.identifier == WORK137_IDENTIFIER
            and report.work135_report_digest == w135.EXPECTED_REPORT_DIGEST
            and report.work136_report_digest == w136.EXPECTED_REPORT_DIGEST
            and psw.path_scope_valid(report.positive_scope)
            and psw.self_witnessing_certificate_valid(
                report.certificate, report.positive_scope)
            and report.positive_cross_component_arrows == 0
            and len(report.promoted_claims) == 3
            and len(report.retained_nonclaims) == 6
        ):
            return False
        positive = report.positive_scope
        rows = {(row.left, row.right): row for row in positive.pair_rows}
        if not (
            positive.vertices == (
                "etp/short-0", "etp/long-0", "etp/long-1", "etp/common-final")
            and positive.edges == (
                ("etp/long-0", "etp/long-1"),
                ("etp/long-1", "etp/common-final"),
                ("etp/short-0", "etp/common-final"))
            and len(positive.source_paths) == 9
            and len(positive.source_support) == len(positive.terminal_support) == 8
            and positive.path_set_exact and not positive.path_multiset_exact
            and positive.source_image_valid and positive.acyclic and positive.trimmed
            and len(positive.direct_ordered_pairs) == 3
            and len(positive.reachable_ordered_pairs) == 4
            and len(positive.source_codisplay_pairs) == 4
            and len(positive.terminal_comparability_pairs) == 4
            and len(positive.common_descendant_pairs) == 6
            and not rows[("etp/short-0", "etp/long-0")].terminal_comparable
            and not rows[("etp/short-0", "etp/long-1")].terminal_comparable
            and all(row.common_descendant for row in positive.pair_rows)
        ):
            return False
        multiplicity = report.multiplicity_control
        exactness = report.exactness_failure
        branching = report.branching_control
        converse = report.converse_control
        work44 = report.work44_control
        if not (
            of._seal_valid(multiplicity, MultiplicityControl)
            and multiplicity.scope_digest == positive.digest
            and multiplicity.repeated_source_intervals
                == (("etp/common-final",),)
            and (multiplicity.source_interval_records,
                 multiplicity.source_interval_support,
                 multiplicity.terminal_path_records,
                 multiplicity.terminal_path_support) == (9, 8, 8, 8)
            and multiplicity.path_set_exact and not multiplicity.path_multiset_exact
            and multiplicity.certificate_digest == report.certificate.digest
            and psw.path_scope_valid(multiplicity.amplified_scope)
            and multiplicity.amplified_interval
                == ("etp/short-0", "etp/common-final")
            and (multiplicity.amplified_pair_source_count,
                 multiplicity.amplified_pair_terminal_count) == (2, 1)
            and multiplicity.amplified_boolean_support_unchanged
            and multiplicity.amplified_scope.path_set_exact
            and not multiplicity.amplified_scope.path_multiset_exact
            and multiplicity.amplified_certificate_digest
                == psw.derive_self_witnessing(
                    "work137/nondegenerate-multiplicity-certificate",
                    multiplicity.amplified_scope).digest
            and of._seal_valid(exactness, HypothesisFailureControl)
            and psw.path_scope_valid(exactness.mutated_scope)
            and exactness.source_image_valid and not exactness.path_set_exact
            and exactness.certificate_rejected and not exactness.admitted_fold_mutation
            and exactness.reach_only_pairs == (("etp/short-0", "etp/long-1"),)
            and len(exactness.extra_terminal_paths) == 2
            and of._seal_valid(branching, TreeBranchingControl)
            and branching.edges == (("log", "add"), ("y", "add"))
            and len(branching.whole_tree_display_pairs) == 3
            and len(branching.path_comparability_pairs) == 2
            and len(branching.common_descendant_pairs) == 3
            and branching.sibling_only_pairs == (("log", "y"),)
            and not branching.path_certificate_applicable
            and of._seal_valid(converse, PairConverseControl)
            and psw.path_scope_valid(converse.scope)
            and (converse.source_complete_path_count,
                 converse.terminal_complete_path_count) == (4, 8)
            and len(converse.added_terminal_paths) == 16
            and len(converse.added_complete_paths) == 4
            and converse.internal_pair_count == 12
            and converse.internal_pair_support_equal
            and converse.pair_support_equal and not converse.path_set_exact
            and converse.converse_refuted
            and of._seal_valid(work44, Work44PathControl)
            and psw.path_scope_valid(work44.scope)
            and work44.upstream_adapter_digest == report136_digest()
            and (work44.direct_pair_count, work44.source_codisplay_pair_count,
                 work44.terminal_comparability_pair_count) == (71, 77, 124)
            and (len(work44.scope.source_support),
                 len(work44.scope.terminal_support)) == (188, 236)
            and not work44.scope.path_set_exact
            and len(work44.reach_only_pairs) == 47
            and not work44.source_only_pairs
            and work44.lineage_phantom_paths == 48
            and work44.semantic_native_replay_phantoms == 0
        ):
            return False
        return not enforce_release_digest or (
            bool(EXPECTED_REPORT_DIGEST)
            and report.digest == EXPECTED_REPORT_DIGEST
        )
    return _fails_closed(check)


@lru_cache(maxsize=1)
def report136_digest() -> str:
    return w136.build_work44_adapter().digest


def self_check() -> bool:
    return verify_work137_path_self_witnessing_report(
        build_work137_path_self_witnessing_report(),
        enforce_release_digest=bool(EXPECTED_REPORT_DIGEST),
    )
