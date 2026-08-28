"""Read-only Work-204 synthesis for the Interacting Semantic Carrier Atlas.

The capstone verifies frozen source, gate, report, and document surfaces.  It
does not import a predecessor work module, execute a predecessor experiment,
or rebuild a predecessor report.  Its mathematical content is a versioned
atlas of exact overlaps and reopenable boundaries, not a universal ontology.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


__all__ = [
    "WORK204_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "CAMPAIGN_COMMITS",
    "SOURCE_PINS", "GATE_PINS", "REPORT_PINS", "DOCUMENT_PINS",
    "CampaignArtifact", "AtlasChart", "PromotedTransitionLaw",
    "ReopenableBoundary", "LineageContribution", "SynthesisControls",
    "Work204InteractionAtlasSynthesisReport",
    "build_work204_interaction_atlas_synthesis_report",
    "verify_work204_interaction_atlas_synthesis_report", "focused_attacks",
    "self_check",
]


WORK204_IDENTIFIER = "Coh_poly/work204-interaction-atlas-synthesis/v1"
EXPECTED_REPORT_DIGEST = "f205274eb390038d34cfadf8fac47eefb32b54a11a52870b44c0aacc85dc2c93"

CAMPAIGN_COMMITS = (
    (193, "29d692a9fe68bda07f1793b23fd422b54238aa63"),
    (194, "04662b3b0cfcaa571f793d361b54c3eb25e5a7db"),
    (195, "b64085792e3b3e255981a0757410bb17fe5e32b0"),
    (196, "72192e8f1addf736f235ac49571388062e25f316"),
    (197, "57a8d25eb0482c81ce5ff0b4c91ae53316648eef"),
    (198, "e1f31475e9c2c85d024f3c0064dd2cea6acab088"),
    (199, "b06510c49f7dafb3dea90e9e51ceaf730ce2aed2"),
    (200, "943486e7287604c2ebab365bb3638bae2fdb3880"),
    (201, "a3b43db43d19e1f7d936ac5bf40641036da391a5"),
    (202, "b432a7a5483112e169eba00558de7da90a941d24"),
    (203, "28ba5c8dab9a2ceeba5006ca6d690c71f24e09de"),
)

SOURCE_PINS = (
    ("apoly/interaction_atlas_charter.py",
     "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4"),
    ("apoly/displayed_state_totalization.py",
     "ff52c0e798773434dc8c8d2d3e653a53c515f23fc62fea58992d108a415c9dd0"),
    ("apoly/nonconstant_native_patch.py",
     "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71"),
    ("apoly/branch_semantic_transport.py",
     "72449c80fd76e62f012f674f8be01112f146492064d113dbac3ba5a87311c1d2"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/interaction_observable_screen.py",
     "969f2fde79216739117dcd481adf01d31cc954e0dcbb9b0133c1a3a82b9e9a73"),
    ("apoly/interaction_evidence_tournament.py",
     "840e2bb34e427ea69b00461690d837dd60bbfdc85abc98178264555daace5e82"),
    ("apoly/diagonal_occurrence_fold.py",
     "5804c62db3f1de7f9102b4b580cae28100b61697ad538a37c1fcaf9b7a8ba543"),
    ("apoly/interaction_exact_promotion.py",
     "21591a3c6ccc5a5b655d513b1865a96b57bc32b816754a47f5155f9c081478b5"),
    ("apoly/interaction_exact_promotion_review.py",
     "c3a0e3687ee511b1d5067996712505d414fcc6cd7dc969104e4b1838a0f99c68"),
    ("env-lean/EnvLean/DiagonalOccurrenceFold.lean",
     "f50551be879750a30bbaaca3831dd4d07a8300e9e5d249881a6f6af719e922fb"),
)

GATE_PINS = (
    ("experiments/exp208_interaction_atlas_charter.py",
     "0fa81b40902d6dff83cab30cfdda4d190217c38c65980dbd9eeeae14bf800370"),
    ("experiments/exp209_displayed_state_totalization.py",
     "284a5474db5a060666e0c114b15f136b5819f486544cff6e22814570dfe1cd41"),
    ("experiments/exp210_nonconstant_native_patch.py",
     "345afda49b3aad8d384468ffa17e3a303a55db91d83305dc4afa3f088ab596de"),
    ("experiments/exp211_branch_semantic_transport.py",
     "f6bbea0de3a55650d5bb2c06a0e0091510efe5ffec88f3f435e87815cce0b640"),
    ("experiments/exp212_native_etp_proof_lift.py",
     "ea59ea0b36447ebcd1ffdcbc4e15fa18459b6c5c28671f2d90978921f4bb3f21"),
    ("experiments/exp213_factor_observable_probe.py",
     "4a5c08380367686e700f9df6e3544ef390be3230abc6232aaec14142d46b551b"),
    ("experiments/exp214_fold_chain_cones.py",
     "8cc48c7230bcfab1b0e91516fda6c75b8717e26c6588997252ab57356951fbfc"),
    ("experiments/exp215_interaction_observable_screen.py",
     "6c4ce8c3113856f1fb9e201692df42b440afe0539b420e87a9cc1d3526bcc2d2"),
    ("experiments/exp216_interaction_evidence_tournament.py",
     "21ed26881046ac0ee98e9e78e8eae38bb9b8fa8b93b3fa97485347a6ab42d6fd"),
    ("experiments/exp217_diagonal_occurrence_fold.py",
     "035f008332195baad618dc77327c1d290b23cec949ad2f6b0799f8c454569bed"),
    ("experiments/exp218_interaction_exact_promotion.py",
     "dcc3f4d581b28b766af95be0d765d5e216d4a97da0584c8d44a59f5934764a4c"),
)

REPORT_PINS = (
    ("work-193.md", "2ade3b9e946bc4d8c2d56f051d6085411769ab4f85b5fe1d93b32b42dd569ca5"),
    ("work-194.md", "ac955ba32fc0530928e2f34b6dde27dd4199b2606cf6d8932e1b94d04ca15661"),
    ("work-195.md", "dea76cd7bd5342e6673362e4004bc2dd2a414c79eb4bf80ecd94b44b0d71fb47"),
    ("work-196.md", "f17e614f830cf0e9354045357b0956ab1f6b678e42d7bffafd92ec032718cc32"),
    ("work-197.md", "f36e35bcba1816b95b24de5faaa0ba689babba86a94a0f795eae546e0c6866f2"),
    ("work-198.md", "9b33d9873b4ccadf4365dde316ca137567dca4d706b0f0391b0a335d71c04752"),
    ("work-199.md", "c014065c7cf6c3a67cfee756bd7cc164b2edfa3c127d87d1c9000d8700ff99bf"),
    ("work-200.md", "10f60bbd3d071a142752ec144ea639d0007a9faf582222b23581299d899db052"),
    ("work-201.md", "c0670cd9c40bf0375098b33383740ac583137af19ee422fb5dd2fb3efd81fdc9"),
    ("work-202.md", "a56a1b9c79b66c024e17e9434c3ee16489847cd48c5fa8bd9fc15647ed99d934"),
    ("work-203.md", "da6a26ebd27dc2ce844bebee49badf92734aa41fe13d07c79096937e84b8b676"),
)

DOCUMENT_PINS = (
    ("interaction-atlas.md",
     "c8b01e3d9bb3828587bc5bd623f97c41bff6fc020434984daabb97ced55282f2"),
    ("theory-11.md",
     "6da62cedb068579afe5b2c9a9d4dfba0bb2e4edda795ce9b838e944ddd58941d"),
    ("theorem-ledger-11.json",
     "19ac483439f9be0cf812f0928dadd9e9684f016ba09c74f9beceacaa6a48e0bd"),
    ("typed-complex.md",
     "cb36f8fcc46dacd21ad2dd0bd576c2063cd222428a5db19a94ec652925b46816"),
    ("operation-fold-geometry.md",
     "336a96b8f12d79e4eb5afbdb051d1bbff968e1b900e25fffe94984c8bbb71bcc"),
    ("theory-10.md",
     "581ddcf784a87011edd1aeaf1932fe76d0e0f709950281615778f2fae5d35653"),
    ("theorem-ledger-10.json",
     "d8c6335474474199482bd019ede18170733177ae4639696954298912e25785b8"),
)

REPORT_SURFACES = (
    (193, "Coh_poly/work193-interaction-atlas-charter/v1",
     "881d6bc5e656989067e669fedcdc04540ade2b5d322599bd79a0bd4443a129bb"),
    (194, "Coh_poly/work194-displayed-state-totalization/v1",
     "947be04cd1d6d7e9075e028c1ca5eadbcdc4f7915ef25184ce4960f6fe324153"),
    (195, "Coh_poly/work195-nonconstant-native-patch/v1",
     "d173a835e52dd7f79d4195e36c007fd486e2f9a623f0430ba90eacaf06a07f29"),
    (196, "Coh_poly/work196-branch-semantic-transport/v1",
     "c9ede1aa4db860380abe345020f777a11c8dbdeb30df7d2020c37b8c409f7244"),
    (197, "Coh_poly/work197-native-etp-proof-lift/v1",
     "ba90a6bcfcde70fd88459c5ab10fa069d4e2aad18e2dd3650490b0169a531b4d"),
    (198, "Coh_poly/work198-factor-observable-probe/v1",
     "8ea68b9aeba039e6df38b0c4706c85cdff2b87177227d6f03a079abf8a5338e7"),
    (199, "Coh_poly/work199-fold-chain-cones/v1",
     "950af1373eb7401105f1ae044a5ef3ed508c50255039a0693412f33f00dc80fc"),
    (200, "Coh_poly/work200-interaction-observable-screen/v1",
     "715430b2acfe93a478046b867bb2419b66b500ae1f30c8fad38e85f44e763cd5"),
    (201, "Coh_poly/work201-interaction-evidence-tournament/v1",
     "4887a755c69898924387317027b8bd3993213ec43f1f535a55ac944cbd6d6338"),
    (202, "Coh_poly/work202-diagonal-occurrence-fold/v1",
     "c5a8d76ebcf9b8d99f2cff13ed3da03225010ac7ca2e17dcc812ec9e0c8a29c9"),
    (203, "Coh_poly/work203-interaction-exact-promotion/v1",
     "1052bd3594dd88f40c4b79a1d26779c16043f79aa9dbef42bc8d881342efbdef"),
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


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


@dataclass(frozen=True, slots=True)
class CampaignArtifact:
    work: int
    commit: str
    report_identifier: str
    report_digest: str
    source_path: str
    source_sha256: str
    frozen_without_replay: bool


@dataclass(frozen=True, slots=True)
class AtlasChart:
    identifier: str
    works: tuple[int, ...]
    literal_carrier: str
    admitted_transition: str
    positive_result: str
    load_bearing_boundary: str
    reopening_datum: str


@dataclass(frozen=True, slots=True)
class PromotedTransitionLaw:
    identifier: str
    hypothesis_ids: tuple[str, ...]
    factor_instance: str
    eml_instance: str
    formal_or_exact_anchor: str
    pointwise_lifted: bool
    carrier_equivalence_required: bool


@dataclass(frozen=True, slots=True)
class ReopenableBoundary:
    identifier: str
    falsifying_witness: str
    reopening_datum: str
    frozen_as_permanent_impossibility: bool


@dataclass(frozen=True, slots=True)
class LineageContribution:
    identifier: str
    contribution: str
    current_adapter: str
    unresolved_transport: str


@dataclass(frozen=True, slots=True)
class SynthesisControls:
    predecessor_module_imported: bool
    predecessor_experiment_executed: bool
    all_carriers_identified: bool
    displayed_totalization_made_ontology: bool
    branch_erased: bool
    proof_constructor_inferred: bool
    factor_observables_called_complete: bool
    mapping_cone_called_universal: bool
    metric_or_cost_called_canonical: bool
    indexed_interaction_inferred: bool
    theory10_mutated: bool
    ledger10_mutated: bool


@dataclass(frozen=True, slots=True)
class Work204InteractionAtlasSynthesisReport:
    identifier: str
    campaign_commits: tuple[tuple[int, str], ...]
    source_pins: tuple[tuple[str, str], ...]
    gate_pins: tuple[tuple[str, str], ...]
    report_pins: tuple[tuple[str, str], ...]
    document_pins: tuple[tuple[str, str], ...]
    report_surfaces: tuple[tuple[int, str, str], ...]
    artifacts: tuple[CampaignArtifact, ...]
    charts: tuple[AtlasChart, ...]
    promoted_laws: tuple[PromotedTransitionLaw, ...]
    boundaries: tuple[ReopenableBoundary, ...]
    lineages: tuple[LineageContribution, ...]
    controls: SynthesisControls
    ledger_record_count: int
    ledger_status_counts: tuple[tuple[str, int], ...]
    predecessor_artifact_count: int
    chart_count: int
    promoted_law_count: int
    boundary_count: int
    lineage_count: int
    next_theorem_target: str
    governing_rule: str
    digest: str


def _artifacts() -> tuple[CampaignArtifact, ...]:
    source_by_work = dict(zip(
        range(193, 204),
        (SOURCE_PINS[0], SOURCE_PINS[1], SOURCE_PINS[2], SOURCE_PINS[3],
         SOURCE_PINS[4], SOURCE_PINS[5], SOURCE_PINS[6], SOURCE_PINS[7],
         SOURCE_PINS[8], SOURCE_PINS[9], SOURCE_PINS[10]),
    ))
    commits = dict(CAMPAIGN_COMMITS)
    surfaces = {work: (identifier, digest)
                for work, identifier, digest in REPORT_SURFACES}
    return tuple(CampaignArtifact(
        work, commits[work], surfaces[work][0], surfaces[work][1],
        source_by_work[work][0], source_by_work[work][1], True,
    ) for work in range(193, 204))


CHARTS = (
    AtlasChart(
        "guarded-state", (193, 194), "X:J(P)->C with explicit domains",
        "total guarded covers satisfying exact local diamonds",
        "endpoint-dependent semantic functor and retained route words",
        "guard erasure can make composites unequal or undefined",
        "a richer total typed state functor",
    ),
    AtlasChart(
        "displayed-state", (194,), "category of elements int X over J(P)",
        "unique displayed lift for each represented arrow and source state",
        "three finite totalizations and one precise lossy EML fold",
        "bounded totalization does not cover arbitrary partial/native carriers",
        "partial-totalization theorem or a typed carrier equivalence",
    ),
    AtlasChart(
        "native-incidence", (195,), "supplied triangle-square integral disk",
        "literal token incidence and oriented boundary",
        "nonconstant p(x)=x semantics and local Stokes",
        "semantic equality does not invent cells or fillers",
        "a supplied incidence constructor or higher cell",
    ),
    AtlasChart(
        "branch-local-system", (196, 200), "two-sheet cellular root cover",
        "sheet-preserving relation/cover/EML/germ/jet maps",
        "order-two deck monodromy and nonzero H1 cocycle",
        "branch erasure loses holonomy and the discriminant is excluded",
        "zero holonomy sections or an analytic extension datum",
    ),
    AtlasChart(
        "proof-etp", (197,), "typed derivation boundaries and constructors",
        "signature-preserving path adapters plus literal constructors",
        "one filler and relative proof cokernel Z^3",
        "semantic equality and fork/join shape do not supply proof cells",
        "Peiffer constructor, signature adapter, or non-Boolean constructor",
    ),
    AtlasChart(
        "factor-copy", (198, 200, 202), "polynomials with occurrence defect ideal",
        "evaluation, exact factorization, and diagonal restriction",
        "projection errors factor through delta=xR-xL",
        "selected Newton/valuation/tropical data have exact collisions",
        "a separating observable family or richer projection",
    ),
    AtlasChart(
        "fold-resolution", (194, 199, 202), "chosen integral cellular resolution",
        "chain map plus separately supplied kernel contraction",
        "acyclic factor/EML kernels and exact HDAG contrast",
        "cone homology changes with the chain presentation",
        "typed chain comparison between resolutions",
    ),
    AtlasChart(
        "metric-cost", (200,), "declared norms, cell metrics, and resource algebras",
        "transport law relative to the declaration",
        "distortion, Hodge, curvature, conditioning, and opposite cost winners",
        "semantics and incidence choose no canonical observer",
        "a fixed target geometry/resource algebra and extraction theorem",
    ),
    AtlasChart(
        "virtual-index", (202,), "lazy disjoint Map_N block schema",
        "finite observation and typed bijective reindexing",
        "trillion-scale observations with zero ambient enumeration",
        "no cross-index incidence or global reduction is supplied",
        "one minimally interacting indexed family and base-change law",
    ),
    AtlasChart(
        "history-hdag-work2", (199,), "lineage words and source-history nerve",
        "typed realization map or formal coherence filler",
        "rank-34 discrete cone and pairwise-without-joint H1=Z",
        "formal fillability does not create historical joint realization",
        "a literal source-history/realization comparison map",
    ),
)

PROMOTED_LAWS = (
    PromotedTransitionLaw(
        "diagonal-value", ("domain", "diagonal", "shared-definition"),
        "xL*y+xR*z restricted to xL=xR=x equals x(y+z)",
        "exp(uL)-log(uR) restricted to uL=uR=u>0",
        "definition h=H o Delta plus two exact instances", True, False,
    ),
    PromotedTransitionLaw(
        "diagonal-tangent", ("domain", "diagonal", "shared-definition", "tangent"),
        "fresh factor tangent pulls back to the named tangent",
        "EML tangent pulls back to (exp(u)-1/u)du",
        "Lean diagonal tangent theorem and exact symbolic identities", True, False,
    ),
    PromotedTransitionLaw(
        "diagonal-norm", ("tangent", "declared-norm"),
        "integer absolute-value triangle checks and strict cancellation",
        "safe-real absolute-value checks and exact gap two",
        "Lean norm triangle bound", True, False,
    ),
    PromotedTransitionLaw(
        "contracted-kernel-fold", ("surjective-chain-map", "kernel-contraction"),
        "two-term d=h=-I2 contraction",
        "three-term A,B,h0,h1 contraction",
        "six literal integral contraction identities", True, False,
    ),
    PromotedTransitionLaw(
        "lazy-pointwise-lift", ("domain", "diagonal", "kernel-contraction",
                                 "finite-disjoint-observation"),
        "factor blocks in bounded and trillion-size observations",
        "guarded EML blocks in bounded and trillion-size observations",
        "238 bounded reindexing checks and Lean finite-observation laws",
        True, False,
    ),
)

BOUNDARIES = (
    ReopenableBoundary(
        "totalization-ontology", "partial update fails the total lift condition",
        "partial-totalization theorem or typed equivalence", False),
    ReopenableBoundary(
        "branch-erasure", "nonzero seam cocycle has no cellular section",
        "zero holonomy and compatible sections", False),
    ReopenableBoundary(
        "proof-from-semantics", "relative proof cokernel has free rank three",
        "literal constructors and boundary adapters", False),
    ReopenableBoundary(
        "valuation-completeness", "two exact coarse-observable collisions",
        "proved separating observable family", False),
    ReopenableBoundary(
        "mapping-cone-conflation", "acyclic EML/factor cones versus HDAG H1=Z^34",
        "typed comparison between chain presentations", False),
    ReopenableBoundary(
        "canonical-metric-cost", "spectra/curvature move and cost winners flip",
        "declared target geometry or resource algebra", False),
    ReopenableBoundary(
        "ambient-enumeration", "finite observation at N=10^12 enumerates zero ambient positions",
        "an operation with unavoidable global dependence", False),
    ReopenableBoundary(
        "forced-equivalence", "six lineage carriers retain distinct typed fields",
        "mutually inverse all-field adapters", False),
    ReopenableBoundary(
        "cost-law-lift", "compute- and fanout-dominant models choose opposite EML forms",
        "one fixed cost algebra and extraction theorem", False),
)

LINEAGES = (
    LineageContribution(
        "polynomial", "native non-Boolean cells, integral incidence, Stokes, and p(x)=x",
        "semantic evaluation on the triangle-square patch",
        "representation fold acting on a larger native carrier"),
    LineageContribution(
        "factor", "guarded normalization, COPY ideal, prime and factor signals",
        "diagonal value/tangent and contracted factor-star fold",
        "separating observables and transport through resolution change"),
    LineageContribution(
        "eml", "uniform analytic syntax, guarded sharing, tangents, and root macro",
        "displayed fold, diagonal law, and branch-aware local representation",
        "complete branch/sheaf semantics and equational rewrite presentation"),
    LineageContribution(
        "etp", "proof paths, signatures, and explicit constructors",
        "native square to Peiffer skeleton plus relative proof module",
        "Peiffer constructor and signature/non-Boolean native adapters"),
    LineageContribution(
        "work2", "colored occurrence and missing-joint history controls",
        "source-history nerve versus formal filler",
        "chain map to the present native/displayed carriers"),
    LineageContribution(
        "hdag", "DAG essence, complete lineages, realization folds, and history fibers",
        "guarded-state transfer criterion and discrete cone counterexample",
        "comparison of discrete and transition-cell resolutions"),
    LineageContribution(
        "object-per-dimension", "typed relation-per-cell with mixed polygons and rank skips",
        "dimension tracks supplied boundary relation while decoration tracks meaning",
        "higher coherence across multiple typed cell species"),
)

LEDGER_IDS = {
    "integration.interaction-atlas-charter-v1",
    "category.displayed-state-totalization-v1",
    "category.universal-displayed-totalization-v1",
    "homology.nonconstant-native-patch-v1",
    "topology.root-branch-local-system-v1",
    "topology.branch-erasure-preserves-holonomy-v1",
    "proof.native-etp-relative-defect-v1",
    "proof.semantic-boundary-implies-constructor-v1",
    "algebra.copy-defect-factorization-v1",
    "algebra.coarse-factor-observable-completeness-v1",
    "homology.typed-fold-resolution-comparison-v1",
    "homology.universal-fold-cone-defect-v1",
    "geometry.orthogonal-interaction-observers-v1",
    "geometry.canonical-observer-from-semantics-v1",
    "integration.interaction-evidence-tournament-v1",
    "calculus.typed-diagonal-occurrence-fold-v1",
    "calculus.semantic-fold-implies-quasiisomorphism-v1",
    "compiler.lazy-diagonal-fold-lift-v1",
    "integration.interaction-exact-promotion-v1",
    "integration.interaction-overpromotion-boundaries-v1",
    "integration.interacting-semantic-carrier-atlas-v1",
}


def build_work204_interaction_atlas_synthesis_report(
) -> Work204InteractionAtlasSynthesisReport:
    return _seal(Work204InteractionAtlasSynthesisReport(
        WORK204_IDENTIFIER, CAMPAIGN_COMMITS, SOURCE_PINS, GATE_PINS,
        REPORT_PINS, DOCUMENT_PINS, REPORT_SURFACES, _artifacts(), CHARTS,
        PROMOTED_LAWS, BOUNDARIES, LINEAGES, SynthesisControls(
            False, False, False, False, False, False, False, False, False,
            False, False, False,
        ), 21, (("computed", 4), ("definition", 2), ("proved", 7),
                ("refuted", 8)), 11, 10, 5, 9, 7,
        "typed base change between two interacting cellular resolutions of one fold",
        "freeze evidence, not ontology", "",
    ))


def _pins_valid(pins: tuple[tuple[str, str], ...]) -> bool:
    return all((_root() / path).is_file() and _sha(path) == expected
               for path, expected in pins)


def _reports_contain_frozen_surfaces() -> bool:
    for work, identifier, digest in REPORT_SURFACES:
        text = (_root() / f"work-{work}.md").read_text()
        if identifier not in text or digest not in text:
            return False
    return True


def _ledger_valid() -> bool:
    ledger = json.loads((_root() / "theorem-ledger-11.json").read_text())
    records = ledger.get("records", ())
    counts: dict[str, int] = {}
    for row in records:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    predecessor = ledger.get("immutable_predecessor", {})
    return (
        ledger.get("schema_version") == 11
        and ledger.get("updated_after_work") == 204
        and ledger.get("campaign") == "interacting-semantic-carrier-atlas/v1"
        and predecessor.get("theory_sha256") == DOCUMENT_PINS[-2][1]
        and predecessor.get("ledger_sha256") == DOCUMENT_PINS[-1][1]
        and predecessor.get("mutation_permitted") is False
        and len(records) == 21
        and {row["id"] for row in records} == LEDGER_IDS
        and tuple(sorted(counts.items()))
            == (("computed", 4), ("definition", 2), ("proved", 7),
                ("refuted", 8))
        and all(row.get("nonclaims") for row in records)
    )


def _document_anchors_valid() -> bool:
    atlas = (_root() / "interaction-atlas.md").read_text()
    theory = (_root() / "theory-11.md").read_text()
    typed = (_root() / "typed-complex.md").read_text()
    fold = (_root() / "operation-fold-geometry.md").read_text()
    return (
        "Freeze evidence, not ontology" in atlas
        and "## 5. The common diagonal kernel" in atlas
        and "## 12. Reopening register" in atlas
        and "## 14. Highest-value next frontier" in atlas
        and "### Theorem 11.11.1 — typed diagonal occurrence fold" in theory
        and "## 14. The interaction-atlas record" in theory
        and "## 18. Transfer back to HDAG-fold work" in theory
        and "## 19. Highest-value successor campaign" in theory
        and "## 25. Post–Work-204 interaction atlas" in typed
        and "## 28. Post–Work-204 folds as typed transitions" in fold
    )


def verify_work204_interaction_atlas_synthesis_report(
    report: Work204InteractionAtlasSynthesisReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work204InteractionAtlasSynthesisReport:
            return False
        if report.identifier != WORK204_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if (report.campaign_commits, report.source_pins, report.gate_pins,
                report.report_pins, report.document_pins, report.report_surfaces) != (
                CAMPAIGN_COMMITS, SOURCE_PINS, GATE_PINS, REPORT_PINS,
                DOCUMENT_PINS, REPORT_SURFACES):
            return False
        if check_files and not (
            _pins_valid(SOURCE_PINS) and _pins_valid(GATE_PINS)
            and _pins_valid(REPORT_PINS) and _pins_valid(DOCUMENT_PINS)
            and _reports_contain_frozen_surfaces() and _ledger_valid()
            and _document_anchors_valid()
        ):
            return False
        if tuple(row.work for row in report.artifacts) != tuple(range(193, 204)) \
                or not all(row.frozen_without_replay for row in report.artifacts):
            return False
        if tuple(row.identifier for row in report.charts) != (
            "guarded-state", "displayed-state", "native-incidence",
            "branch-local-system", "proof-etp", "factor-copy",
            "fold-resolution", "metric-cost", "virtual-index",
            "history-hdag-work2",
        ):
            return False
        if tuple(row.identifier for row in report.promoted_laws) != (
            "diagonal-value", "diagonal-tangent", "diagonal-norm",
            "contracted-kernel-fold", "lazy-pointwise-lift",
        ) or any(row.carrier_equivalence_required
                 or not row.pointwise_lifted for row in report.promoted_laws):
            return False
        if {row.identifier for row in report.boundaries} != {
            "totalization-ontology", "branch-erasure", "proof-from-semantics",
            "valuation-completeness", "mapping-cone-conflation",
            "canonical-metric-cost", "ambient-enumeration", "forced-equivalence",
            "cost-law-lift",
        } or any(row.frozen_as_permanent_impossibility or not row.reopening_datum
                 for row in report.boundaries):
            return False
        if tuple(row.identifier for row in report.lineages) != (
            "polynomial", "factor", "eml", "etp", "work2", "hdag",
            "object-per-dimension",
        ) or any(not row.current_adapter or not row.unresolved_transport
                 for row in report.lineages):
            return False
        if any(asdict(report.controls).values()):
            return False
        return (
            (report.ledger_record_count, report.ledger_status_counts,
             report.predecessor_artifact_count, report.chart_count,
             report.promoted_law_count, report.boundary_count,
             report.lineage_count)
            == (21, (("computed", 4), ("definition", 2), ("proved", 7),
                     ("refuted", 8)), 11, 10, 5, 9, 7)
            and report.next_theorem_target
                == "typed base change between two interacting cellular resolutions of one fold"
            and report.governing_rule == "freeze evidence, not ontology"
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work204InteractionAtlasSynthesisReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work204_interaction_atlas_synthesis_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("artifact-shortfall", replace(report, predecessor_artifact_count=10,
            digest=""), True),
        ("chart-shortfall", replace(report, charts=report.charts[:-1], digest=""), True),
        ("promotion-shortfall", replace(report, promoted_law_count=4,
            digest=""), True),
        ("carrier-equivalence", replace(report, promoted_laws=(replace(
            report.promoted_laws[0], carrier_equivalence_required=True),
            *report.promoted_laws[1:]), digest=""), True),
        ("boundary-frozen", replace(report, boundaries=(replace(
            report.boundaries[0], frozen_as_permanent_impossibility=True),
            *report.boundaries[1:]), digest=""), True),
        ("reopening-erased", replace(report, boundaries=(replace(
            report.boundaries[1], reopening_datum=""),
            *report.boundaries[:1], *report.boundaries[2:]), digest=""), True),
        ("predecessor-import", replace(report, controls=replace(
            report.controls, predecessor_module_imported=True), digest=""), True),
        ("predecessor-replay", replace(report, controls=replace(
            report.controls, predecessor_experiment_executed=True), digest=""), True),
        ("ontology", replace(report, controls=replace(
            report.controls, displayed_totalization_made_ontology=True), digest=""), True),
        ("proof-inferred", replace(report, controls=replace(
            report.controls, proof_constructor_inferred=True), digest=""), True),
        ("cone-universal", replace(report, controls=replace(
            report.controls, mapping_cone_called_universal=True), digest=""), True),
        ("cost-canonical", replace(report, controls=replace(
            report.controls, metric_or_cost_called_canonical=True), digest=""), True),
        ("indexed-interaction", replace(report, controls=replace(
            report.controls, indexed_interaction_inferred=True), digest=""), True),
        ("predecessor-mutation", replace(report, controls=replace(
            report.controls, theory10_mutated=True), digest=""), True),
        ("target-drift", replace(report, next_theorem_target="universal ontology",
            digest=""), True),
    )
    return tuple((label, not verify_work204_interaction_atlas_synthesis_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work204InteractionAtlasSynthesisReport:
    report = build_work204_interaction_atlas_synthesis_report()
    if not verify_work204_interaction_atlas_synthesis_report(report):
        raise AssertionError("Work204 atlas synthesis verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work204 atlas synthesis focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
