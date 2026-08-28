"""Work 205: discovery charter for interacting resolution base change.

This module freezes candidate panels, admission rules, falsifiers, and the
campaign tournament.  It constructs no comparison square and proves no base-
change theorem.  Predecessor evidence is checked by hash only and is never
replayed.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


__all__ = [
    "WORK205_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "IMMUTABLE_PINS", "EvidenceCut", "TypedField", "ResolutionPanel",
    "ProbeSpecification", "TournamentCriterion", "LoadBearingFalsifier",
    "PromotionRule", "WorkTarget", "CharterControls",
    "Work205ResolutionBaseChangeCharterReport",
    "build_work205_resolution_base_change_charter_report",
    "verify_work205_resolution_base_change_charter_report", "focused_attacks",
    "self_check",
]


WORK205_IDENTIFIER = "Coh_poly/work205-resolution-base-change-charter/v1"
EXPECTED_REPORT_DIGEST = "8929b8d5b6d012cf307d775c1e7acc9adea2354d1fcf68b6671a203eea20c0aa"

SOURCE_PINS = (
    ("apoly/interaction_atlas_synthesis.py",
     "4a4d45b0e168c236f941076f179b51e005308c1681784451352fb320b1fa8a0d"),
    ("apoly/displayed_state_totalization.py",
     "ff52c0e798773434dc8c8d2d3e653a53c515f23fc62fea58992d108a415c9dd0"),
    ("apoly/nonconstant_native_patch.py",
     "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71"),
    ("apoly/branch_semantic_transport.py",
     "72449c80fd76e62f012f674f8be01112f146492064d113dbac3ba5a87311c1d2"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/proof_relevant_derivations.py",
     "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/interaction_observable_screen.py",
     "969f2fde79216739117dcd481adf01d31cc954e0dcbb9b0133c1a3a82b9e9a73"),
    ("apoly/diagonal_occurrence_fold.py",
     "5804c62db3f1de7f9102b4b580cae28100b61697ad538a37c1fcaf9b7a8ba543"),
    ("apoly/symbolic_map_n_lift.py",
     "21933231968aad9a45bceb782f1a4d21d6ee6857cc6f09f5c848722b4fad546c"),
    ("apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
    ("apoly/interaction_exact_promotion_review.py",
     "c3a0e3687ee511b1d5067996712505d414fcc6cd7dc969104e4b1838a0f99c68"),
)

IMMUTABLE_PINS = (
    ("theory-11.md",
     "6da62cedb068579afe5b2c9a9d4dfba0bb2e4edda795ce9b838e944ddd58941d"),
    ("theorem-ledger-11.json",
     "19ac483439f9be0cf812f0928dadd9e9684f016ba09c74f9beceacaa6a48e0bd"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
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


@dataclass(frozen=True, slots=True)
class EvidenceCut:
    identifier: str
    source_work: int
    frozen_contribution: str
    permitted_use: str
    report_replayed: bool


EVIDENCE_CUT = (
    EvidenceCut("work204-atlas", 204,
                "ten typed charts, five promoted laws, nine reopenable boundaries",
                "successor boundary and next-theorem target", False),
    EvidenceCut("work194-totalization", 194,
                "factor and EML displayed totalizations and lossy sharing fold",
                "literal finite cellular resolutions", False),
    EvidenceCut("work195-native", 195,
                "nonconstant triangle-square integral carrier",
                "shared-incidence and non-Boolean control", False),
    EvidenceCut("work196-branch", 196,
                "root local system, deck transport, jets, discriminant",
                "branch-diagonal equivariance panel", False),
    EvidenceCut("work197-proof", 197,
                "proof-lift ladder and relative cokernel Z^3",
                "additive one-constructor repair baseline", False),
    EvidenceCut("work126-etp", 126,
                "literal ETP paths and declared-cell discipline",
                "new Peiffer constructor boundary", False),
    EvidenceCut("work198-factor", 198,
                "COPY ideal, exact factor errors, observable collisions",
                "ideal/conormal transport panel", False),
    EvidenceCut("work199-fold", 199,
                "EML/factor chain folds, HDAG cone, history nerve",
                "resolution matrices and controls", False),
    EvidenceCut("work200-observer", 200,
                "metric, stability, curvature, schedule, and cost forks",
                "target-specific extraction panel", False),
    EvidenceCut("work202-diagonal", 202,
                "typed diagonal theorem and disjoint lazy lift",
                "base-change theorem seed", False),
    EvidenceCut("work190-index", 190,
                "symbolic Map_N observation and legal schedules",
                "lazy representation mechanism", False),
    EvidenceCut("work166-hdag", 166,
                "40-to-6 realization and pairwise-without-joint history",
                "resolution-sensitive failure controls", False),
    EvidenceCut("work203-review", 203,
                "independent five-law promotion discipline",
                "review template only", False),
)


@dataclass(frozen=True, slots=True)
class TypedField:
    identifier: str
    role: str
    admission: str
    inferred_from_semantics: bool


TYPED_FIELDS = (
    TypedField("semantic-domain", "where every local map is defined",
               "literal guard and closure under the proposed composite", False),
    TypedField("occurrence-source", "history/occurrence-rich semantic carrier",
               "typed state objects and occurrence tokens", False),
    TypedField("shared-target", "released/shared semantic carrier",
               "typed quotient or diagonal map", False),
    TypedField("semantic-fold", "map from rich to shared values/states",
               "total guarded components and exact naturality", False),
    TypedField("chain-resolution", "integral presentation of one carrier",
               "ordered bases, integer boundaries, and d squared zero", False),
    TypedField("chain-fold", "cellular realization of a semantic fold",
               "degreewise matrices and chain-square commutation", False),
    TypedField("vertical-comparison", "map between two resolutions",
               "integral chain map plus semantic compatibility", False),
    TypedField("base-change-square", "four-map comparison datum",
               "literal equality or named homotopy of the two composites", False),
    TypedField("kernel-complex", "degreewise kernel in a declared presentation",
               "exact basis extraction and induced differential", False),
    TypedField("mapping-cone", "relative chain presentation of a map",
               "explicit cone differential and sign convention", False),
    TypedField("contraction", "constructive acyclicity witness",
               "literal homotopy matrices satisfying every identity", False),
    TypedField("copy-ideal", "transverse occurrence defect",
               "declared polynomial ring and ideal generator", False),
    TypedField("conormal-tangent", "first-order defect I/I squared",
               "explicit quotient or coefficient map", False),
    TypedField("branch-transport", "sheet/germ/jet local system",
               "composable transition maps and branch tokens", False),
    TypedField("proof-boundary", "typed pair of derivation paths",
               "literal paths, signatures, and exact adapter", False),
    TypedField("proof-constructor", "proof-relevant comparison cell",
               "new explicit declaration binding the boundary", False),
    TypedField("shared-incidence", "interaction between indexed blocks",
               "one literal common state, edge, or face", False),
    TypedField("observation-closure", "finite subcarrier sufficient for observation",
               "closure/halo rule and exact boundary test", False),
    TypedField("typed-reindexing", "transport of indexed structure",
               "bijection carrying guards, tokens, and incidence", False),
    TypedField("metric-cost-algebra", "declared observer/extraction target",
               "weights, aggregation, and comparison order", False),
    TypedField("semantic-certificate", "exact anchor shared by realizations",
               "symbolic identity or verified typed diagram", False),
    TypedField("evidence-scope", "bounded versus generic status",
               "positive witness, falsifier, and reopening datum", False),
)


@dataclass(frozen=True, slots=True)
class ResolutionPanel:
    identifier: str
    semantic_fold: str
    first_resolution: str
    second_resolution_candidate: str
    required_square: str
    required_positive: tuple[str, ...]
    required_negative: str
    retained_tokens: tuple[str, ...]
    theorem_preclaimed: bool


PANELS = (
    ResolutionPanel(
        "factor-star-subdivision", "three defect leaves release to one pending state",
        "Work199 integral star (4,3) to interval (2,1)",
        "oriented edge-subdivided star (7,6) to subdivided interval (3,2)",
        "subdivision-source then refined fold equals coarse fold then subdivision-target",
        ("integral chain commutation", "explicit subdivision/collapse homotopies",
         "kernel/cone comparison", "COPY ideal and conormal transport"),
        "one individually valid chain map choice whose square does not commute",
        ("three defect labels", "released state", "COPY generator delta"), False,
    ),
    ResolutionPanel(
        "eml-diamond-split", "expanded occurrence state releases to shared EML state on u>0",
        "one Work199 displayed component (5,5,1) to interval (3,2,0)",
        "an integral target-plus-contractible-kernel split/contraction resolution",
        "displayed fold and split fold are joined by guarded integral comparison maps",
        ("unimodular basis data", "literal kernel contraction",
         "induced cone comparison", "uL/uR occurrence-token accounting"),
        "semantic endpoint agreement without a commuting chain square",
        ("uL", "uR", "shared u", "positivity guard", "diamond token"), False,
    ),
)


@dataclass(frozen=True, slots=True)
class ProbeSpecification:
    identifier: str
    work: int
    question: str
    mandatory_positive: str
    mandatory_control: str
    cheap_alternative: str


PROBES = (
    ProbeSpecification(
        "factor-resolution", 206, "does subdivision commute with the factor fold?",
        "one exact integral resolution square with comparison homotopies",
        "a noncommuting but superficially semantic square",
        "retain a basis-change resolution if geometric subdivision exposes no distinction"),
    ProbeSpecification(
        "eml-resolution", 207, "does the occurrence contraction survive a second resolution?",
        "one guarded integral comparison square preserving occurrence tokens",
        "endpoint equality without chain commutation",
        "test a mapping-cylinder resolution if split bases are too rigid"),
    ProbeSpecification(
        "interacting-index", 208, "what replaces disjoint Map_N under shared incidence?",
        "a lazy family with one real gluing and finite closure observation",
        "naive restriction cutting the shared boundary",
        "compare path, cycle, and star index graphs cheaply before selecting one"),
    ProbeSpecification(
        "branch-diagonal", 209, "is the diagonal tangent law deck-equivariant?",
        "branch-consistent value and tangent transport square",
        "one-sided branch erasure plus discriminant failure",
        "test sheet, germ, and relation charts independently"),
    ProbeSpecification(
        "proof-repair", 210, "what changes after one explicit Peiffer constructor?",
        "additive constructor and recomputed relative proof module",
        "native square and triangle remain unfilled without their adapters",
        "screen both orientations but admit only one literal constructor"),
    ProbeSpecification(
        "factor-transport", 211, "does the COPY ideal/conormal survive base change?",
        "exact ideal and first-order transport through the factor square",
        "old or new collision for the richer factor candidate",
        "try coefficient-resolved Newton/tropical data without completeness claims"),
    ProbeSpecification(
        "observer-extraction", 212, "can one semantic class support target-specific extraction?",
        "two declared algebras with exact certificates and explicit winners",
        "winner changes or ties when the algebra changes",
        "bounded e-graph congruence and affine schedule comparisons remain baselines"),
)


@dataclass(frozen=True, slots=True)
class TournamentCriterion:
    identifier: str
    weight: int
    question: str


TOURNAMENT = (
    TournamentCriterion("literal-base-change", 5,
                        "does the lane join two actual resolutions or interacting fibers?"),
    TournamentCriterion("exactness", 5,
                        "are its central identities exact rather than proxy-only?"),
    TournamentCriterion("hypothesis-discrimination", 4,
                        "does a control isolate a necessary hypothesis?"),
    TournamentCriterion("cross-lineage-recurrence", 3,
                        "does the same typed role recur independently?"),
    TournamentCriterion("obstruction-quality", 4,
                        "is failure measured with a reopening datum?"),
    TournamentCriterion("lazy-scalability", 2,
                        "can finite observation avoid ambient materialization?"),
    TournamentCriterion("construction-cost", 2,
                        "is the next exact deepening bounded and auditable?"),
)


@dataclass(frozen=True, slots=True)
class LoadBearingFalsifier:
    identifier: str
    tempting_claim: str
    required_counterevidence: str
    reopening_datum: str


FALSIFIERS = (
    LoadBearingFalsifier("semantic-implies-chain-square",
        "semantic endpoint commutation forces chain commutation",
        "same values with unequal chain composites", "literal chain-square witness"),
    LoadBearingFalsifier("chain-square-implies-cone-equivalence",
        "any commuting chain square transports cone homology",
        "vertical map failing the required quasi-isomorphism",
        "vertical quasi-isomorphisms or explicit cone contraction"),
    LoadBearingFalsifier("vertical-equivalence-without-square",
        "vertical equivalences suffice without horizontal compatibility",
        "noncommuting square with good vertical maps", "commuting square or coherent homotopy"),
    LoadBearingFalsifier("universal-cone", "one cone measures fold loss in every resolution",
        "acyclic factor/EML versus HDAG rank-34 cone", "comparison maps between resolutions"),
    LoadBearingFalsifier("disjoint-is-interacting",
        "a direct sum proves laws for shared-incidence families",
        "restriction that cuts a common state or edge", "closure/halo theorem"),
    LoadBearingFalsifier("observation-without-closure",
        "arbitrary index subsets are subcomplexes",
        "boundary escaping the observed set", "incidence-closed observation"),
    LoadBearingFalsifier("ambient-enumeration", "interaction requires enumerating N",
        "finite halo observation at N=10^12", "proven unavoidable global dependence"),
    LoadBearingFalsifier("branch-erasure", "released root values recover deck transport",
        "one-sided sheet erasure breaks equivariance", "zero holonomy and compatible sections"),
    LoadBearingFalsifier("discriminant-erasure", "the branch-diagonal law extends through zero",
        "undefined log/jet and singular relation derivative", "ramified or singular replacement chart"),
    LoadBearingFalsifier("proof-inference", "a commuting square creates a proof constructor",
        "unfilled native square after Peiffer repair", "signature adapter plus constructor"),
    LoadBearingFalsifier("factor-completeness", "one enriched observable determines factors",
        "retained or newly discovered collision", "proved separating theorem on a declared class"),
    LoadBearingFalsifier("canonical-cost", "semantic equivalence selects one realization",
        "opposite target-algebra winners", "fixed hardware/resource algebra"),
    LoadBearingFalsifier("schedule-is-decomposition", "affine scheduling changes algebraic decomposition",
        "same-instance schedule versus changed operation multiset", "typed cross-level rewrite"),
    LoadBearingFalsifier("dimension-ontology", "cell dimension globally determines operation meaning",
        "same-dimensional branch/proof/native/semantic cells with distinct admission",
        "equivalence preserving every typed field"),
)


@dataclass(frozen=True, slots=True)
class PromotionRule:
    identifier: str
    requirement: str


PROMOTION_RULES = (
    PromotionRule("tournament-first", "a lane is deepened only after Work 213 scoring"),
    PromotionRule("two-sectors", "a promoted generic law has two independent typed instances"),
    PromotionRule("literal-square", "all four maps and the square witness are explicit"),
    PromotionRule("separate-hypotheses", "semantic, chain, branch, proof, factor, and observer assumptions remain separate"),
    PromotionRule("positive-and-falsifier", "each law retains a positive instance and minimal counterexample"),
    PromotionRule("independent-review", "Work 215 reconstructs before importing production conclusions"),
    PromotionRule("no-ontology", "promotion never identifies optional carriers or freezes failed lanes permanently"),
)


@dataclass(frozen=True, slots=True)
class WorkTarget:
    work: int
    target: str


WORK_TARGETS = (
    WorkTarget(205, "charter and frozen evidence cut"),
    WorkTarget(206, "factor two-resolution square"),
    WorkTarget(207, "guarded EML two-resolution square"),
    WorkTarget(208, "minimally interacting lazy indexed family"),
    WorkTarget(209, "branch-equivariant diagonal square"),
    WorkTarget(210, "one additive Peiffer constructor and proof defect"),
    WorkTarget(211, "COPY ideal/conormal and factor-separation probe"),
    WorkTarget(212, "declared observer extraction and baseline comparison"),
    WorkTarget(213, "preregistered evidence tournament"),
    WorkTarget(214, "largest exact base-change theorem after bounded iteration"),
    WorkTarget(215, "independent reconstruction and exact-first promotion"),
    WorkTarget(216, "base-change atlas, Theory/Ledger 12, and read-only capstone"),
)


@dataclass(frozen=True, slots=True)
class CharterControls:
    predecessor_report_replayed: bool
    comparison_square_constructed: bool
    theorem_preclaimed: bool
    totalization_made_ontology: bool
    mapping_cone_made_universal: bool
    branch_labels_erased: bool
    proof_constructor_inferred: bool
    factor_observable_called_complete: bool
    cost_algebra_made_canonical: bool
    disjoint_family_called_interacting: bool
    ambient_family_enumerated: bool
    dimension_made_operation_ontology: bool
    theory11_mutated: bool
    ledger11_mutated: bool


@dataclass(frozen=True, slots=True)
class Work205ResolutionBaseChangeCharterReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    immutable_pins: tuple[tuple[str, str], ...]
    evidence_cut: tuple[EvidenceCut, ...]
    typed_fields: tuple[TypedField, ...]
    panels: tuple[ResolutionPanel, ...]
    probes: tuple[ProbeSpecification, ...]
    tournament: tuple[TournamentCriterion, ...]
    falsifiers: tuple[LoadBearingFalsifier, ...]
    promotion_rules: tuple[PromotionRule, ...]
    work_targets: tuple[WorkTarget, ...]
    controls: CharterControls
    evidence_count: int
    typed_field_count: int
    panel_count: int
    probe_count: int
    tournament_weight: int
    falsifier_count: int
    promotion_rule_count: int
    campaign_work_count: int
    governing_rule: str
    theorem_target: str
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid(pins: tuple[tuple[str, str], ...]) -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in pins
    )


def build_work205_resolution_base_change_charter_report(
) -> Work205ResolutionBaseChangeCharterReport:
    return _seal(Work205ResolutionBaseChangeCharterReport(
        WORK205_IDENTIFIER, SOURCE_PINS, IMMUTABLE_PINS, EVIDENCE_CUT,
        TYPED_FIELDS, PANELS, PROBES, TOURNAMENT, FALSIFIERS, PROMOTION_RULES,
        WORK_TARGETS, CharterControls(
            False, False, False, False, False, False, False, False, False,
            False, False, False, False, False,
        ), len(EVIDENCE_CUT), len(TYPED_FIELDS), len(PANELS), len(PROBES),
        sum(row.weight for row in TOURNAMENT), len(FALSIFIERS),
        len(PROMOTION_RULES), len(WORK_TARGETS), "freeze evidence, not ontology",
        "typed base change between two interacting cellular resolutions of one semantic fold",
        (
            "the charter constructs no resolution square or theorem",
            "semantic commutation does not imply chain commutation",
            "chain commutation alone does not imply cone equivalence",
            "no mapping cone is called a presentation-independent history defect",
            "the indexed target is not replaced by a disjoint direct sum",
            "branch, proof, factor, metric, and cost data retain separate admission",
            "one Peiffer constructor will not infer native proof cells",
            "no factor observable or cost algebra is declared canonical",
            "object-per-dimension is not frozen into one operation per rank",
            "Theory and Ledger 11 remain immutable",
            "predecessor modules are hashed, not replayed",
            "no failed adapter is declared permanently impossible",
        ), "",
    ))


def verify_work205_resolution_base_change_charter_report(
    report: Work205ResolutionBaseChangeCharterReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work205ResolutionBaseChangeCharterReport:
            return False
        if report.identifier != WORK205_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or report.immutable_pins != IMMUTABLE_PINS:
            return False
        if check_files and not (_pins_valid(SOURCE_PINS) and _pins_valid(IMMUTABLE_PINS)):
            return False
        if report.evidence_cut != EVIDENCE_CUT \
                or any(row.report_replayed for row in report.evidence_cut):
            return False
        if report.typed_fields != TYPED_FIELDS or any(
                row.inferred_from_semantics or not row.admission
                for row in report.typed_fields):
            return False
        if report.panels != PANELS or tuple(row.identifier for row in report.panels) != (
                "factor-star-subdivision", "eml-diamond-split") \
                or any(row.theorem_preclaimed or not row.required_positive
                       or not row.required_negative for row in report.panels):
            return False
        if report.probes != PROBES or tuple(row.work for row in report.probes) \
                != tuple(range(206, 213)):
            return False
        if report.tournament != TOURNAMENT or sum(row.weight for row in report.tournament) != 25:
            return False
        if report.falsifiers != FALSIFIERS or any(
                not row.required_counterevidence or not row.reopening_datum
                for row in report.falsifiers):
            return False
        if report.promotion_rules != PROMOTION_RULES or report.work_targets != WORK_TARGETS:
            return False
        if any(asdict(report.controls).values()):
            return False
        return (
            (report.evidence_count, report.typed_field_count, report.panel_count,
             report.probe_count, report.tournament_weight, report.falsifier_count,
             report.promotion_rule_count, report.campaign_work_count)
            == (13, 22, 2, 7, 25, 14, 7, 12)
            and report.governing_rule == "freeze evidence, not ontology"
            and "typed base change" in report.theorem_target
            and len(report.nonclaims) == 12
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work205ResolutionBaseChangeCharterReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work205_resolution_base_change_charter_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("evidence-replayed", replace(report, evidence_cut=(replace(
            report.evidence_cut[0], report_replayed=True), *report.evidence_cut[1:]),
            digest=""), True),
        ("field-inferred", replace(report, typed_fields=(replace(
            report.typed_fields[0], inferred_from_semantics=True),
            *report.typed_fields[1:]), digest=""), True),
        ("panel-theorem", replace(report, panels=(replace(
            report.panels[0], theorem_preclaimed=True), report.panels[1]),
            digest=""), True),
        ("probe-shortfall", replace(report, probe_count=6, digest=""), True),
        ("rubric-drift", replace(report, tournament_weight=24, digest=""), True),
        ("falsifier-erased", replace(report, falsifiers=(replace(
            report.falsifiers[0], reopening_datum=""), *report.falsifiers[1:]),
            digest=""), True),
        ("predecessor-replay", replace(report, controls=replace(
            report.controls, predecessor_report_replayed=True), digest=""), True),
        ("theorem-preclaim", replace(report, controls=replace(
            report.controls, theorem_preclaimed=True), digest=""), True),
        ("cone-universal", replace(report, controls=replace(
            report.controls, mapping_cone_made_universal=True), digest=""), True),
        ("branch-erased", replace(report, controls=replace(
            report.controls, branch_labels_erased=True), digest=""), True),
        ("proof-inferred", replace(report, controls=replace(
            report.controls, proof_constructor_inferred=True), digest=""), True),
        ("factor-complete", replace(report, controls=replace(
            report.controls, factor_observable_called_complete=True), digest=""), True),
        ("disjoint-called-interacting", replace(report, controls=replace(
            report.controls, disjoint_family_called_interacting=True), digest=""), True),
        ("dimension-ontology", replace(report, controls=replace(
            report.controls, dimension_made_operation_ontology=True), digest=""), True),
        ("predecessor-mutated", replace(report, controls=replace(
            report.controls, theory11_mutated=True), digest=""), True),
    )
    return tuple((label, not verify_work205_resolution_base_change_charter_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work205ResolutionBaseChangeCharterReport:
    report = build_work205_resolution_base_change_charter_report()
    if not verify_work205_resolution_base_change_charter_report(report):
        raise AssertionError("Work205 charter verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work205 charter focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
