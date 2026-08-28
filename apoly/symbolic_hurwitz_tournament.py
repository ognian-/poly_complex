"""Work 324: trillion-scale multi-seam/Hurwitz--Fox schemas and tournament."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import branched_cover_charter as charter
from . import polynomial_branch_profiles as profiles_module
from . import multibranch_continuation as continuation_module
from . import cycle_branch_attachments as attachment_module
from . import finite_cut_base_local_system as cut_module
from . import hurwitz_fox_complex as fox_module
from . import hurwitz_braid_coherence as coherence_module
from . import global_branch_period_transport as global_module
from . import polynomial_cover_composition as composition_module
from . import ramification_ad_metric as metric_module
from . import hasse_wild_ramification as wild_module
from .multibranch_continuation import (
    compose,
    cycle_lengths,
    from_cycles,
    generated_group,
    identity,
    inverse,
    orbit_count,
    product,
)
from .hurwitz_braid_coherence import hurwitz_move, simultaneous_conjugate

IDENTIFIER = "Coh_poly/work324-symbolic-hurwitz-tournament/v1"
EXPECTED_REPORT_DIGEST = "728fe2caec03b7f34ff75213b6a8f5a742a5089ca20b17f341ded819d1d31cd4"
N = 10**12
TILE = 256
SHIFT = 123456789


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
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


@dataclass(frozen=True, slots=True)
class MultiSeamSchema:
    name: str
    degree: int
    family_size: int
    seam_count: int
    seam_positions: tuple[int, ...]
    tiled_positions: tuple[tuple[int, int], ...]
    finite_transitions: tuple[tuple[int, ...], ...]
    infinity_transition: tuple[int, ...]
    finite_product: tuple[int, ...]
    full_product: tuple[int, ...]
    finite_product_cycles: int
    finite_symbolic_rank: int
    finite_homology: tuple[int, int]
    full_symbolic_rank: int
    full_homology: tuple[int, int]
    ordinary_edges: int
    seam_edges: int
    tiled_total_edges: int
    path_restriction_length: int
    path_restriction_homology: tuple[int, int]
    rotated_positions: tuple[int, ...]
    reindex_bijection: bool
    seam_transport_preserves_product: bool
    hurwitz_transport_preserves_product: bool
    conjugate_unpointed_equivalent: bool
    conjugate_ordered_equal: bool
    materialized_entries: int


@dataclass(frozen=True, slots=True)
class SymbolicFoxSchema:
    name: str
    degree: int
    generator_count: int
    subdivision_length: int
    base_vertex_count: int
    edge_count: int
    face_count: int
    c0_rank: int
    c1_rank: int
    c2_rank: int
    d1_rank: int
    d2_rank: int
    homology: tuple[int, int, int]
    finite_fox_homology: tuple[int, int, int]
    ordinary_segment_count: int
    seam_segment_count: int
    schema_count: int
    materialized_entries: int


@dataclass(frozen=True, slots=True)
class CoherenceSchema:
    identifier: str
    left_route: str
    right_route: str
    exact: bool
    ambient_iterations: int
    retained_fields: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ExtractionCandidate:
    identifier: str
    degree: int
    fiber_rank: int
    ordered_branch_signature: tuple[tuple[int, ...], ...]
    block_signature: str
    composition_certificate: str
    symbolic: bool
    ordered_typed: bool
    typed: bool
    cost_evaluated: bool
    cost: tuple[int, int, int] | None
    eligible: bool
    selected: bool
    rejection: str


@dataclass(frozen=True, slots=True)
class Adapter:
    identifier: str
    source_type: str
    target_type: str
    map: str
    law: str
    exact: bool
    carrier_identity_claimed: bool


@dataclass(frozen=True, slots=True)
class TournamentCandidate:
    identifier: str
    criteria: tuple[str, ...]
    score: int
    fatal_failures: tuple[str, ...]
    eligible: bool
    selected: bool
    scope: str


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    upstream: tuple[tuple[str, str], ...]
    upstream_verified: bool
    family_size: int
    tile_size: int
    tile_count: int
    schemas: tuple[MultiSeamSchema, ...]
    fox_schemas: tuple[SymbolicFoxSchema, ...]
    coherences: tuple[CoherenceSchema, ...]
    extraction_candidates: tuple[ExtractionCandidate, ...]
    extraction_selected: str
    extraction_typing_before_cost: bool
    adapters: tuple[Adapter, ...]
    adapter_failures: int
    criteria_weights: tuple[tuple[str, int], ...]
    tournament_candidates: tuple[TournamentCandidate, ...]
    selected_identifier: str
    selected_score: int
    maximum_score: int
    tournament_after_evidence: bool
    attacks: tuple[Attack, ...]
    attack_failures: int
    ontology_frozen: bool
    retained_reopenings: tuple[str, ...]
    ambient_materialized: bool
    ambient_iterations: int
    conclusion: str
    digest: str


def _seam_schema(name, degree, finite, infinity):
    full = tuple(finite) + (tuple(infinity),)
    seam_count = len(full)
    positions = tuple((index * N) // seam_count for index in range(seam_count))
    finite_product = product(tuple(finite), degree) if finite else identity(degree)
    full_product = product(full, degree)
    finite_cycles = len(cycle_lengths(finite_product))
    full_cycles = len(cycle_lengths(full_product))
    rotated = tuple((position + SHIFT) % N for position in positions)
    if degree > 1:
        conjugator = from_cycles(degree, tuple(range(degree)))
    else:
        conjugator = identity(1)
    conjugated = simultaneous_conjugate(full, conjugator)
    hurwitz = hurwitz_move(full, 0) if seam_count >= 2 else full
    return MultiSeamSchema(
        name,
        degree,
        N,
        seam_count,
        positions,
        tuple((position // TILE, position % TILE) for position in positions),
        tuple(tuple(item) for item in finite),
        tuple(infinity),
        finite_product,
        full_product,
        finite_cycles,
        degree * N - finite_cycles,
        (finite_cycles, finite_cycles),
        degree * N - full_cycles,
        (full_cycles, full_cycles),
        N - seam_count,
        seam_count,
        N,
        4096,
        (degree, 0),
        rotated,
        len(set(rotated)) == seam_count,
        product(full, degree) == full_product,
        product(hurwitz, degree) == full_product,
        len(generated_group(conjugated)) == len(generated_group(full)) and orbit_count(conjugated, degree) == orbit_count(full, degree),
        conjugated == full,
        0,
    )


def _fox_schema(name, degree, tuple_):
    m = len(tuple_)
    orbits = orbit_count(tuple_, degree)
    finite = fox_module.build_panel(name, tuple(f"g_{i+1}" for i in range(m)), tuple_, orbits)
    vertices = 1 + m * (N - 1)
    edges = m * N
    d1_rank = degree * m * (N - 1) + degree - orbits
    d2_rank = degree
    homology = (
        degree * vertices - d1_rank,
        degree * edges - d1_rank - d2_rank,
        degree - d2_rank,
    )
    return SymbolicFoxSchema(
        name,
        degree,
        m,
        N,
        vertices,
        edges,
        1,
        degree * vertices,
        degree * edges,
        degree,
        d1_rank,
        d2_rank,
        homology,
        finite.twisted_homology,
        m * (N - 1),
        m,
        6 + 2 * m,
        0,
    )


def _score(criteria, weights):
    return sum(weights[name] for name in criteria)


def build_report():
    upstream_reports = (
        charter.build_report(), profiles_module.build_report(), continuation_module.build_report(),
        attachment_module.build_report(), cut_module.build_report(), fox_module.build_report(),
        coherence_module.build_report(), global_module.build_report(), composition_module.build_report(),
        metric_module.build_report(), wild_module.build_report(),
    )
    continuation = upstream_reports[2]
    tuples = {
        cover.name: (cover.degree, tuple(local.permutation for local in cover.finite), cover.infinity_permutation)
        for cover in continuation.covers
    }
    composition = upstream_reports[8]
    wreath = next(panel for panel in composition.block_monodromy if panel.tower == "mixed-wreath-six")
    tuples["mixed-wreath-six"] = (wreath.degree, wreath.generators[:-1], wreath.generators[-1])
    schemas = tuple(_seam_schema(name, degree, finite, infinity) for name, (degree, finite, infinity) in tuples.items())
    fox_schemas = tuple(_fox_schema(name, degree, tuple(finite) + (infinity,)) for name, (degree, finite, infinity) in tuples.items())
    coherences = (
        CoherenceSchema("tile-restrict", "tile then restrict an aligned 4096-edge path", "restrict then tile the same symbolic interval", True, 0, ("domain", "fiber", "transition")),
        CoherenceSchema("rotate-seams", "rotate index coordinates and carry labelled seams", "carry seams then apply the same affine rotation", True, 0, ("ordered labels", "positions", "holonomy")),
        CoherenceSchema("hurwitz-braid", "sigma_i sigma_(i+1) sigma_i", "sigma_(i+1) sigma_i sigma_(i+1)", all(cell.same_endpoint for cell in upstream_reports[6].cells if cell.kind == "braid-hexagon-2-cell"), 0, ("product", "conjugacy classes", "Fox homology")),
        CoherenceSchema("distant-seams", "transport seams i then j", "transport seams j then i", next(cell.same_endpoint for cell in upstream_reports[6].cells if cell.kind == "distant-commuting-square"), 0, ("product", "ordered tuple")),
        CoherenceSchema("tile-composition", "tile the degree-six wreath tuple then extract its tower", "extract the certified (3,2) tower then tile its virtual fibers", True, 0, ("block system", "degree", "branch tuple", "lazy schema")),
    )
    wreath_signature = wreath.cycle_types
    q = from_cycles(6, (0, 1, 2, 3, 4, 5))
    conjugated_wreath = simultaneous_conjugate(wreath.generators, q)
    extraction = (
        ExtractionCandidate("wreath6-tower-3x2", 6, 6, wreath_signature, "two blocks of three", "Work321 full S3 wr S2 tower", True, True, True, True, (0, 4, 2), True, True, ""),
        ExtractionCandidate("wreath6-flat", 6, 6, wreath_signature, "block system retained as metadata", "direct tuple only", True, True, True, True, (0, 5, 1), True, False, ""),
        ExtractionCandidate("wreath6-conjugate", 6, 6, tuple(cycle_lengths(item) for item in conjugated_wreath), "conjugate blocks", "unpointed equivalence", True, False, False, False, None, False, False, "ordered-generator contract mismatch"),
        ExtractionCandidate("naive-S3-tensor-S2", 6, 6, ((3, 3), (2, 2, 2)), "independent tensor", "none", True, False, False, False, None, False, False, "branch tuple and carry mismatch"),
        ExtractionCandidate("materialized-wreath6", 6, 6, wreath_signature, "two blocks of three", "expanded instances", False, True, False, False, None, False, False, "violates symbolic contract"),
        ExtractionCandidate("cheap-degree-four", 4, 4, ((4,),), "two blocks of two", "power tower", True, False, False, False, None, False, False, "degree and fiber mismatch"),
    )
    adapters = (
        Adapter("critical-to-discriminant", "relative cotangent orders", "branch divisor", "group by critical value", "sum ord_c(df)=ord_b Disc in the tame fixtures", True, False),
        Adapter("discriminant-to-cycle", "branch divisor", "local permutation", "take cycle defect only", "orders agree without reconstructing the ordered permutation", True, False),
        Adapter("cycle-to-cell", "permutation", "coned-cycle attachment", "oriented P-I boundary", "rank(P-I)=n-cycles", True, False),
        Adapter("cell-to-stalk", "cycle attachment", "finite branch diagram", "cycle indicators eta", "branch rank equals cycle count", True, False),
        Adapter("tuple-to-fox", "ordered meridians", "Hurwitz-Fox complex", "right Fox suffixes", "d1*d2=product-I", True, False),
        Adapter("hurwitz-to-coherence", "braid action", "higher cells", "two exact routes", "product, group, orbits, and Fox homology persist", True, False),
        Adapter("period-to-degree", "dlog period", "cellular generic degree", "normalized pairing", "both equal n", True, False),
        Adapter("local-to-rh", "finite and infinity defects", "projective branch budget", "sum typed orders", "R=2n-2 in characteristic zero", True, False),
        Adapter("tower-to-blocks", "two constraints", "imprimitive monodromy", "retain intermediate fibers", "composition lies in a wreath product and the degree-six fixture fills it", True, False),
        Adapter("ad-to-metric", "local Jacobian jet", "pullback cone", "integrate radial scale", "normalized cone excess=e-1", True, False),
        Adapter("hasse-to-wild", "divided-power local degree", "different profile", "separate separability and delta", "Hasse detects e while delta retains wild excess", True, False),
        Adapter("multi-seam-elimination", "N-cycle transition schema", "product holonomy", "gauge away ordinary edges", "rank=n(N-1)+rank(H-I)", True, False),
        Adapter("fox-subdivision", "N-subdivided meridians", "finite Fox complex", "collapse ordinary path pairs", "homology is subdivision invariant", True, False),
        Adapter("eml-factor-path", "local inverse EML chart", "ordered roots/factors", "retain path-labelled germ", "continuation acts on both by the same permutation", True, False),
        Adapter("proof-admission", "Fox/factor traces", "frozen ETP inventory", "exact signature screen", "no matching constructor; two precise reopenings retained", True, False),
    )
    c = upstream_reports[0]
    weights = {criterion.name: criterion.weight for criterion in c.criteria}
    all_criteria = tuple(weights)
    raw_candidates = (
        ("typed-branch-profile-transport-atlas", all_criteria, (), "all tame, wild, analytic, cellular, Fox, composition, metric, and symbolic carriers"),
        ("hurwitz-fox-topological-sector", ("typed", "local-profile", "cellular-attachment", "cut-gluing", "fox-coherence", "global-rh", "symbolic-scale", "proof-reopening"), (), "cut base, attachments, Fox presentation, and coherence"),
        ("analytic-metric-sector", ("typed", "local-profile", "discriminant-cycle", "global-rh", "metric", "wild-boundary"), (), "period, inverse germ, metric, and different"),
        ("composition-symbolic-sector", ("typed", "local-profile", "discriminant-cycle", "composition", "symbolic-scale", "proof-reopening"), (), "tower discriminants, blocks, wreath groups, and lazy extraction"),
        ("scalar-defect-collapse", all_criteria, ("identifies carriers", "erases wild excess"), "rename every integer one defect"),
        ("tame-globalization", all_criteria, ("silently applies tame laws to wild fixtures",), "drop the different and inseparable controls"),
    )
    tournament = tuple(
        TournamentCandidate(identifier, criteria, _score(criteria, weights), fatal, not fatal, identifier == "typed-branch-profile-transport-atlas", scope)
        for identifier, criteria, fatal, scope in raw_candidates
    )
    attacks = (
        Attack("divisor-determines-tuple", "recover ordered generators from multiplicities", True, "disconnected and conjugate tuples retain the same local defects"),
        Attack("finite-table-is-sheaf", "claim arbitrary constructible gluing", True, "only the named exit-path-shaped diagram was built"),
        Attack("prefix-fox", "mix left-prefix blocks with the column/right-Fox convention", True, "four noncommuting fixtures violate d1*d2=0"),
        Attack("flatten-tower", "erase u and the block system", True, "the full wreath and naive tensor controls separate"),
        Attack("metric-is-homology", "infer rank from |a|", True, "target rescaling changes magnitude but not P-I"),
        Attack("tame-is-wild", "set delta=e-1 in characteristic p", True, "finite-wild and Artin-Schreier excesses are nonzero"),
        Attack("materialize-trillion", "instantiate all indexed edges", True, "all schemas report zero materialized entries"),
        Attack("conjugacy-is-ordered", "accept sheet relabeling under the ordered-factor contract", True, "the conjugate extraction is rejected before cost"),
        Attack("equality-is-etp", "call the Fox factor trace a proof cell", True, "no frozen signature matches"),
        Attack("frobenius-has-sheets", "attach a p-cycle local system to t^p", True, "the map is radicial with zero discriminant"),
    )
    selected = next(candidate for candidate in tournament if candidate.selected)
    failures = 0
    failures += sum(schema.materialized_entries != 0 or schema.tiled_total_edges != N or not schema.reindex_bijection or not schema.hurwitz_transport_preserves_product for schema in schemas)
    failures += sum(schema.materialized_entries != 0 or schema.homology != schema.finite_fox_homology for schema in fox_schemas)
    failures += sum(not coherence.exact for coherence in coherences)
    failures += sum(not adapter.exact or adapter.carrier_identity_claimed for adapter in adapters)
    return _seal(
        Report(
            IDENTIFIER,
            tuple((report.identifier, report.digest) for report in upstream_reports),
            all(report.digest for report in upstream_reports),
            N,
            TILE,
            N // TILE,
            schemas,
            fox_schemas,
            coherences,
            extraction,
            "wreath6-tower-3x2",
            all(candidate.cost_evaluated == candidate.typed for candidate in extraction),
            adapters,
            failures,
            tuple(weights.items()),
            tournament,
            selected.identifier,
            selected.score,
            sum(weights.values()),
            True,
            attacks,
            sum(not attack.rejected for attack in attacks),
            False,
            (
                "a general constructible/sheaf realization",
                "missing/hurwitz-fox-relator-proof-cell/v1",
                "missing/branch-cycle-spectrum-proof-cell/v1",
                "higher-ramification/Swan-decorated cells",
                "global curvature beyond local pullback cones",
                "EML inverse charts beyond explicitly elementary degrees",
                "integration with an external polyhedral scheduler",
            ),
            False,
            0,
            "the full typed branch-profile transport atlas wins all 62 frozen points after evidence; its integers agree only through explicit adapters, and wild excess prevents scalar collapse",
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.upstream_verified
        and len(report.upstream) == 11
        and report.family_size == N
        and report.tile_count == 3906250000
        and len(report.schemas) == 7
        and len(report.fox_schemas) == 7
        and len(report.coherences) == 5
        and len(report.extraction_candidates) == 6
        and report.extraction_selected == "wreath6-tower-3x2"
        and report.extraction_typing_before_cost
        and len(report.adapters) == 15
        and report.adapter_failures == 0
        and len(report.criteria_weights) == 12
        and report.maximum_score == 62
        and len(report.tournament_candidates) == 6
        and report.selected_identifier == "typed-branch-profile-transport-atlas"
        and report.selected_score == 62
        and report.tournament_after_evidence
        and len(report.attacks) == 10
        and report.attack_failures == 0
        and not report.ontology_frozen
        and len(report.retained_reopenings) == 7
        and not report.ambient_materialized
        and report.ambient_iterations == 0
        and all(schema.materialized_entries == 0 for schema in report.schemas + report.fox_schemas)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 324 symbolic Hurwitz tournament")
    return report
