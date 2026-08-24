"""Version-pinned positive paths and invariant no-path objects (Work 105).

The selected ``v2`` presentation has two fundamentally different exact path
answers.  The former K0 pair has a certified two-horizontal-cell path, and a
label-count argument proves that length is shortest even when vertical and
structural steps are admitted.  The Work-103/104 octahedral pair has no path
of any finite length by the versioned detector invariant.

These endpoint results do not supply a uniform bound for all reachable pairs.
In particular, the negative object is an invariant derivation rather than a
failed bounded search.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import sympy as sp

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import geometric_normalization as gn
from . import minimal_generator_search as mg
from . import post_audit4_contracts as pc
from . import versioned_geometric_presentation as vp
from . import versioned_kernel_classification as vk
from .proof_recognition import MacroballSnapshot


__all__ = [
    "WORK104_REPORT_DIGEST",
    "WORK104_SOURCE_SHA256",
    "PathCertificateKind",
    "ReachablePairBoundStatus",
    "VersionedGroundPathStep",
    "K0PathMinimalityCertificate",
    "CertifiedK0ShortestPath",
    "O0InvariantNoPath",
    "VersionedPathBoundDisposition",
    "VersionedKernelPathReport",
    "build_k0_path_minimality_certificate",
    "build_certified_k0_shortest_path",
    "build_o0_invariant_no_path",
    "build_versioned_kernel_path_report",
]


WORK104_REPORT_DIGEST = (
    "2cf6f0ec17d9c8da01156c7a16672dab84f923e36dfe19a97dfa71403ac078b8"
)
WORK104_SOURCE_SHA256 = (
    "ba32e484d6ed41d4d7782dbddcdfe07297300440643f25ae5fb5b6c3fed83aae"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _source_sha256() -> str:
    path = Path(__file__).resolve().with_name("versioned_kernel_classification.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _one_count(value: am.Macroball) -> int:
    if type(value) is not am.Macroball:
        raise TypeError("one-count needs one exact arithmetic macroball")
    return sum(
        vertex.label.kind is am.LabelKind.ONE for vertex in value.semantic.vertices
    )


class PathCertificateKind(str, Enum):
    CERTIFIED_SHORTEST_PATH = "certified-shortest-path"
    INVARIANT_NO_FINITE_PATH = "invariant-no-finite-path"


class ReachablePairBoundStatus(str, Enum):
    OPEN_OUTSIDE_EXACT_ENDPOINT = "open-outside-exact-endpoint"


@dataclass(frozen=True)
class VersionedGroundPathStep:
    presentation_digest: str
    ordinal: int
    lift_identifier: str
    lift_digest: str
    inverse_identifier: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_one_count: int
    target_one_count: int
    source_phi_srepr: str
    target_phi_srepr: str
    common_carrier_digest: str
    context_kind: str
    step_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work105-versioned-ground-step-v1",
            self.presentation_digest,
            self.ordinal,
            self.lift_identifier,
            self.lift_digest,
            self.inverse_identifier,
            self.source.digest,
            self.target.digest,
            self.source_one_count,
            self.target_one_count,
            self.source_phi_srepr,
            self.target_phi_srepr,
            self.common_carrier_digest,
            self.context_kind,
        )

    def verifies(
        self,
        total: vp.VersionedTotalMovePresentation | None = None,
    ) -> bool:
        if total is None:
            total = vp.build_versioned_total_move_presentation()
        matches = tuple(
            row for row in total.horizontal.certified_lifts
            if row.identifier == self.lift_identifier
        )
        if len(matches) != 1:
            return False
        lift = matches[0]
        source = pc.tetra_macroball(lift.semantic_generator.source_state.bits)
        target = pc.tetra_macroball(lift.semantic_generator.target_state.bits)
        source_phi = sp.srepr(sp.expand(am.phi_semantic(source)))
        target_phi = sp.srepr(sp.expand(am.phi_semantic(target)))
        return (
            total.verifies()
            and lift.verifies()
            and self.presentation_digest == total.total_digest
            and type(self.ordinal) is int
            and self.ordinal >= 0
            and self.lift_digest == lift.lift_digest
            and self.inverse_identifier == lift.inverse_identifier
            and self.source == MacroballSnapshot.from_macroball(source)
            and self.target == MacroballSnapshot.from_macroball(target)
            and self.source_one_count == _one_count(source)
            and self.target_one_count == _one_count(target)
            and abs(self.target_one_count - self.source_one_count) == 1
            and self.source_phi_srepr == source_phi == "Integer(0)"
            and self.target_phi_srepr == target_phi == "Integer(0)"
            and self.common_carrier_digest
            == lift.common_carrier_digest
            == lift.source_fibre.carrier.digest
            == lift.target_fibre.carrier.digest
            and lift.source_fibre.verifies()
            and lift.target_fibre.verifies()
            and self.context_kind == "exact-closed-ground-object-no-whiskering"
            and total.horizontal.permitted_whiskering == ()
            and total.computad.context_generators == ()
            and self.step_digest == _sha256(self.canonical_payload)
        )


def _build_ground_step(
    ordinal: int,
    lift: vp.DirectedCertifiedLift,
    total: vp.VersionedTotalMovePresentation,
) -> VersionedGroundPathStep:
    source = pc.tetra_macroball(lift.semantic_generator.source_state.bits)
    target = pc.tetra_macroball(lift.semantic_generator.target_state.bits)
    provisional = VersionedGroundPathStep(
        total.total_digest,
        ordinal,
        lift.identifier,
        lift.lift_digest,
        lift.inverse_identifier,
        MacroballSnapshot.from_macroball(source),
        MacroballSnapshot.from_macroball(target),
        _one_count(source),
        _one_count(target),
        sp.srepr(sp.expand(am.phi_semantic(source))),
        sp.srepr(sp.expand(am.phi_semantic(target))),
        lift.common_carrier_digest,
        "exact-closed-ground-object-no-whiskering",
        "",
    )
    result = VersionedGroundPathStep(
        provisional.presentation_digest,
        provisional.ordinal,
        provisional.lift_identifier,
        provisional.lift_digest,
        provisional.inverse_identifier,
        provisional.source,
        provisional.target,
        provisional.source_one_count,
        provisional.target_one_count,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.common_carrier_digest,
        provisional.context_kind,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(total):
        raise AssertionError("a Work-105 ground path step failed replay")
    return result


@dataclass(frozen=True)
class K0PathMinimalityCertificate:
    work101_report_digest: str
    frontier_digest: str
    presentation_digest: str
    source_one_count: int
    target_one_count: int
    required_one_count_change: int
    maximum_horizontal_change_per_step: int
    vertical_one_count_change: int
    structural_one_count_change: int
    lower_bound: int
    achieved_length: int
    shortest_in_full_v2_presentation: bool
    proof_lines: tuple[str, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work105-k0-full-v2-minimality-v1",
            self.work101_report_digest,
            self.frontier_digest,
            self.presentation_digest,
            self.source_one_count,
            self.target_one_count,
            self.required_one_count_change,
            self.maximum_horizontal_change_per_step,
            self.vertical_one_count_change,
            self.structural_one_count_change,
            self.lower_bound,
            self.achieved_length,
            self.shortest_in_full_v2_presentation,
            self.proof_lines,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        search = mg.build_minimal_generator_search()
        total = vp.build_versioned_total_move_presentation()
        predecessor_invariant = gn.frozen_total_invariant_theorem()
        source = gn.all_zero_tetra_macroball()
        target = am.G(())
        horizontal_changes = tuple(
            abs(
                _one_count(pc.tetra_macroball(row.source_state.bits))
                - _one_count(pc.tetra_macroball(row.target_state.bits))
            )
            for row in total.horizontal.semantic_generators
        )
        return (
            search.verifies()
            and search.report_digest == self.work101_report_digest
            == vp.WORK101_REPORT_DIGEST
            and search.frontier.verifies(search.census)
            and self.frontier_digest == search.frontier.frontier_digest
            and search.frontier.endpoint_hamming_distance == 2
            and search.frontier.derived_generator_lower_bound == 2
            and total.verifies()
            and self.presentation_digest == total.total_digest
            and self.source_one_count == _one_count(source) == 0
            and self.target_one_count == _one_count(target) == 2
            and self.required_one_count_change
            == self.target_one_count - self.source_one_count == 2
            and horizontal_changes == (1, 1, 1, 1)
            and self.maximum_horizontal_change_per_step
            == max(horizontal_changes) == 1
            and self.vertical_one_count_change == 0
            and tuple(row.identifier for row in total.computad.vertical_manifest)
            == tuple(row.identifier for row in bf.M_V)
            and self.structural_one_count_change == 0
            and predecessor_invariant.verifies()
            and total.computad.structural_equation_ids
            == predecessor_invariant.structural_equation_ids
            == gn.FROZEN_STRUCTURAL_IDS
            and self.lower_bound
            == (self.required_one_count_change
                + self.maximum_horizontal_change_per_step - 1)
            // self.maximum_horizontal_change_per_step
            == 2
            and self.achieved_length == 2
            and self.shortest_in_full_v2_presentation is True
            and self.proof_lines == (
                "vertical occurrences retain the literal semantic fibre base and change the number of one-labelled semantic vertices by zero",
                "both structural equations are label-preserving oriented reindexings and change the number of one-labelled semantic vertices by zero",
                "each of the four directed horizontal cells changes the number of one-labelled semantic vertices by exactly one",
                "K0 has zero and G(empty) has two one-labelled semantic vertices, so every full-v2 path has at least two total steps",
                "the retained two-cell horizontal path attains the lower bound",
            )
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_k0_path_minimality_certificate() -> K0PathMinimalityCertificate:
    search = mg.build_minimal_generator_search()
    total = vp.build_versioned_total_move_presentation()
    lines = (
        "vertical occurrences retain the literal semantic fibre base and change the number of one-labelled semantic vertices by zero",
        "both structural equations are label-preserving oriented reindexings and change the number of one-labelled semantic vertices by zero",
        "each of the four directed horizontal cells changes the number of one-labelled semantic vertices by exactly one",
        "K0 has zero and G(empty) has two one-labelled semantic vertices, so every full-v2 path has at least two total steps",
        "the retained two-cell horizontal path attains the lower bound",
    )
    provisional = K0PathMinimalityCertificate(
        search.report_digest,
        search.frontier.frontier_digest,
        total.total_digest,
        0,
        2,
        2,
        1,
        0,
        0,
        2,
        2,
        True,
        lines,
        "",
    )
    result = K0PathMinimalityCertificate(
        provisional.work101_report_digest,
        provisional.frontier_digest,
        provisional.presentation_digest,
        provisional.source_one_count,
        provisional.target_one_count,
        provisional.required_one_count_change,
        provisional.maximum_horizontal_change_per_step,
        provisional.vertical_one_count_change,
        provisional.structural_one_count_change,
        provisional.lower_bound,
        provisional.achieved_length,
        provisional.shortest_in_full_v2_presentation,
        provisional.proof_lines,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-105 K0 path lower bound failed replay")
    return result


@dataclass(frozen=True)
class CertifiedK0ShortestPath:
    kind: PathCertificateKind
    work102_path_digest: str
    presentation_identifier: str
    presentation_digest: str
    source: MacroballSnapshot
    intermediate: MacroballSnapshot
    target: MacroballSnapshot
    steps: tuple[VersionedGroundPathStep, ...]
    path_length: int
    phi_trace: tuple[str, ...]
    occurrence_bags: tuple[tuple[am.SignedOccurrence, ...], ...]
    minimality: K0PathMinimalityCertificate
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work105-certified-k0-shortest-path-v1",
            self.kind.value,
            self.work102_path_digest,
            self.presentation_identifier,
            self.presentation_digest,
            self.source.digest,
            self.intermediate.digest,
            self.target.digest,
            tuple(row.step_digest for row in self.steps),
            self.path_length,
            self.phi_trace,
            tuple(tuple((row.sign, row.atoms) for row in bag)
                  for bag in self.occurrence_bags),
            self.minimality.certificate_digest,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        presentation = vp.build_versioned_presentation_report()
        upstream = presentation.endpoint_path
        total = presentation.total
        expected_steps = tuple(
            _build_ground_step(index, lift, total)
            for index, lift in enumerate(upstream.directed_lifts)
        )
        return (
            self.kind is PathCertificateKind.CERTIFIED_SHORTEST_PATH
            and upstream.verifies(total)
            and self.work102_path_digest == upstream.path_digest
            and self.presentation_identifier == total.identifier
            and self.presentation_digest == total.total_digest
            and (self.source, self.intermediate, self.target)
            == (upstream.source, upstream.intermediate, upstream.target)
            and self.steps == expected_steps
            and len(self.steps) == self.path_length == 2
            and all(row.verifies(total) for row in self.steps)
            and self.steps[0].source == self.source
            and self.steps[0].target == self.intermediate
            and self.steps[1].source == self.intermediate
            and self.steps[1].target == self.target
            and self.phi_trace
            == (upstream.source_phi_srepr,
                upstream.intermediate_phi_srepr,
                upstream.target_phi_srepr)
            == ("Integer(0)", "Integer(0)", "Integer(0)")
            and self.occurrence_bags == upstream.occurrence_bags == ((), (), ())
            and self.minimality == build_k0_path_minimality_certificate()
            and self.minimality.verifies()
            and self.minimality.achieved_length == self.path_length
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_certified_k0_shortest_path() -> CertifiedK0ShortestPath:
    presentation = vp.build_versioned_presentation_report()
    upstream = presentation.endpoint_path
    steps = tuple(
        _build_ground_step(index, lift, presentation.total)
        for index, lift in enumerate(upstream.directed_lifts)
    )
    minimality = build_k0_path_minimality_certificate()
    provisional = CertifiedK0ShortestPath(
        PathCertificateKind.CERTIFIED_SHORTEST_PATH,
        upstream.path_digest,
        presentation.total.identifier,
        presentation.total.total_digest,
        upstream.source,
        upstream.intermediate,
        upstream.target,
        steps,
        len(steps),
        (upstream.source_phi_srepr,
         upstream.intermediate_phi_srepr,
         upstream.target_phi_srepr),
        upstream.occurrence_bags,
        minimality,
        "",
    )
    result = CertifiedK0ShortestPath(
        provisional.kind,
        provisional.work102_path_digest,
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.source,
        provisional.intermediate,
        provisional.target,
        provisional.steps,
        provisional.path_length,
        provisional.phi_trace,
        provisional.occurrence_bags,
        provisional.minimality,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-105 certified K0 path failed replay")
    return result


@dataclass(frozen=True)
class O0InvariantNoPath:
    kind: PathCertificateKind
    presentation_identifier: str
    presentation_digest: str
    work104_counterexample_digest: str
    invariant_theorem_digest: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_detector_digest: str
    target_detector_digest: str
    common_phi_srepr: str
    occurrence_bags: tuple[tuple[am.SignedOccurrence, ...], ...]
    search_invoked: bool
    search_radius: int | None
    all_finite_lengths_excluded: bool
    shortest_length: int | None
    finite_upper_bound: int | None
    conclusion: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work105-o0-invariant-no-path-v1",
            self.kind.value,
            self.presentation_identifier,
            self.presentation_digest,
            self.work104_counterexample_digest,
            self.invariant_theorem_digest,
            self.source.digest,
            self.target.digest,
            self.source_detector_digest,
            self.target_detector_digest,
            self.common_phi_srepr,
            tuple(tuple((row.sign, row.atoms) for row in bag)
                  for bag in self.occurrence_bags),
            self.search_invoked,
            self.search_radius,
            self.all_finite_lengths_excluded,
            self.shortest_length,
            self.finite_upper_bound,
            self.conclusion,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        classification = vk.build_versioned_kernel_classification()
        theorem = classification.invariant_theorem
        counterexample = classification.decision.decisive_counterexample
        source = self.source.rebuild()
        target = self.target.rebuild()
        return (
            classification.report_digest == WORK104_REPORT_DIGEST
            and classification.verifies()
            and counterexample.verifies()
            and self.kind is PathCertificateKind.INVARIANT_NO_FINITE_PATH
            and self.presentation_identifier == counterexample.presentation_identifier
            and self.presentation_digest == counterexample.presentation_digest
            and self.work104_counterexample_digest
            == counterexample.certificate_digest
            and self.invariant_theorem_digest == theorem.theorem_digest
            and theorem.arbitrary_finite_path_preservation
            and self.source == counterexample.source
            and self.target == counterexample.target
            and self.source_detector_digest
            == counterexample.source_detector.detector_digest
            == vk.versioned_detector(source).detector_digest
            and self.target_detector_digest
            == counterexample.target_detector.detector_digest
            == vk.versioned_detector(target).detector_digest
            and self.source_detector_digest != self.target_detector_digest
            and self.common_phi_srepr
            == counterexample.source_phi_srepr
            == counterexample.target_phi_srepr
            == "Integer(0)"
            and self.occurrence_bags
            == (counterexample.source_u, counterexample.target_u)
            == ((), ())
            and self.search_invoked is False
            and self.search_radius is None
            and self.all_finite_lengths_excluded is True
            and counterexample.no_path
            and self.shortest_length is None
            and self.finite_upper_bound is None
            and self.conclusion
            == "no finite path in exact M_total/post-audit4/tetra-zero/v2/candidate-0011 from O0 to G(empty)"
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_o0_invariant_no_path() -> O0InvariantNoPath:
    classification = vk.build_versioned_kernel_classification()
    theorem = classification.invariant_theorem
    counterexample = classification.decision.decisive_counterexample
    provisional = O0InvariantNoPath(
        PathCertificateKind.INVARIANT_NO_FINITE_PATH,
        counterexample.presentation_identifier,
        counterexample.presentation_digest,
        counterexample.certificate_digest,
        theorem.theorem_digest,
        counterexample.source,
        counterexample.target,
        counterexample.source_detector.detector_digest,
        counterexample.target_detector.detector_digest,
        counterexample.source_phi_srepr,
        (counterexample.source_u, counterexample.target_u),
        False,
        None,
        True,
        None,
        None,
        "no finite path in exact M_total/post-audit4/tetra-zero/v2/candidate-0011 from O0 to G(empty)",
        "",
    )
    result = O0InvariantNoPath(
        provisional.kind,
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.work104_counterexample_digest,
        provisional.invariant_theorem_digest,
        provisional.source,
        provisional.target,
        provisional.source_detector_digest,
        provisional.target_detector_digest,
        provisional.common_phi_srepr,
        provisional.occurrence_bags,
        provisional.search_invoked,
        provisional.search_radius,
        provisional.all_finite_lengths_excluded,
        provisional.shortest_length,
        provisional.finite_upper_bound,
        provisional.conclusion,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-105 O0 no-path certificate failed replay")
    return result


@dataclass(frozen=True)
class VersionedPathBoundDisposition:
    k0_exact_shortest_length: int
    o0_has_finite_path: bool
    all_equal_phi_pairs_have_finite_bound: bool
    reachable_pair_bound_status: ReachablePairBoundStatus
    universal_reachable_pair_bound: int | None
    reason: str
    disposition_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.k0_exact_shortest_length,
            self.o0_has_finite_path,
            self.all_equal_phi_pairs_have_finite_bound,
            self.reachable_pair_bound_status.value,
            self.universal_reachable_pair_bound,
            self.reason,
        )

    def verifies(
        self,
        positive: CertifiedK0ShortestPath,
        negative: O0InvariantNoPath,
    ) -> bool:
        return (
            positive.verifies()
            and negative.verifies()
            and self.k0_exact_shortest_length == positive.path_length == 2
            and self.o0_has_finite_path is False
            and negative.all_finite_lengths_excluded
            and self.all_equal_phi_pairs_have_finite_bound is False
            and self.reachable_pair_bound_status
            is ReachablePairBoundStatus.OPEN_OUTSIDE_EXACT_ENDPOINT
            and self.universal_reachable_pair_bound is None
            and self.reason
            == "O0 refutes a total finite bound on all equal-Phi pairs; no uniform bound is proved for the remaining reachable pairs"
            and self.disposition_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class VersionedKernelPathReport:
    work104_report_digest: str
    work104_source_sha256: str
    positive: CertifiedK0ShortestPath
    negative: O0InvariantNoPath
    bounds: VersionedPathBoundDisposition
    answer_kinds: tuple[PathCertificateKind, ...]
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work105-versioned-kernel-path-report-v1",
            self.work104_report_digest,
            self.work104_source_sha256,
            self.positive.certificate_digest,
            self.negative.certificate_digest,
            self.bounds.disposition_digest,
            tuple(row.value for row in self.answer_kinds),
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        classification = vk.build_versioned_kernel_classification()
        return (
            classification.verifies()
            and self.work104_report_digest == classification.report_digest
            == WORK104_REPORT_DIGEST
            and self.work104_source_sha256 == _source_sha256()
            == WORK104_SOURCE_SHA256
            and self.positive.verifies()
            and self.negative.verifies()
            and self.positive.presentation_digest
            == self.negative.presentation_digest
            and self.bounds.verifies(self.positive, self.negative)
            and self.answer_kinds == tuple(PathCertificateKind)
            and self.nonclaims == (
                "the K0 length-two theorem is endpoint-specific and does not bound every reachable pair",
                "the O0 object excludes every finite path by invariant and is not a bounded-search timeout",
                "no complexity, diameter, convergence, coherence, FDT, or path-uniqueness theorem is asserted",
                "no claim is made for a different presentation or for every finite local presentation",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_versioned_kernel_path_report() -> VersionedKernelPathReport:
    classification = vk.build_versioned_kernel_classification()
    positive = build_certified_k0_shortest_path()
    negative = build_o0_invariant_no_path()
    reason = (
        "O0 refutes a total finite bound on all equal-Phi pairs; no uniform "
        "bound is proved for the remaining reachable pairs"
    )
    provisional_bounds = VersionedPathBoundDisposition(
        2,
        False,
        False,
        ReachablePairBoundStatus.OPEN_OUTSIDE_EXACT_ENDPOINT,
        None,
        reason,
        "",
    )
    bounds = VersionedPathBoundDisposition(
        provisional_bounds.k0_exact_shortest_length,
        provisional_bounds.o0_has_finite_path,
        provisional_bounds.all_equal_phi_pairs_have_finite_bound,
        provisional_bounds.reachable_pair_bound_status,
        provisional_bounds.universal_reachable_pair_bound,
        provisional_bounds.reason,
        _sha256(provisional_bounds.canonical_payload),
    )
    if not bounds.verifies(positive, negative):
        raise AssertionError("the Work-105 path-bound disposition failed replay")
    nonclaims = (
        "the K0 length-two theorem is endpoint-specific and does not bound every reachable pair",
        "the O0 object excludes every finite path by invariant and is not a bounded-search timeout",
        "no complexity, diameter, convergence, coherence, FDT, or path-uniqueness theorem is asserted",
        "no claim is made for a different presentation or for every finite local presentation",
    )
    provisional = VersionedKernelPathReport(
        classification.report_digest,
        _source_sha256(),
        positive,
        negative,
        bounds,
        tuple(PathCertificateKind),
        nonclaims,
        "",
    )
    result = VersionedKernelPathReport(
        provisional.work104_report_digest,
        provisional.work104_source_sha256,
        provisional.positive,
        provisional.negative,
        provisional.bounds,
        provisional.answer_kinds,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-105 versioned path report failed replay")
    return result
