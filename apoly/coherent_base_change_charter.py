"""Work 217: charter for coherent decorated base change.

This read-only charter freezes typed correction data, probes, controls, and
promotion discipline.  It hashes predecessor surfaces but imports no
predecessor work module and constructs no corrected cone theorem.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK217_IDENTIFIER = "Coh_poly/work217-coherent-base-change-charter/v1"
EXPECTED_REPORT_DIGEST = "dc52b5c50805205379bd8749fe03724eea5422c05e055647d151508805b79f6c"

SOURCE_PINS = (
    ("apoly/resolution_base_change_capstone.py",
     "d2ce829feacecc7d1c6ae3ec3a2213ec71ae3d7c9764a77925b2ab06dd63b18e"),
    ("apoly/typed_resolution_base_change_theorem.py",
     "eaa4070985d2a32561dca53106140b404de520f7262b834236d2c0714d732674"),
    ("apoly/typed_resolution_base_change_review.py",
     "ab46996dbc9e84b2f6492dcc4ae61ecdfa825ebdd307b2d8d8100abfb121c266"),
    ("apoly/factor_resolution_base_change.py",
     "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"),
    ("apoly/eml_resolution_base_change.py",
     "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"),
    ("apoly/interacting_indexed_base_change.py",
     "d595d46e87c2d426f7830f9bcc1aac40361681c7e02069805a6993629125ecdf"),
    ("apoly/branch_diagonal_base_change.py",
     "41f0068113d1f85122d2292b833fc35632f29b247045e2a4a854a1edbc04141d"),
    ("apoly/copy_conormal_factor_separator.py",
     "882b0a546b7f828988f747f6630a20aafbab36b14d9d629192175bb8aa907052"),
    ("apoly/peiffer_additive_extension.py",
     "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"),
    ("apoly/target_specific_extraction.py",
     "25ba3d6f5b2546b6bd1c472cb4a8e8b9526be2c5e295c0c362325554cc2e4e3d"),
    ("apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/chain_split_obstructions.py",
     "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75"),
)

IMMUTABLE_PINS = (
    ("theory-12.md",
     "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"),
    ("theorem-ledger-12.json",
     "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"),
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
    contribution: str
    permitted_use: str
    report_replayed: bool


EVIDENCE_CUT = (
    EvidenceCut("work216-capstone", 216,
                "typed strict/retract base change, four decorations, coherent frontier",
                "immutable predecessor and campaign target", False),
    EvidenceCut("work214-theorem", 214,
                "strict and compatible-retract kernel/cone constructors",
                "Q=0 specialization and vertical hypotheses", False),
    EvidenceCut("work215-review", 215,
                "independent cone sign reconstruction and exact controls",
                "review discipline and sign falsifier", False),
    EvidenceCut("work206-factor", 206,
                "factor subdivision and rank-one broken square",
                "candidate corrected factor panel", False),
    EvidenceCut("work207-eml", 207,
                "EML split and defect ranks (1,1,0)",
                "candidate corrected EML panel", False),
    EvidenceCut("work208-index", 208,
                "shared cyclic incidence and finite closure",
                "overlap/descent probe", False),
    EvidenceCut("work209-branch", 209,
                "affine deck correction and jet/value separation",
                "local-system coefficient probe", False),
    EvidenceCut("work211-factor", 211,
                "COPY conormal and modular collisions",
                "module transport and retained falsifier", False),
    EvidenceCut("work210-proof", 210,
                "additive Peiffer constructor and proof cokernel Z^2",
                "proof-relevant correction-cell probe", False),
    EvidenceCut("work212-extraction", 212,
                "typed filtering, opposite cost winners, bounded term baseline",
                "coherence-aware extraction comparison", False),
    EvidenceCut("work166-hdag", 166,
                "40-to-6 realization and pairwise-without-joint history",
                "HDAG/Work2 comparison target", False),
    EvidenceCut("work199-cones", 199,
                "resolution-sensitive EML/factor/HDAG cones",
                "sharp nontransport controls", False),
    EvidenceCut("work160-split", 160,
                "typed chain split and connecting obstructions",
                "Work2 integral comparison data", False),
)


@dataclass(frozen=True, slots=True)
class TypedField:
    identifier: str
    role: str
    admission: str
    inferred_from_endpoints: bool


TYPED_FIELDS = (
    TypedField("rich-chain", "upper occurrence/history resolution", "finite free Z-chain data", False),
    TypedField("shared-chain", "upper released resolution", "finite free Z-chain data", False),
    TypedField("lower-rich-chain", "lower occurrence/history resolution", "finite free Z-chain data", False),
    TypedField("lower-shared-chain", "lower released resolution", "finite free Z-chain data", False),
    TypedField("upper-fold", "upper horizontal map F", "literal chain map and typed interface", False),
    TypedField("lower-fold", "lower horizontal map G", "literal chain map and typed interface", False),
    TypedField("rich-vertical", "vertical map R", "degreewise integral chain map", False),
    TypedField("shared-vertical", "vertical map S", "degreewise integral chain map", False),
    TypedField("square-defect", "GR-SF", "explicit degreewise matrices", False),
    TypedField("correction-Q", "degree-plus-one nullhomotopy of the defect", "GR-SF=dQ+Qd with typed source/target", False),
    TypedField("cone-convention", "shift and differential signs", "explicit A_n plus C_{n-1} convention", False),
    TypedField("corrected-cone-map", "vertical cone comparison with Q block", "literal block matrix and chain law", False),
    TypedField("vertical-equivalence", "isomorphism/retract/quasi-isomorphism data", "separately named constructive witness", False),
    TypedField("composition", "pasting two corrected squares", "typed compatible boundaries and formula", False),
    TypedField("secondary-defect", "direct-versus-composite correction difference", "explicit cycle or nullhomotopy", False),
    TypedField("coherence-cell", "relation among correction cells", "declared homotopy or proof constructor", False),
    TypedField("branch-coefficient", "sheet/log locally constant data", "local-system transitions and guard", False),
    TypedField("conormal-module", "COPY I/I^2 data", "explicit algebra/module maps", False),
    TypedField("proof-boundary", "ETP paths and signatures", "literal paths, traces, orientation", False),
    TypedField("proof-constructor", "proof-relevant filler", "new additive declaration", False),
    TypedField("observation-closure", "finite incidence-closed subcomplex", "halo formula and boundary test", False),
    TypedField("overlap-square", "intersection/union restriction diagram", "literal maps on closed observations", False),
    TypedField("descent-datum", "compatible local-to-union reconstruction", "exact equalizer/pushout check", False),
    TypedField("required-interface", "fields demanded by extraction", "declared query before costing", False),
    TypedField("cost-algebra", "target-specific realization order", "declared weights and aggregation", False),
    TypedField("evidence-scope", "bounded/generic/promotion status", "positive, falsifier, reopening datum", False),
)


@dataclass(frozen=True, slots=True)
class CandidatePanel:
    identifier: str
    starting_defect: str
    positive_target: str
    mandatory_control: str
    cheap_alternative: str
    theorem_preclaimed: bool


PANELS = (
    CandidatePanel(
        "factor-broken-square", "Work206 target choice has defect ranks (1,1)",
        "integral Q nullhomotopy and corrected cone comparison",
        "prove non-nullhomotopy if Q does not exist",
        "construct a nearby typed target map with a known boundary homotopy", False),
    CandidatePanel(
        "eml-triangular-square", "Work207 twisted split has defect ranks (1,1,0)",
        "guarded integral Q preserving named interface data",
        "retain exact cokernel obstruction if the defect is not nullhomotopic",
        "use a kernel-supported triangular homotopy with the same chain ranks", False),
    CandidatePanel(
        "strict-specialization", "Q=0 and GR=SF",
        "recover the Work214 block-diagonal cone map exactly",
        "a nonzero defect must reject the uncorrected map",
        "small two-term synthetic square", False),
    CandidatePanel(
        "hdag-work2-resolution", "discrete and transition/history presentations differ",
        "one literal comparison map or exact typed obstruction",
        "equal fold endpoints may not identify lineage/history chains",
        "restrict to the smallest P4 or pairwise-without-joint carrier", False),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    identifier: str
    question: str
    positive: str
    falsifier: str
    cheap_fallback: str


PROBES = (
    Probe(218, "corrected-cone", "what block formula realizes a homotopy square?",
          "generic matrix constructor with strict specialization", "wrong sign or missing Q fails",
          "two-term exhaustive fixtures"),
    Probe(219, "factor-eml-sectors", "do old broken squares admit integral corrections?",
          "two independent corrected sectors", "exact non-nullhomotopy obstruction",
          "nearby honest positive square"),
    Probe(220, "composition-coherence", "how do Q-cells paste?",
          "exact composite formula and secondary comparison", "endpoint equality without interchange",
          "three small composable squares"),
    Probe(221, "hdag-work2", "can discrete and transition resolutions be compared?",
          "literal typed chain square", "sharp integral obstruction",
          "smallest P4/history subpanel"),
    Probe(222, "branch-coefficients", "does affine monodromy transport through Q?",
          "value/jet/local-constant compatibility", "branch erasure or discriminant",
          "finite two-sheet panel"),
    Probe(223, "conormal-factor", "does I/I^2 transport through correction/composition?",
          "exact module square", "old/new modular collision",
          "rank-one COPY module"),
    Probe(224, "proof-cells", "can Q or its composition be proof-relevant?",
          "one witnessed additive constructor", "unfilled adapted boundary",
          "Peiffer-sized path pair"),
    Probe(225, "indexed-descent", "do closed overlaps satisfy base change/descent?",
          "intersection/union squares at N=10^12", "missing halo/disjoint substitution",
          "two overlapping two-block observations"),
    Probe(226, "extraction", "does coherence affect admissible/cost extraction?",
          "two cost winners plus exact certificate", "canonical-winner overclaim",
          "bounded term/e-graph baseline"),
)


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int
    question: str


TOURNAMENT = (
    Criterion("exact-correction", 6, "is Q typed and does the corrected cone chain law hold?"),
    Criterion("hypothesis-discrimination", 5, "does a control isolate a necessary sign/map/guard?"),
    Criterion("independent-recurrence", 4, "does the law recur in independent carriers?"),
    Criterion("composition-coherence", 4, "does the lane paste and measure secondary defect?"),
    Criterion("decoration-content", 4, "does it transport meaning beyond bare chains?"),
    Criterion("interaction-descent", 3, "does it handle shared incidence and closed overlaps lazily?"),
    Criterion("obstruction-quality", 2, "is failure exact and reopenable?"),
    Criterion("bounded-cost", 2, "is the next exact deepening auditable?"),
)


@dataclass(frozen=True, slots=True)
class Falsifier:
    identifier: str
    tempting_claim: str
    required_failure: str
    reopening_datum: str


FALSIFIERS = (
    Falsifier("missing-Q", "vertical maps alone define a cone map", "nonzero off-diagonal chain defect", "typed Q"),
    Falsifier("wrong-Q-sign", "either Q sign works", "one sign violates the cone chain law", "consistent cone convention"),
    Falsifier("wrong-Q-degree", "untyped matrix correction suffices", "block dimensions or degree fail", "degree-plus-one map"),
    Falsifier("defect-cycle-is-boundary", "every square defect is nullhomotopic", "integral homotopy equation has no solution", "vanishing obstruction class"),
    Falsifier("square-implies-equivalence", "a corrected cone map is automatically an equivalence", "vertical data changes homology", "vertical equivalence hypotheses"),
    Falsifier("composition-by-endpoints", "equal pasted endpoints imply coherent Q", "direct/composite correction discrepancy", "secondary homotopy"),
    Falsifier("interchange-inferred", "independent Q cells commute", "nonzero Peiffer/secondary class", "declared interchange cell"),
    Falsifier("hdag-endpoint-collapse", "same realized fold identifies history resolutions", "lineage/transition cone mismatch", "literal comparison maps"),
    Falsifier("branch-erasure", "jets determine branch coefficients", "pi*i value defect with equal jet", "local-system field"),
    Falsifier("discriminant-erasure", "branch correction extends through zero", "undefined log/jet", "singular replacement chart"),
    Falsifier("proof-inference", "Q matrix supplies an ETP cell", "missing signature/path constructor", "explicit adapter and constructor"),
    Falsifier("factor-completeness", "transported observer determines factors", "modular collision", "separating theorem"),
    Falsifier("unclosed-overlap", "set intersection is automatically a subcomplex", "escaping boundary", "closure theorem"),
    Falsifier("disjoint-descent", "copied blocks model shared overlap", "H0 or incidence mismatch", "literal shared row"),
    Falsifier("canonical-cost", "coherence selects one implementation", "opposite declared-cost winners", "fixed target algebra"),
    Falsifier("dimension-ontology", "cell rank determines correction meaning", "same rank with branch/proof/chain types", "all-field equivalence"),
)


@dataclass(frozen=True, slots=True)
class PromotionRule:
    identifier: str
    requirement: str


PROMOTION_RULES = (
    PromotionRule("tournament-first", "Work227 selects the theorem intersection after all probes"),
    PromotionRule("typed-formula", "Q degree, sign, source, target, and cone convention are explicit"),
    PromotionRule("two-sectors", "generic promotion has two independent sectors or one plus a sharp obstruction and honest alternative"),
    PromotionRule("vertical-hypotheses", "cone comparison and cone equivalence are stated separately"),
    PromotionRule("composition-control", "pasting and secondary defect are checked rather than inferred"),
    PromotionRule("decorations-separate", "branch, conormal, proof, indexed, and cost fields retain admission"),
    PromotionRule("clean-review", "Work229 reconstructs before importing Work228"),
    PromotionRule("no-ontology", "publication freezes evidence and reopening data only"),
)


@dataclass(frozen=True, slots=True)
class WorkTarget:
    work: int
    target: str


WORK_TARGETS = (
    WorkTarget(217, "charter and immutable evidence cut"),
    WorkTarget(218, "homotopy-corrected cone constructor"),
    WorkTarget(219, "factor and EML corrected sectors"),
    WorkTarget(220, "composition and secondary coherence"),
    WorkTarget(221, "HDAG/Work2 comparison or obstruction"),
    WorkTarget(222, "branch coefficient transport"),
    WorkTarget(223, "COPY conormal and factor transport"),
    WorkTarget(224, "ETP correction/composition cell"),
    WorkTarget(225, "indexed overlap and descent"),
    WorkTarget(226, "coherence-aware target extraction"),
    WorkTarget(227, "preregistered evidence tournament"),
    WorkTarget(228, "largest supported coherent theorem"),
    WorkTarget(229, "independent review, Theory/Ledger 13, atlas, capstone"),
)


@dataclass(frozen=True, slots=True)
class CharterControls:
    predecessor_module_imported: bool
    predecessor_experiment_executed: bool
    predecessor_report_rebuilt: bool
    corrected_cone_constructed: bool
    theorem_preclaimed: bool
    all_defects_called_nullhomotopic: bool
    cone_map_called_equivalence_without_vertical_data: bool
    coherence_inferred_from_endpoints: bool
    branch_erased: bool
    proof_constructor_inferred: bool
    factor_observer_complete: bool
    disjoint_family_interacting: bool
    ambient_enumerated: bool
    cost_canonical: bool
    dimension_ontology: bool
    theory12_mutated: bool
    ledger12_mutated: bool


@dataclass(frozen=True, slots=True)
class Work217CharterReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    immutable_pins: tuple[tuple[str, str], ...]
    evidence_cut: tuple[EvidenceCut, ...]
    typed_fields: tuple[TypedField, ...]
    panels: tuple[CandidatePanel, ...]
    probes: tuple[Probe, ...]
    tournament: tuple[Criterion, ...]
    falsifiers: tuple[Falsifier, ...]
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
    theorem_target: str
    governing_rule: str
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid(pins) -> bool:
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in pins)


def build_work217_charter_report() -> Work217CharterReport:
    return _seal(Work217CharterReport(
        WORK217_IDENTIFIER, SOURCE_PINS, IMMUTABLE_PINS, EVIDENCE_CUT,
        TYPED_FIELDS, PANELS, PROBES, TOURNAMENT, FALSIFIERS,
        PROMOTION_RULES, WORK_TARGETS,
        CharterControls(False, False, False, False, False, False, False,
                        False, False, False, False, False, False, False,
                        False, False, False),
        len(EVIDENCE_CUT), len(TYPED_FIELDS), len(PANELS), len(PROBES),
        sum(row.weight for row in TOURNAMENT), len(FALSIFIERS),
        len(PROMOTION_RULES), len(WORK_TARGETS),
        "homotopy-coherent decorated base change with composable correction cells",
        "freeze evidence, not ontology",
        (
            "the charter constructs no Q or corrected cone map",
            "not every square defect is assumed nullhomotopic",
            "a corrected cone map is not automatically an equivalence",
            "composition is not coherence without a secondary witness",
            "branch, proof, conormal, indexed, and observer fields remain separate",
            "an integral Q matrix is not automatically an ETP constructor",
            "HDAG and Work2 histories are not identified with transition cells",
            "finite overlap does not require ambient enumeration",
            "factor observers and costs are not canonical",
            "dimension does not determine operation or correction meaning",
            "Theory and Ledger 12 remain immutable",
            "predecessor evidence is hashed and not replayed",
        ), "",
    ))


def verify_work217_charter_report(report: Work217CharterReport, *,
                                  check_files=True,
                                  check_expected_digest=True) -> bool:
    try:
        if type(report) is not Work217CharterReport \
                or report.identifier != WORK217_IDENTIFIER:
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
        if report.typed_fields != TYPED_FIELDS \
                or any(row.inferred_from_endpoints or not row.admission
                       for row in report.typed_fields):
            return False
        if report.panels != PANELS or len(report.panels) != 4 \
                or any(row.theorem_preclaimed for row in report.panels):
            return False
        if report.probes != PROBES \
                or tuple(row.work for row in report.probes) != tuple(range(218, 227)):
            return False
        if report.tournament != TOURNAMENT \
                or sum(row.weight for row in report.tournament) != 30:
            return False
        if report.falsifiers != FALSIFIERS \
                or any(not row.required_failure or not row.reopening_datum
                       for row in report.falsifiers):
            return False
        if report.promotion_rules != PROMOTION_RULES or len(report.promotion_rules) != 8:
            return False
        if tuple(row.work for row in report.work_targets) != tuple(range(217, 230)):
            return False
        if any(asdict(report.controls).values()):
            return False
        return ((report.evidence_count, report.typed_field_count,
                 report.panel_count, report.probe_count,
                 report.tournament_weight, report.falsifier_count,
                 report.promotion_rule_count, report.campaign_work_count)
                == (13, 26, 4, 9, 30, 16, 8, 13)
                and report.theorem_target
                    == "homotopy-coherent decorated base change with composable correction cells"
                and report.governing_rule == "freeze evidence, not ontology"
                and len(report.nonclaims) == 12)
    except (AttributeError, IndexError, KeyError, OSError, TypeError, ValueError):
        return False


def focused_attacks(report=None):
    report = report or build_work217_charter_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("evidence-replayed", replace(report, evidence_cut=(replace(
            report.evidence_cut[0], report_replayed=True), *report.evidence_cut[1:]),
            digest=""), True),
        ("field-inferred", replace(report, typed_fields=(replace(
            report.typed_fields[0], inferred_from_endpoints=True), *report.typed_fields[1:]),
            digest=""), True),
        ("panel-preclaimed", replace(report, panels=(replace(
            report.panels[0], theorem_preclaimed=True), *report.panels[1:]), digest=""), True),
        ("probe-dropped", replace(report, probes=report.probes[:-1], digest=""), True),
        ("rubric-drift", replace(report, tournament=(replace(
            report.tournament[0], weight=5), *report.tournament[1:]), digest=""), True),
        ("falsifier-erased", replace(report, falsifiers=report.falsifiers[:-1], digest=""), True),
        ("promotion-shortfall", replace(report, promotion_rules=report.promotion_rules[:-1], digest=""), True),
        ("predecessor-import", replace(report, controls=replace(
            report.controls, predecessor_module_imported=True), digest=""), True),
        ("corrected-cone-prebuilt", replace(report, controls=replace(
            report.controls, corrected_cone_constructed=True), digest=""), True),
        ("all-nullhomotopic", replace(report, controls=replace(
            report.controls, all_defects_called_nullhomotopic=True), digest=""), True),
        ("coherence-inferred", replace(report, controls=replace(
            report.controls, coherence_inferred_from_endpoints=True), digest=""), True),
        ("branch-erased", replace(report, controls=replace(
            report.controls, branch_erased=True), digest=""), True),
        ("proof-inferred", replace(report, controls=replace(
            report.controls, proof_constructor_inferred=True), digest=""), True),
        ("ambient-enumerated", replace(report, controls=replace(
            report.controls, ambient_enumerated=True), digest=""), True),
        ("ontology", replace(report, controls=replace(
            report.controls, dimension_ontology=True), digest=""), True),
        ("predecessor-mutated", replace(report, controls=replace(
            report.controls, theory12_mutated=True), digest=""), True),
        ("target-drift", replace(report, theorem_target="universal bicategory",
                                 digest=""), True),
    )
    return tuple((label, not verify_work217_charter_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work217CharterReport:
    report = build_work217_charter_report()
    if not verify_work217_charter_report(report):
        raise AssertionError("Work217 charter verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work217 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
