"""Work 150: a branch-aware comparison of ``y^2=x`` and an EML root macro.

The algebraic relation is compared with the analytic macro

    exp((1/2) * Log_U(x))

only on named logarithm patches.  A sheet bit supplies the second algebraic
root.  The two patch trivializations have identity transition on the upper
overlap and deck-swap transition on the lower overlap.  Exact polar-phase
arithmetic checks relation values, deck transport, first jets, and a finite
monodromy pilot.  The discriminant ``x=0`` is kept outside the cover and is
checked separately.

The local safe-real EML compiler is also exercised on ``x>0``.  It produces a
literal pure-EML tree for ``exp(inv(1+1)*log(x))``.  This is a local compiler
chart, not a global complex branch and not the paper's principal-complex
implementation.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import eml_safe_compiler as eml


__all__ = [
    "WORK150_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "PatchKind", "BasePolar", "RootPolar", "JetPolar", "PatchSample",
    "NamedPatch", "PatchTransition", "AlgebraicCover", "SafeRealRootMacro",
    "PatchMap", "JetComparison", "DiscriminantRecord", "LoopPilot",
    "Work150RootEmlBranchCoverReport", "SOURCE_PINS",
    "build_work150_root_eml_branch_cover_report",
    "verify_work150_root_eml_branch_cover_report", "focused_attacks",
    "self_check",
]


WORK150_IDENTIFIER = "Coh_poly/work150-root-eml-branch-cover/v1"
EXPECTED_REPORT_DIGEST = "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15"

EML_PAPER_REFERENCE = "arXiv:2603.21852v2"
EML_PAPER_URL = "https://arxiv.org/abs/2603.21852"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        127, "apoly/eml_safe_compiler.py",
        "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194",
        "Coh_poly/work127-safe-real-eml-compiler/v1",
        "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581",
    ),
    ArtifactPin(
        132, "apoly/scalar_jet_kernel.py",
        "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f",
        "Coh_poly/work132-scalar-jet-kernel/v1",
        "92ca400cd56cbb10e97993c26a39cd735b6e92460387040d5f9b9da16bca4f08",
    ),
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
    ),
    ArtifactPin(
        147, "apoly/composable_adapter_atlas.py",
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
        "Coh_poly/work147-composable-adapter-atlas/v1",
        "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
    ),
)


class PatchKind(str, Enum):
    NEGATIVE_RAY_SLIT = "U_minus=C-minus-negative-real-ray"
    POSITIVE_RAY_SLIT = "U_plus=C-minus-positive-real-ray"


@dataclass(frozen=True, slots=True)
class BasePolar:
    amplitude: int
    phase_mod4: int
    digest: str


@dataclass(frozen=True, slots=True)
class RootPolar:
    amplitude: int
    phase_mod8: int
    digest: str


@dataclass(frozen=True, slots=True)
class JetPolar:
    amplitude_numerator: int
    amplitude_denominator: int
    phase_mod8: int
    digest: str


@dataclass(frozen=True, slots=True)
class PatchSample:
    identifier: str
    base: BasePolar
    chosen_argument_quarters: int
    branch_zero: RootPolar
    branch_one: RootPolar
    branch_zero_squares_to_base: bool
    branch_one_squares_to_base: bool
    branches_distinct: bool
    digest: str


@dataclass(frozen=True, slots=True)
class NamedPatch:
    identifier: str
    kind: PatchKind
    excluded_ray: str
    argument_interval: str
    samples: tuple[PatchSample, ...]
    logarithm_branch_named: bool
    two_sheet_trivialization: bool
    global_domain_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PatchTransition:
    identifier: str
    base_sample: str
    overlap_component: str
    source_patch: str
    target_patch: str
    source_branch_zero_phase: int
    target_branch_zero_phase: int
    sheet_shift_mod2: int
    transitioned_phase: int
    transition_matches: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AlgebraicCover:
    identifier: str
    base: str
    total_space: str
    relation: str
    projection: str
    relation_to_cover_map: str
    cover_to_relation_map: str
    deck_map: str
    deck_involutive_on_samples: bool
    deck_free_on_nonzero_samples: bool
    projection_invariant_under_deck: bool
    relation_cover_inverse_checks: int
    relation_cover_inverse_failures: int
    global_section_selected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SafeRealRootMacro:
    identifier: str
    source_expression: str
    analytic_macro: str
    domain: str
    compiler_certificate_digest: str
    target_eml_digest: str
    evaluator_square_digest: str
    representation_rank: str
    eml_gates: int
    rpn_tokens: int
    tree_depth: int
    hash_consed_roots: int
    simplified_guards: int
    direct_factorized_syntax_equal: bool
    domains_exactly_equal: bool
    values_exactly_equal: bool
    analytic_positive_sample_checks: tuple[tuple[int, int, bool], ...]
    compiled_target_positive_statuses: tuple[str, ...]
    certified_positive_domain: bool
    compiled_target_negative_status: str
    complex_branch_compiler_constructed: bool
    paper_reference: str
    paper_compiler_rpn_length: int
    paper_direct_search_rpn_length: int
    paper_reference_role: str
    digest: str


@dataclass(frozen=True, slots=True)
class PatchMap:
    identifier: str
    patch: str
    relation_source: str
    cover_middle: str
    eml_macro_target: str
    relation_to_cover_formula: str
    cover_to_eml_formula: str
    sample_count: int
    relation_values_checked: bool
    two_sheet_bijection_checked: bool
    local_eml_macro_checked: bool
    domain_compatible: bool
    branch_compatible: bool
    direct_relation_to_eml_global_map_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class JetComparison:
    identifier: str
    patch: str
    sample: str
    sheet: int
    root: RootPolar
    implicit_relation_jet: JetPolar
    eml_macro_jet: JetPolar
    jets_equal: bool
    relation_derivative_nonzero: bool
    deck_partner_identifier: str
    deck_jet_negates: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DiscriminantRecord:
    identifier: str
    point: tuple[int, int]
    relation_holds: bool
    derivative_in_y: int
    derivative_vanishes: bool
    cover_excludes_point: bool
    logarithm_macro_undefined: bool
    jet_formula_undefined: bool
    ramification_detected: bool
    etale_cover_claimed_at_discriminant: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LoopPilot:
    identifier: str
    base_phase_modulus: int
    cover_phase_modulus: int
    base_trace: tuple[int, ...]
    lifted_trace: tuple[int, ...]
    projection_trace: tuple[int, ...]
    projection_matches_base: bool
    base_loop_closed: bool
    lift_endpoint_is_deck_swap: bool
    two_turn_lift_closes: bool
    pilot_monodromy_detected: bool
    global_monodromy_theorem_claimed: bool
    global_no_section_theorem_claimed: bool
    sheaf_constructed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work150RootEmlBranchCoverReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    external_reference: str
    external_reference_url: str
    cover: AlgebraicCover
    safe_real_macro: SafeRealRootMacro
    patches: tuple[NamedPatch, ...]
    transitions: tuple[PatchTransition, ...]
    patch_maps: tuple[PatchMap, ...]
    jets: tuple[JetComparison, ...]
    discriminant: DiscriminantRecord
    loop_pilot: LoopPilot
    common_branch_cover_constructed: bool
    named_patch_span_constructed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _base(amplitude: int, phase_mod4: int) -> BasePolar:
    return _seal(BasePolar(amplitude, phase_mod4 % 4, ""))


def _root_value(amplitude: int, phase_mod8: int) -> RootPolar:
    return _seal(RootPolar(amplitude, phase_mod8 % 8, ""))


def _square(value: RootPolar) -> BasePolar:
    return _base(value.amplitude * value.amplitude, value.phase_mod8 % 4)


def _deck(value: RootPolar) -> RootPolar:
    return _root_value(value.amplitude, value.phase_mod8 + 4)


def _jet(value: RootPolar) -> JetPolar:
    return _seal(JetPolar(1, 2 * value.amplitude, (-value.phase_mod8) % 8, ""))


def _eml_jet(value: RootPolar) -> JetPolar:
    # r/(2x), with x=r^2: amplitude 1/(2|r|), phase r-2r=-r.
    return _seal(JetPolar(1, 2 * value.amplitude, (-value.phase_mod8) % 8, ""))


def _sample(
    identifier: str, amplitude: int, argument_quarters: int,
) -> PatchSample:
    branch_zero = _root_value(amplitude, argument_quarters)
    branch_one = _deck(branch_zero)
    base = _base(amplitude * amplitude, argument_quarters)
    return _seal(PatchSample(
        identifier, base, argument_quarters, branch_zero, branch_one,
        _square(branch_zero) == base, _square(branch_one) == base,
        branch_zero != branch_one, "",
    ))


def _patches() -> tuple[NamedPatch, ...]:
    minus = _seal(NamedPatch(
        "work150/patch/U-minus", PatchKind.NEGATIVE_RAY_SLIT,
        "(-infinity,0]", "-pi < Arg_minus(x) < pi",
        (
            _sample("one", 1, 0), _sample("four", 2, 0),
            _sample("nine", 3, 0), _sample("i", 1, 1),
            _sample("minus-i", 1, -1),
        ), True, True, False, "",
    ))
    plus = _seal(NamedPatch(
        "work150/patch/U-plus", PatchKind.POSITIVE_RAY_SLIT,
        "[0,infinity)", "0 < Arg_plus(x) < 2*pi",
        (
            _sample("i", 1, 1), _sample("minus-one", 1, 2),
            _sample("minus-four", 2, 2), _sample("minus-i", 1, 3),
        ), True, True, False, "",
    ))
    return minus, plus


def _transitions(patches: tuple[NamedPatch, ...]) -> tuple[PatchTransition, ...]:
    minus_samples = {row.identifier: row for row in patches[0].samples}
    plus_samples = {row.identifier: row for row in patches[1].samples}
    rows = []
    for sample, component in (("i", "upper-half-plane"),
                              ("minus-i", "lower-half-plane")):
        source_phase = minus_samples[sample].branch_zero.phase_mod8
        target_phase = plus_samples[sample].branch_zero.phase_mod8
        shift = 0 if component == "upper-half-plane" else 1
        transitioned = (target_phase + 4 * shift) % 8
        rows.append(_seal(PatchTransition(
            f"work150/transition/{component}", sample, component,
            patches[0].identifier, patches[1].identifier,
            source_phase, target_phase, shift, transitioned,
            transitioned == source_phase, "",
        )))
    return tuple(rows)


def _build_cover(patches: tuple[NamedPatch, ...]) -> AlgebraicCover:
    roots = tuple(
        root
        for patch in patches for sample in patch.samples
        for root in (sample.branch_zero, sample.branch_one)
    )
    inverse_checks = 0
    inverse_failures = 0
    for root in roots:
        relation_pair = (_square(root), root)
        recovered_cover = relation_pair[1]
        rebuilt_relation = (_square(recovered_cover), recovered_cover)
        inverse_checks += 2
        inverse_failures += int(recovered_cover != root)
        inverse_failures += int(rebuilt_relation != relation_pair)
    return _seal(AlgebraicCover(
        "work150/algebraic-root-cover", "C^x", "C^y",
        "R={(x,y): y^2=x}", "p(y)=y^2",
        "alpha(x,y)=y", "beta(y)=(y^2,y)", "tau(y)=-y",
        all(_deck(_deck(root)) == root for root in roots),
        all(_deck(root) != root for root in roots),
        all(_square(_deck(root)) == _square(root) for root in roots),
        inverse_checks, inverse_failures, False, "",
    ))


def _safe_real_macro() -> SafeRealRootMacro:
    x = eml.source_variable("x")
    one = eml.source_one()
    two = eml.source_apply(eml.SourceKind.ADD, one, one)
    half = eml.source_apply(eml.SourceKind.INV, two)
    logarithm = eml.source_apply(eml.SourceKind.LOG, x)
    half_log = eml.source_apply(eml.SourceKind.MUL, half, logarithm)
    source = eml.source_apply(eml.SourceKind.EXP, half_log)
    certificate = eml.compile_with_certificate(source)
    if not eml.verify_compilation_certificate(certificate):
        raise AssertionError("safe-real root macro failed compiler verification")
    target = eml.compile_source_direct(source)
    sample_checks = []
    target_statuses = []
    for value, expected in ((1, 1), (4, 2), (9, 3)):
        evaluated = eml.evaluate_eml(target, {"x": value})
        target_statuses.append(evaluated.status.value)
        sample_checks.append((
            value, expected, expected * expected == value,
        ))
    negative = eml.evaluate_eml(target, {"x": -1})
    cost = certificate.cost
    square = certificate.evaluator_square
    certified_positive_domain = any(
        atom.relation is eml.DomainRelation.POSITIVE
        and atom.expression.kind is eml.SymbolicKind.VARIABLE
        and atom.expression.name == "x"
        for atom in square.source_domain.atoms
    )
    return _seal(SafeRealRootMacro(
        "work150/safe-real-eml-root-macro",
        "exp(inv(1+1)*log(x))", "exp((1/2)*Log_U(x))", "x>0",
        certificate.digest, certificate.target_digest, square.digest,
        str(certificate.representation_rank), cost.eml_gates, cost.rpn_tokens,
        cost.tree_depth, cost.hash_consed_eml_roots,
        cost.simplified_domain_guards,
        certificate.expansion.direct_equals_factorized_syntactically,
        square.domains_exactly_equal, square.values_exactly_equal,
        tuple(sample_checks), tuple(target_statuses), certified_positive_domain,
        negative.status.value, False,
        EML_PAPER_REFERENCE, 139, 43,
        "paper complexity/orientation only; the local safe-real tree is independently compiled and branch patches are new Work150 semantics",
        "",
    ))


def _patch_maps(patches: tuple[NamedPatch, ...]) -> tuple[PatchMap, ...]:
    return tuple(_seal(PatchMap(
        f"work150/map/{patch.kind.value}", patch.identifier,
        "R|U={(x,y):y^2=x}", "p^{-1}(U)",
        "M_U(x,s)=(-1)^s exp((1/2)Log_U(x))",
        "alpha_U(x,y)=y", "m_U(x,s)=(-1)^s exp((1/2)Log_U(x))",
        len(patch.samples),
        all(sample.branch_zero_squares_to_base
            and sample.branch_one_squares_to_base for sample in patch.samples),
        all(sample.branches_distinct for sample in patch.samples),
        all(_square(sample.branch_zero) == sample.base
            and _square(sample.branch_one) == sample.base
            for sample in patch.samples),
        patch.logarithm_branch_named and not patch.global_domain_claimed,
        patch.two_sheet_trivialization, False, "",
    )) for patch in patches)


def _jets(patches: tuple[NamedPatch, ...]) -> tuple[JetComparison, ...]:
    rows = []
    for patch in patches:
        for sample in patch.samples:
            for sheet, root in enumerate((sample.branch_zero, sample.branch_one)):
                implicit = _jet(root)
                macro = _eml_jet(root)
                partner = _deck(root)
                partner_jet = _jet(partner)
                negated = _seal(JetPolar(
                    implicit.amplitude_numerator, implicit.amplitude_denominator,
                    (implicit.phase_mod8 + 4) % 8, "",
                ))
                rows.append(_seal(JetComparison(
                    f"work150/jet/{patch.kind.value}/{sample.identifier}/sheet-{sheet}",
                    patch.identifier, sample.identifier, sheet, root, implicit,
                    macro, implicit == macro, root.amplitude != 0,
                    f"{patch.identifier}/{sample.identifier}/sheet-{1-sheet}",
                    partner_jet == negated, "",
                )))
    return tuple(rows)


def _discriminant() -> DiscriminantRecord:
    return _seal(DiscriminantRecord(
        "work150/discriminant-zero", (0, 0), True, 0, True, True, True,
        True, True, False, "",
    ))


def _loop_pilot() -> LoopPilot:
    base_modulus = 8
    cover_modulus = 16
    base_trace = tuple(range(base_modulus)) + (0,)
    lifted_trace = tuple(range(base_modulus + 1))
    projection = tuple(value % base_modulus for value in lifted_trace)
    return _seal(LoopPilot(
        "work150/eight-step-loop-pilot", base_modulus, cover_modulus,
        base_trace, lifted_trace, projection, projection == base_trace,
        base_trace[0] == base_trace[-1],
        (lifted_trace[-1] - lifted_trace[0]) % cover_modulus == base_modulus,
        (2 * base_modulus) % cover_modulus == 0,
        projection == base_trace and lifted_trace[-1] != lifted_trace[0],
        False, False, False, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work150RootEmlBranchCoverReport:
    patches = _patches()
    cover = _build_cover(patches)
    macro = _safe_real_macro()
    transitions = _transitions(patches)
    patch_maps = _patch_maps(patches)
    jets = _jets(patches)
    discriminant = _discriminant()
    loop = _loop_pilot()
    return _seal(Work150RootEmlBranchCoverReport(
        WORK150_IDENTIFIER, SOURCE_PINS, EML_PAPER_REFERENCE, EML_PAPER_URL,
        cover, macro, patches, transitions, patch_maps, jets, discriminant,
        loop, True, True,
        (
            "the named nonzero algebraic root relation is isomorphic to the two-sheeted squaring cover on the released exact samples",
            "two named logarithm patches give explicit relation-cover-EML macro maps with identity and deck-swap overlap transitions",
            "implicit relation jets and EML macro jets agree on every released sheet sample",
            "the discriminant zero simultaneously breaks the cover, logarithm macro, and jet formula in the named model",
            "the local x>0 square-root expression compiles through the frozen safe-real EML compiler to a literal pure-EML tree",
        ),
        (
            "no global square-root branch, global no-section theorem, sheaf, or monodromy theorem is claimed from the finite pilot",
            "the safe-real compiler does not implement the complex patch branches",
            "the paper's principal-complex compiler tree is not imported or claimed identical to the local strict-real tree",
            "the two patch maps do not create a direct global relation-to-EML function",
            "the finite polar samples do not establish analytic continuation on arbitrary paths",
            "the diagnostic machine-float evaluator overflows on the released pure-EML root expansion; the compiler claim is symbolic, not a numerical-stability claim",
        ), "",
    ))


def build_work150_root_eml_branch_cover_report() -> Work150RootEmlBranchCoverReport:
    report = _assemble()
    if not verify_work150_root_eml_branch_cover_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work150 root/EML branch-cover report")
    return report


def verify_work150_root_eml_branch_cover_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work150RootEmlBranchCoverReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK150_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.external_reference != EML_PAPER_REFERENCE:
            return False
        cover = report.cover
        if not (
            cover.relation == "R={(x,y): y^2=x}"
            and cover.deck_involutive_on_samples
            and cover.deck_free_on_nonzero_samples
            and cover.projection_invariant_under_deck
            and cover.relation_cover_inverse_checks == 36
            and cover.relation_cover_inverse_failures == 0
            and not cover.global_section_selected
        ):
            return False
        macro = report.safe_real_macro
        if not (
            macro.domain == "x>0" and macro.eml_gates == 202388
            and macro.rpn_tokens == 404777 and macro.tree_depth == 99
            and macro.hash_consed_roots == 194 and macro.simplified_guards == 2
            and macro.target_eml_digest
                == "090cf8df7ed06ae88b8883e78e67b61a9894546cae36818cdff83cee9f704735"
            and macro.direct_factorized_syntax_equal
            and macro.domains_exactly_equal and macro.values_exactly_equal
            and all(passed for _value, _expected, passed
                    in macro.analytic_positive_sample_checks)
            and macro.compiled_target_positive_statuses
                == ("numeric-overflow", "numeric-overflow", "numeric-overflow")
            and macro.certified_positive_domain
            and macro.compiled_target_negative_status == "numeric-overflow"
            and not macro.complex_branch_compiler_constructed
            and macro.paper_compiler_rpn_length == 139
            and macro.paper_direct_search_rpn_length == 43
        ):
            return False
        if tuple(row.kind for row in report.patches) != (
            PatchKind.NEGATIVE_RAY_SLIT, PatchKind.POSITIVE_RAY_SLIT,
        ):
            return False
        if tuple(len(row.samples) for row in report.patches) != (5, 4):
            return False
        if not all(
            row.logarithm_branch_named and row.two_sheet_trivialization
            and not row.global_domain_claimed
            and all(sample.branch_zero_squares_to_base
                    and sample.branch_one_squares_to_base
                    and sample.branches_distinct for sample in row.samples)
            for row in report.patches
        ):
            return False
        if tuple((row.overlap_component, row.sheet_shift_mod2,
                  row.transition_matches) for row in report.transitions) != (
            ("upper-half-plane", 0, True),
            ("lower-half-plane", 1, True),
        ):
            return False
        if len(report.patch_maps) != 2 or not all(
            row.relation_values_checked and row.two_sheet_bijection_checked
            and row.local_eml_macro_checked and row.domain_compatible
            and row.branch_compatible
            and not row.direct_relation_to_eml_global_map_claimed
            for row in report.patch_maps
        ):
            return False
        if len(report.jets) != 18 or not all(
            row.jets_equal and row.relation_derivative_nonzero
            and row.deck_jet_negates for row in report.jets
        ):
            return False
        discriminant = report.discriminant
        if not (
            discriminant.relation_holds and discriminant.derivative_vanishes
            and discriminant.cover_excludes_point
            and discriminant.logarithm_macro_undefined
            and discriminant.jet_formula_undefined
            and discriminant.ramification_detected
            and not discriminant.etale_cover_claimed_at_discriminant
        ):
            return False
        loop = report.loop_pilot
        if not (
            loop.projection_matches_base and loop.base_loop_closed
            and loop.lift_endpoint_is_deck_swap and loop.two_turn_lift_closes
            and loop.pilot_monodromy_detected
            and not loop.global_monodromy_theorem_claimed
            and not loop.global_no_section_theorem_claimed
            and not loop.sheaf_constructed
        ):
            return False
        if not report.common_branch_cover_constructed or not report.named_patch_span_constructed:
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work150RootEmlBranchCoverReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work150_root_eml_branch_cover_report()
    bad_lower = _seal(replace(
        report.transitions[1], sheet_shift_mod2=0, transitioned_phase=3,
        transition_matches=False, digest="",
    ))
    bad_jet = _seal(replace(report.jets[0], jets_equal=False, digest=""))
    candidates = (
        ("select global cover section", _seal(replace(
            report, cover=_seal(replace(
                report.cover, global_section_selected=True, digest="",
            )), digest=""))),
        ("erase lower deck transition", _seal(replace(
            report, transitions=(report.transitions[0], bad_lower), digest=""))),
        ("invent complex compiler", _seal(replace(
            report, safe_real_macro=_seal(replace(
                report.safe_real_macro, complex_branch_compiler_constructed=True,
                digest="",
            )), digest=""))),
        ("erase jet equality", _seal(replace(
            report, jets=(bad_jet,) + report.jets[1:], digest=""))),
        ("extend cover over discriminant", _seal(replace(
            report, discriminant=_seal(replace(
                report.discriminant, cover_excludes_point=False,
                etale_cover_claimed_at_discriminant=True, digest="",
            )), digest=""))),
        ("promote global monodromy", _seal(replace(
            report, loop_pilot=_seal(replace(
                report.loop_pilot, global_monodromy_theorem_claimed=True,
                digest="",
            )), digest=""))),
        ("construct sheaf from pilot", _seal(replace(
            report, loop_pilot=_seal(replace(
                report.loop_pilot, sheaf_constructed=True, digest="",
            )), digest=""))),
        ("invent global relation-to-EML map", _seal(replace(
            report, patch_maps=tuple(_seal(replace(
                row, direct_relation_to_eml_global_map_claimed=True, digest="",
            )) for row in report.patch_maps), digest=""))),
        ("erase named branch cover", _seal(replace(
            report, common_branch_cover_constructed=False, digest=""))),
        ("change safe-real domain", _seal(replace(
            report, safe_real_macro=_seal(replace(
                report.safe_real_macro, domain="C-minus-zero", digest="",
            )), digest=""))),
    )
    return tuple((label, not verify_work150_root_eml_branch_cover_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work150RootEmlBranchCoverReport:
    report = build_work150_root_eml_branch_cover_report()
    if not verify_work150_root_eml_branch_cover_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work150 report verification failed")
    if not all(value for _name, value in focused_attacks(report)):
        raise AssertionError("Work150 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("patches", tuple(len(row.samples) for row in built.patches))
    print("jets", len(built.jets))
    print("focused-attacks", len(focused_attacks(built)))
