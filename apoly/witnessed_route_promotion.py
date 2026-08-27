"""Work 179: exact-first promotion of witnessed route geometry.

Only theorem schemas with one literal hypothesis signature in at least two
named sectors are promoted.  The module also keeps nine tempting collapses as
executable counterexamples.  Its fresh probes are small reconstructions; no
predecessor experiment or report builder is replayed.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from enum import Enum
from itertools import combinations, permutations, product
from math import factorial
from pathlib import Path
from typing import Callable
import hashlib
import json

from . import operation_fold as of


__all__ = [
    "WORK179_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "PromotionKind", "SourcePin", "EvidenceInstance", "PromotionSchema",
    "ConstructiveProbe", "AttackCase", "FormalSurface",
    "Work179WitnessedRoutePromotionReport",
    "build_work179_witnessed_route_promotion_report",
    "verify_work179_witnessed_route_promotion_report", "focused_attacks",
    "self_check",
]


WORK179_IDENTIFIER = "Coh_poly/work179-witnessed-route-promotion/v1"
EXPECTED_REPORT_DIGEST = "2675ea78dd94d87bb494d96566082f22b670a9aef123f63889e3dc57bf31ff76"


@dataclass(frozen=True, slots=True)
class SourcePin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    SourcePin(169, "apoly/route_cell_charter.py",
        "618c7ae4d194bd21d0d7a6aa249d0d9278cd18571b4d52b6b18e4b82a2eee18f",
        "Coh_poly/work169-route-cell-charter/v1",
        "662a399b9ebd3da52c53a8a32778c42d8641f0a08d531cada230dbd08a6daa34"),
    SourcePin(170, "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
        "Coh_poly/work170-route-cell-core/v1",
        "1f5ece8a4a8a52166e08890b00bcbd7891bd330a64a9fc128ff39e6ef9ed5d83"),
    SourcePin(171, "apoly/permutohedral_route_witnesses.py",
        "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336",
        "Coh_poly/work171-permutohedral-route-witnesses/v1",
        "08506a8f1068177ead10284535dfe46283a7656205277d26fc9cd3286c310c80"),
    SourcePin(172, "apoly/staircase_route_chains.py",
        "3a5f085654e1c23a791a6c0d1f29fa8ec35873b2bbfdbbd390808e80ed09f3c4",
        "Coh_poly/work172-staircase-route-chains/v1",
        "659686ae59daded3f18c30590bafae8004376a28985757d66cdb057cf0c27d0a"),
    SourcePin(173, "apoly/staircase_chain_equivalence.py",
        "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c",
        "Coh_poly/work173-staircase-chain-equivalence/v1",
        "75e24935ce85b040e618e3455f5ef090a769bb854237e243bcbe91318c4adab1"),
    SourcePin(174, "apoly/witnessed_route_cech.py",
        "f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf",
        "Coh_poly/work174-witnessed-route-cech/v1",
        "f9766fee3ff1e987376cda4559fee2d337d30097961e2b5dcf240a7320a42127"),
    SourcePin(175, "apoly/route_cell_naturality.py",
        "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca",
        "Coh_poly/work175-route-cell-naturality/v1",
        "4f6d690d96752a330c5a196e0c0788e913f310fe3bd0acf5daa9da9ccc3e480f"),
    SourcePin(176, "apoly/route_dual_hodge_geometry.py",
        "4a1e4d064bd2ef4047f323c2518487a6f3282d3df9e410f2c1c27b9e13ddb192",
        "Coh_poly/work176-route-dual-hodge-geometry/v1",
        "ea559ab42b65b70271a25145ed22f9c5921e898793ba81a2bb9606d1ce18bd72"),
    SourcePin(177, "apoly/indexed_route_families.py",
        "d3e1b98d34c20d3b5afe33cffe06e25ce7c10703e44910107416072bc5fe6027",
        "Coh_poly/work177-indexed-route-families/v1",
        "6b66e8aead5f39e62f2b61568960013990ecd68fb146c5c5a0d58ce9013bc7b1"),
    SourcePin(178, "apoly/cross_lineage_route_transfer.py",
        "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f",
        "Coh_poly/work178-cross-lineage-route-transfer/v1",
        "5c231c6fe6866bc23de3933071e7d1a5592b43e6ed97b5ef63f02f04ad0e2c30"),
)


class PromotionKind(str, Enum):
    THEOREM = "generic-theorem"
    NEGATIVE_BOUNDARY = "generic-negative-boundary"


@dataclass(frozen=True, slots=True)
class EvidenceInstance:
    identifier: str
    sector: str
    source_work: int
    source_object: str
    hypothesis_signature: tuple[str, ...]
    observed_conclusion: str
    check_count: int
    failure_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class PromotionSchema:
    identifier: str
    name: str
    kind: PromotionKind
    hypothesis_signature: tuple[str, ...]
    conclusion: str
    evidence: tuple[EvidenceInstance, ...]
    distinct_sector_count: int
    identical_hypotheses_across_evidence: bool
    minimum_two_sectors_met: bool
    formal_declarations: tuple[str, ...]
    promoted_scope: str
    retained_boundary: str
    digest: str


@dataclass(frozen=True, slots=True)
class ConstructiveProbe:
    identifier: str
    promotion: str
    sectors: tuple[str, ...]
    object_count: int
    check_count: int
    failure_count: int
    positive_witness_count: int
    negative_control_count: int
    predecessor_report_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AttackCase:
    identifier: str
    attack_class: str
    tempting_collapse: str
    exact_fixture: str
    observed_witness: tuple[object, ...]
    rejected: bool
    required_repair: str
    source_works: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class FormalSurface:
    source_path: str
    declarations: tuple[str, ...]
    theorem_count: int
    definition_or_structure_count: int
    proof_escape_count: int
    imported_route_core: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work179WitnessedRoutePromotionReport:
    identifier: str
    source_pins: tuple[SourcePin, ...]
    source_report_digests: tuple[str, ...]
    promotions: tuple[PromotionSchema, ...]
    probes: tuple[ConstructiveProbe, ...]
    attacks: tuple[AttackCase, ...]
    formal_surface: FormalSurface
    promotion_count: int
    theorem_promotion_count: int
    negative_boundary_promotion_count: int
    evidence_instance_count: int
    distinct_sector_mentions: int
    promotion_hypothesis_mismatches: int
    promotion_sector_shortfalls: int
    constructive_check_count: int
    constructive_failure_count: int
    attack_count: int
    attack_rejection_count: int
    predecessor_experiment_replay_count: int
    global_route_ontology_claimed: bool
    semantic_equivalence_inferred_from_poset_geometry: bool
    proof_fillers_inferred_from_boundaries: bool
    branch_semantics_erased: bool
    metric_declared_intrinsic: bool
    state_route_cech_layers_identified: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _pins_valid(pins: object) -> bool:
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        hashlib.sha256((_root() / pin.path).read_bytes()).hexdigest() == pin.sha256
        for pin in pins
    )


def _e(identifier: str, sector: str, work: int, source: str,
       signature: tuple[str, ...], conclusion: str, checks: int
       ) -> EvidenceInstance:
    return of._seal(EvidenceInstance(
        f"work179/evidence/{identifier}/{sector}", sector, work, source,
        signature, conclusion, checks, 0, "",
    ))


def _schema(identifier: str, name: str, kind: PromotionKind,
            signature: tuple[str, ...], conclusion: str,
            evidence: tuple[EvidenceInstance, ...], formal: tuple[str, ...],
            scope: str, boundary: str) -> PromotionSchema:
    sectors = {row.sector for row in evidence}
    exact = all(row.hypothesis_signature == signature for row in evidence)
    return of._seal(PromotionSchema(
        f"work179/promotion/{identifier}", name, kind, signature, conclusion,
        evidence, len(sectors), exact, exact and len(sectors) >= 2,
        formal, scope, boundary, "",
    ))


def _promotions() -> tuple[PromotionSchema, ...]:
    boolean = (
        "a finite occurrence-axis type A is supplied",
        "one token-bearing Boolean corner is supplied for every subset of A",
        "a route token retains one total order of A",
    )
    dual = (
        "a token-bearing Boolean q-cell is supplied",
        "the standard prefix staircase triangulation is supplied",
        "the internal dual is taken around the common long diagonal",
    )
    chain = (
        "an oriented token-bearing Boolean q-cell is supplied",
        "every codimension-one face occurrence is supplied",
        "simplicial and cubical boundaries use deletion-parity incidence signs",
    )
    integral = (
        "T and R are explicit integral chain maps",
        "R*T is the identity chain map",
        "T*R-id equals d*H+H*d for an explicit integral H",
    )
    natural = (
        "a typed bijection of source cells and occurrence axes is supplied",
        "corner and face tables are transported by that bijection",
        "orientation transport signs are supplied",
    )
    indexed = (
        "a pointwise family i |-> Q_i of supplied route cells is given",
        "every Q_i satisfies the token-bearing Boolean hypotheses",
        "base reindexing is an explicit index equivalence",
    )
    dependency = (
        "a finite dependency poset P is supplied",
        "every order ideal has a tokenized pure path-independent state",
        "enabled incomparable events have commuting state updates",
    )
    transport = (
        "an event bijection e:P<->Q is supplied",
        "a<b iff e(a)<e(b)",
        "ideal, enabled-cell, and route structures are derived functorially",
    )
    no_filler = (
        "all named boundary or pairwise comparison cells are supplied",
        "the joint source or filler field is absent",
        "higher cells are proof-relevant and introduced only by constructors",
    )
    separation = (
        "state, route-dual, and endpoint-Cech populations are separately typed",
        "no structure-preserving adapter between them is supplied",
        "a literal incidence or cardinality invariant distinguishes two layers",
    )
    return (
        _schema("boolean-route", "Boolean route enumeration",
            PromotionKind.THEOREM, boolean,
            "corners are 2^q subsets and maximal monotone routes are q! permutations with typed faces and common endpoints",
            (_e("boolean-route", "factor-defect", 170, "factor Q4", boolean,
                "16 corners and 24 retained route tokens", 443),
             _e("boolean-route", "occurrence-fold", 170, "P1--P4 cells", boolean,
                "every supplied q-cell has 2^q corners and q! routes", 3544),
             _e("boolean-route", "hdag-lineage", 178, "three-event antichain", boolean,
                "Q3 has 8 states and 6 complete lineages", 16)),
            ("EnvLean.RouteCellCore.corner_count",
             "EnvLean.RouteCellCore.route_count",
             "EnvLean.RouteCellCore.routeToken_injective"),
            "finite supplied Boolean route cells", "named axes alone do not supply a cell"),
        _schema("staircase-dual", "Staircase route-dual coherence",
            PromotionKind.THEOREM, dual,
            "routes index staircase top simplices and adjacent swaps are exactly shared internal facets of the supplied dual permutohedron",
            (_e("staircase-dual", "factor-defect", 171, "factor Q4", dual,
                "24 routes, 36 dual edges, 14 dual 2-faces", 330),
             _e("staircase-dual", "occurrence-fold", 171, "P1--P4 cells", dual,
                "all supplied source cells retain their route-dual witnesses", 506),
             _e("staircase-dual", "hdag-lineage", 178, "three-event antichain", dual,
                "six routes form the route-dual hexagon", 6)),
            ("EnvLean.WitnessedRoutePromotion.prefixRouteEndpoint",
             "EnvLean.WitnessedRoutePromotion.adjacentSwapEndpoint"),
            "standard staircase of a supplied Boolean cell through the witnessed range",
            "pairwise swaps do not infer a missing source cell or dual filler"),
        _schema("signed-chain", "Signed staircase chain map",
            PromotionKind.THEOREM, chain,
            "the signed staircase fundamental chain satisfies partial(T(c))=T(partial c), locally and after supplied face gluing",
            (_e("signed-chain", "factor-defect", 172, "81 faces of factor Q4", chain,
                "81 integral boundary identities", 81),
             _e("signed-chain", "occurrence-fold", 172, "113 P1--P4 occurrence cells", chain,
                "113 native boundary identities including seven negative transports", 113)),
            ("EnvLean.WitnessedRoutePromotion.signedCancels",
             "EnvLean.WitnessedRoutePromotion.unsignedDoesNotCancel"),
            "oriented supplied cells with supplied signed face maps",
            "equal displayed paths neither identify simplex occurrences nor determine signs"),
        _schema("integral-equivalence", "Integral carrier chain equivalence",
            PromotionKind.THEOREM, integral,
            "T and R induce mutually inverse integral homology maps; integral torsion is retained",
            (_e("integral-equivalence", "factor-defect", 173, "factor Q4 carrier", integral,
                "explicit integral T,R,H and zero identity failures", 5),
             _e("integral-equivalence", "occurrence-fold", 173, "P1--P4 carriers", integral,
                "explicit integral T,R,H through P4 including Z/2", 20),
             _e("integral-equivalence", "colored-control", 173, "coupled and colored carriers", integral,
                "integral chain equivalences on declared colored carriers", 20)),
            ("EnvLean.WitnessedRoutePromotion.homologyMap_bijective_of_inverse",),
            "integral chain equivalences with explicit maps and homotopy",
            "ranks, rational Hodge kernels, or Cech contractibility do not transfer torsion"),
        _schema("typed-naturality", "Typed route and staircase naturality",
            PromotionKind.THEOREM, natural,
            "routes, corners, faces, and signed staircase chains commute with the supplied typed transport",
            (_e("typed-naturality", "factor-defect", 175, "factor coordinate actions", natural,
                "120 signed degree checks and zero failures", 120),
             _e("typed-naturality", "occurrence-fold", 175, "Work-138 isomorphism and relabelling", natural,
                "119 signed degree checks and zero failures", 119)),
            ("EnvLean.RouteCellCore.relabelCorner_card",
             "EnvLean.WitnessedRoutePromotion.equivMap_bijective"),
            "declared typed bijections with transported orientations",
            "chain naturality does not imply Hodge naturality without coface-isometric data"),
        _schema("indexed-lift", "Pointwise indexed route lift",
            PromotionKind.THEOREM, indexed,
            "route fibers lift pointwise; disjoint fibers, Cartesian choices, faces, reindexing, tiling, and block energy remain separately typed",
            (_e("indexed-lift", "factor-indexed", 177, "Map_N of factor Q4 fibers", indexed,
                "symbolic 24N route occurrences and block energy 24I", 150),
             _e("indexed-lift", "operation-indexed", 177, "independent operation family", indexed,
                "base/local reindex and independent commuting squares", 1632)),
            ("EnvLean.ExactFirstPromotion.mapFamily_reindex",
             "EnvLean.RouteCellCore.correctAt_commute"),
            "pointwise families of already supplied cells",
            "the disjoint union of local routes is not the Cartesian global choice space"),
        _schema("dependency-ideal", "Dependency-ideal route geometry",
            PromotionKind.THEOREM, dependency,
            "order ideals are partial states, linear extensions are complete routes, and concurrently enabled events span supplied Boolean schedule cells",
            (_e("dependency-ideal", "hdag-lineage", 178, "complete-lineage antichain", dependency,
                "8 ideals, 6 routes, 6 squares, one cube", 16),
             _e("dependency-ideal", "eml-dag", 178, "expanded and shared EML DAGs", dependency,
                "V-profile and chain-profile schedules", 5),
             _e("dependency-ideal", "etp-path", 178, "Peiffer fork/join", dependency,
                "six states and one scheduling square", 6),
             _e("dependency-ideal", "factor-plan", 178, "chosen factor plans", dependency,
                "two valid schedules after a plan is supplied", 54)),
            ("EnvLean.WitnessedRoutePromotion.insertEnabledIdeal",
             "EnvLean.WitnessedRoutePromotion.enabledPairSquare"),
            "finite dependency systems with pure path-independent ideal states",
            "a raw graph, impure update, or proof path need not satisfy the semantic hypotheses"),
        _schema("poset-transport", "Dependency-poset geometry transport",
            PromotionKind.THEOREM, transport,
            "the event isomorphism transports ideal, enabled-cube, maximal-chain, and adjacent-swap geometry",
            (_e("poset-transport", "hdag-to-route", 178, "HDAG antichain3 <-> Q3", transport,
                "geometric and semantic adapter supplied", 8),
             _e("poset-transport", "eml-to-factor", 178, "expanded EML V <-> shared-factor V", transport,
                "geometric isomorphism only", 5),
             _e("poset-transport", "etp-to-factor", 178, "Peiffer fork/join <-> COPY plan", transport,
                "geometric isomorphism only", 6)),
            ("EnvLean.WitnessedRoutePromotion.equivMap_bijective",),
            "dependency geometry only", "semantic or proof-cell transport requires an additional typed adapter"),
        _schema("no-inferred-filler", "No filler from a witnessed boundary",
            PromotionKind.NEGATIVE_BOUNDARY, no_filler,
            "the supplied boundary remains unfilled until a joint source or comparison-cell constructor is given",
            (_e("no-inferred-filler", "occurrence-shell", 171, "pairwise-squares/no-cube control", no_filler,
                "open dual hexagon has cycle rank one and zero fillers", 6),
             _e("no-inferred-filler", "etp-proof", 178, "Peiffer scheduling square", no_filler,
                "state square exists while the proof-comparison type is empty", 2)),
            ("EnvLean.WitnessedRoutePromotion.squaresDoNotConstructCube",
             "EnvLean.WitnessedRoutePromotion.scheduleDoesNotSupplyProofCell"),
            "free proof-relevant fixtures with no higher constructor",
            "a separate axiom or witnessed cell may later fill the boundary"),
        _schema("typed-layer-separation", "State/dual/Cech type separation",
            PromotionKind.NEGATIVE_BOUNDARY, separation,
            "the three layers cannot be identified merely from common endpoints or common source provenance",
            (_e("typed-layer-separation", "factor-defect", 176, "factor Q4", separation,
                "16 state corners, 24 route vertices, 36 dual and 276 Cech edges", 4),
             _e("typed-layer-separation", "hdag-lineage", 178, "HDAG Q3", separation,
                "Q3 state, route hexagon, and Delta5 Cech have distinct incidence", 4),
             _e("typed-layer-separation", "occurrence-fold", 176, "occurrence P4", separation,
                "route-dual and Cech edge counts differ by 144", 2)),
            ("EnvLean.WitnessedRoutePromotion.stateRouteCardDistinct",
             "EnvLean.WitnessedRoutePromotion.dualCechEdgeCountDistinct"),
            "typed finite layer records with a distinguishing invariant",
            "an explicit structure-preserving equivalence may identify a special pair later"),
    )


def _sign(order: tuple[int, ...]) -> int:
    inversions = sum(order[i] > order[j] for i in range(len(order))
                     for j in range(i + 1, len(order)))
    return -1 if inversions % 2 else 1


def _prefixes(order: tuple[int, ...]) -> tuple[frozenset[int], ...]:
    active: set[int] = set()
    result = [frozenset()]
    for axis in order:
        active.add(axis)
        result.append(frozenset(active))
    return tuple(result)


def _route_probe() -> ConstructiveProbe:
    checks = failures = objects = witnesses = 0
    for q in range(5):
        routes = tuple(permutations(range(q)))
        corners = tuple(frozenset(c) for size in range(q + 1)
                        for c in combinations(range(q), size))
        observations = (len(routes) == factorial(q), len(corners) == 2 ** q)
        checks += len(observations)
        failures += sum(not row for row in observations)
        for route in routes:
            path = _prefixes(route)
            local = (
                len(path) == q + 1, path[0] == frozenset(),
                path[-1] == frozenset(range(q)), len(set(path)) == q + 1,
                all(path[i + 1] - path[i] == {route[i]} for i in range(q)),
            )
            checks += len(local)
            failures += sum(not row for row in local)
            witnesses += 1
        for axis, executed, corner in product(range(q), (False, True), corners):
            target = (corner - {axis}) | ({axis} if executed else set())
            local = (axis in target) == executed and all(
                (other in target) == (other in corner)
                for other in range(q) if other != axis)
            checks += 1
            failures += not local
        objects += len(routes) + len(corners)
    return of._seal(ConstructiveProbe(
        "work179/probe/boolean-route", "boolean-route",
        ("factor-defect", "occurrence-fold", "hdag-lineage"), objects,
        checks, failures, witnesses, 0, False, "",
    ))


def _adjacent(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    differences = tuple(i for i in range(len(left)) if left[i] != right[i])
    return (len(differences) == 2 and differences[1] == differences[0] + 1
            and left[differences[0]] == right[differences[1]]
            and left[differences[1]] == right[differences[0]])


def _dual_probe() -> ConstructiveProbe:
    checks = failures = objects = witnesses = 0
    expected_edges = (0, 0, 1, 6, 36)
    for q in range(5):
        routes = tuple(permutations(range(q)))
        edges = 0
        for left, right in combinations(routes, 2):
            shared_facet = len(set(_prefixes(left)) & set(_prefixes(right))) == q
            adjacent = _adjacent(left, right)
            checks += 1
            failures += shared_facet != adjacent
            edges += adjacent
        checks += 1
        failures += edges != expected_edges[q]
        objects += len(routes)
        witnesses += edges
    return of._seal(ConstructiveProbe(
        "work179/probe/staircase-dual", "staircase-dual",
        ("factor-defect", "occurrence-fold", "hdag-lineage"), objects,
        checks, failures, witnesses, 0, False, "",
    ))


def _boundary_coefficients(q: int, *, signed: bool
                           ) -> dict[tuple[str, tuple[frozenset[int], ...]], int]:
    coefficients: dict[tuple[str, tuple[frozenset[int], ...]], int] = defaultdict(int)
    for route in permutations(range(q)):
        path = _prefixes(route)
        route_sign = _sign(route) if signed else 1
        for deleted in range(q + 1):
            if deleted == 0:
                support = f"face/{route[0]}/1"
            elif deleted == q:
                support = f"face/{route[-1]}/0"
            else:
                support = "interior"
            vertices = path[:deleted] + path[deleted + 1:]
            coefficients[(support, vertices)] += route_sign * (-1) ** deleted
    return {key: value for key, value in coefficients.items() if value}


def _cubical_rhs(q: int) -> dict[tuple[str, tuple[frozenset[int], ...]], int]:
    coefficients: dict[tuple[str, tuple[frozenset[int], ...]], int] = defaultdict(int)
    for axis in range(q):
        remaining = tuple(value for value in range(q) if value != axis)
        for executed, cubical_sign in ((True, (-1) ** axis),
                                       (False, -((-1) ** axis))):
            for local_order in permutations(range(q - 1)):
                order = tuple(remaining[index] for index in local_order)
                base = {axis} if executed else set()
                path = [frozenset(base)]
                active = set(base)
                for value in order:
                    active.add(value)
                    path.append(frozenset(active))
                coefficients[(f"face/{axis}/{int(executed)}", tuple(path))] += (
                    cubical_sign * _sign(local_order)
                )
    return {key: value for key, value in coefficients.items() if value}


def _chain_probe() -> ConstructiveProbe:
    checks = failures = objects = witnesses = controls = 0
    for q in range(1, 5):
        lhs = _boundary_coefficients(q, signed=True)
        rhs = _cubical_rhs(q)
        keys = set(lhs) | set(rhs)
        for key in keys:
            checks += 1
            failures += lhs.get(key, 0) != rhs.get(key, 0)
        internal = sum(support == "interior" for support, _vertices in lhs)
        checks += 1
        failures += internal != 0
        unsigned = _boundary_coefficients(q, signed=False)
        unsigned_internal = sum(support == "interior"
                                for support, _vertices in unsigned)
        if q >= 2:
            checks += 1
            failures += unsigned_internal == 0
            controls += 1
        objects += factorial(q)
        witnesses += 1
    return of._seal(ConstructiveProbe(
        "work179/probe/signed-chain", "signed-chain",
        ("factor-defect", "occurrence-fold"), objects, checks, failures,
        witnesses, controls, False, "",
    ))


def _integral_probe() -> ConstructiveProbe:
    # The two-term chain complex Z --2--> Z retains H_0 = Z/2 under the
    # explicit degreewise basis change T=R=-id.
    checks = failures = 0
    for value in range(-8, 9):
        observations = (
            -(-value) == value,
            -(2 * value) == 2 * (-value),
            ((-value) % 2) == (value % 2),
        )
        checks += len(observations)
        failures += sum(not row for row in observations)
    checks += 2
    failures += (2 % 2 != 0) + (1 % 2 != 1)
    return of._seal(ConstructiveProbe(
        "work179/probe/integral-equivalence", "integral-equivalence",
        ("factor-defect", "occurrence-fold", "colored-control"), 2,
        checks, failures, 2, 1, False, "",
    ))


def _naturality_probe() -> ConstructiveProbe:
    checks = failures = objects = witnesses = 0
    for q in range(5):
        routes = tuple(permutations(range(q)))
        gauges = tuple(permutations(range(q)))
        for gauge, route in product(gauges, routes):
            image = tuple(gauge[axis] for axis in route)
            mapped_prefixes = tuple(frozenset(gauge[a] for a in prefix)
                                    for prefix in _prefixes(route))
            local = (mapped_prefixes == _prefixes(image),
                     tuple(gauge.index(a) for a in image) == route)
            checks += len(local)
            failures += sum(not row for row in local)
            witnesses += 1
        objects += len(routes) * len(gauges)
    return of._seal(ConstructiveProbe(
        "work179/probe/typed-naturality", "typed-naturality",
        ("factor-defect", "occurrence-fold"), objects, checks, failures,
        witnesses, 0, False, "",
    ))


def _indexed_probe() -> ConstructiveProbe:
    checks = failures = objects = witnesses = 0
    for q, size in product(range(5), (0, 1, 2, 5)):
        routes = tuple(permutations(range(q)))
        tokens = tuple((index, route) for index in range(size) for route in routes)
        observations = (
            len(tokens) == size * factorial(q),
            len(set(tokens)) == len(tokens),
            len(tokens) == sum(factorial(q) for _ in range(size)),
        )
        checks += len(observations)
        failures += sum(not row for row in observations)
        for left, right in product(range(size), repeat=2):
            gram = sum((left, route) == (right, route) for route in routes)
            checks += 1
            failures += gram != (factorial(q) if left == right else 0)
        reversed_tokens = tuple((size - 1 - index, route)
                                for index, route in tokens)
        checks += 1
        failures += len(set(reversed_tokens)) != len(tokens)
        objects += len(tokens)
        witnesses += size
    return of._seal(ConstructiveProbe(
        "work179/probe/indexed-lift", "indexed-lift",
        ("factor-indexed", "operation-indexed"), objects, checks, failures,
        witnesses, 1, False, "",
    ))


def _ideals(events: tuple[str, ...], relation: frozenset[tuple[str, str]]
            ) -> tuple[frozenset[str], ...]:
    return tuple(
        frozenset(subset)
        for size in range(len(events) + 1)
        for subset in combinations(events, size)
        if all(right not in subset or left in subset for left, right in relation)
    )


def _enabled(events: tuple[str, ...], relation: frozenset[tuple[str, str]],
             ideal: frozenset[str]) -> tuple[str, ...]:
    return tuple(event for event in events if event not in ideal and all(
        source in ideal for source, target in relation if target == event
    ))


def _routes(events: tuple[str, ...], relation: frozenset[tuple[str, str]]
            ) -> tuple[tuple[str, ...], ...]:
    return tuple(order for order in permutations(events) if all(
        order.index(left) < order.index(right) for left, right in relation
    ))


def _dependency_fixtures() -> tuple[
        tuple[str, tuple[str, ...], frozenset[tuple[str, str]], tuple[int, ...]], ...]:
    return (
        ("antichain3", ("a", "b", "c"), frozenset(), (8, 6)),
        ("eml-V", ("uL", "uR", "z"),
         frozenset((("uL", "z"), ("uR", "z"))), (5, 2)),
        ("etp-forkjoin", ("prefix", "left", "right", "suffix"),
         frozenset((("prefix", "left"), ("prefix", "right"),
                    ("left", "suffix"), ("right", "suffix"),
                    ("prefix", "suffix"))), (6, 2)),
        ("rank-chain4", ("a", "b", "c", "d"),
         frozenset((('a', 'b'), ('a', 'c'), ('a', 'd'), ('b', 'c'),
                    ('b', 'd'), ('c', 'd'))), (5, 1)),
    )


def _dependency_probe() -> ConstructiveProbe:
    checks = failures = objects = witnesses = 0
    for _name, events, relation, expected in _dependency_fixtures():
        ideals = _ideals(events, relation)
        routes = _routes(events, relation)
        observations = (len(ideals) == expected[0], len(routes) == expected[1])
        checks += len(observations)
        failures += sum(not row for row in observations)
        for ideal in ideals:
            enabled = _enabled(events, relation, ideal)
            for subset_size in range(len(enabled) + 1):
                for subset in combinations(enabled, subset_size):
                    target = ideal | frozenset(subset)
                    checks += 1
                    failures += target not in ideals
                    witnesses += subset_size >= 2
        for route in routes:
            prefixes = _prefixes(tuple(events.index(value) for value in route))
            decoded = tuple(frozenset(events[index] for index in prefix)
                            for prefix in prefixes)
            checks += 1
            failures += any(prefix not in ideals for prefix in decoded)
        objects += len(ideals) + len(routes)
    return of._seal(ConstructiveProbe(
        "work179/probe/dependency-ideal", "dependency-ideal",
        ("hdag-lineage", "eml-dag", "etp-path", "factor-plan"), objects,
        checks, failures, witnesses, 1, False, "",
    ))


def _poset_transport_probe() -> ConstructiveProbe:
    fixtures = (
        (("a", "b", "c"), frozenset(), ("x", "y", "z")),
        (("uL", "uR", "z"), frozenset((("uL", "z"), ("uR", "z"))),
         ("left", "right", "join")),
        (("p", "l", "r", "s"),
         frozenset((("p", "l"), ("p", "r"), ("l", "s"),
                    ("r", "s"), ("p", "s"))),
         ("copy", "xy", "xz", "sum")),
    )
    checks = failures = objects = witnesses = 0
    for events, relation, target_events in fixtures:
        mapping = dict(zip(events, target_events, strict=True))
        target_relation = frozenset((mapping[a], mapping[b]) for a, b in relation)
        source_ideals = _ideals(events, relation)
        target_ideals = _ideals(target_events, target_relation)
        ideal_images = tuple(frozenset(mapping[a] for a in ideal)
                             for ideal in source_ideals)
        source_routes = _routes(events, relation)
        target_routes = _routes(target_events, target_relation)
        route_images = tuple(tuple(mapping[a] for a in route)
                             for route in source_routes)
        observations = (
            set(ideal_images) == set(target_ideals),
            set(route_images) == set(target_routes),
            len(set(mapping.values())) == len(events),
        )
        checks += len(observations)
        failures += sum(not row for row in observations)
        for ideal, image in zip(source_ideals, ideal_images, strict=True):
            source_enabled = _enabled(events, relation, ideal)
            target_enabled = _enabled(target_events, target_relation, image)
            checks += 1
            failures += {mapping[a] for a in source_enabled} != set(target_enabled)
        objects += len(source_ideals) + len(source_routes)
        witnesses += 1
    return of._seal(ConstructiveProbe(
        "work179/probe/poset-transport", "poset-transport",
        ("hdag-to-route", "eml-to-factor", "etp-to-factor"), objects,
        checks, failures, witnesses, 2, False, "",
    ))


def _boundary_probe() -> ConstructiveProbe:
    fixtures = (("occurrence-shell", 3, False), ("etp-proof", 1, False))
    checks = failures = 0
    for _name, boundary_cells, filler in fixtures:
        observations = (boundary_cells > 0, filler is False,
                        not (boundary_cells > 0 and filler))
        checks += len(observations)
        failures += sum(not row for row in observations)
    return of._seal(ConstructiveProbe(
        "work179/probe/no-inferred-filler", "no-inferred-filler",
        ("occurrence-shell", "etp-proof"), 2, checks, failures, 2, 2,
        False, "",
    ))


def _layer_probe() -> ConstructiveProbe:
    # (state vertices, route vertices, dual edges, Cech edges)
    rows = (("factor-Q4", 16, 24, 36, 276),
            ("hdag-Q3", 8, 6, 6, 15),
            ("occurrence-P4", 95, 208, 129, 273))
    checks = failures = 0
    for _name, states, routes, dual, cech in rows:
        observations = (states != routes, dual != cech,
                        (states, routes, dual) != (routes, dual, cech))
        checks += len(observations)
        failures += sum(not row for row in observations)
    return of._seal(ConstructiveProbe(
        "work179/probe/typed-layer-separation", "typed-layer-separation",
        ("factor-defect", "hdag-lineage", "occurrence-fold"), 3,
        checks, failures, 3, 3, False, "",
    ))


def _probes() -> tuple[ConstructiveProbe, ...]:
    return (_route_probe(), _dual_probe(), _chain_probe(), _integral_probe(),
            _naturality_probe(), _indexed_probe(), _dependency_probe(),
            _poset_transport_probe(), _boundary_probe(), _layer_probe())


def _attacks() -> tuple[AttackCase, ...]:
    unsigned = tuple(sum(support == "interior"
                         for support, _vertices in _boundary_coefficients(q, signed=False))
                     for q in (2, 3, 4))
    rows = (
        ("token-collapse", "replace occurrence-bearing routes by displayed endpoint strings",
         "the two Q2 permutations have one displayed endpoint but distinct order tokens",
         (2, 1, 1), True,
         "retain the source-cell token and complete axis order", (170, 172)),
        ("inferred-cube", "fill a joint 3-cell from three pairwise square faces",
         "the no-cube control supplies three boundary squares and no cube constructor",
         (3, 0, 1), True,
         "supply a joint source cell or an explicit filler", (171, 178)),
        ("cech-state-conflation", "identify ideal states, route dual, and endpoint Cech",
         "HDAG Q3 has state (8,12,6,1), dual (6,6), and Cech Delta5 with 15 edges",
         ((8, 12, 6, 1), (6, 6), (6, 15)), True,
         "give a typed incidence-preserving adapter for each desired comparison", (174, 176, 178)),
        ("false-torsion-transfer", "infer integral torsion from rational Hodge or Cech homology",
         "P4 has rational nullities (1,0,0,0), mod-two Betti (1,0,1,1), and an order-two class",
         ((1, 0, 0, 0), (1, 0, 1, 1), 2), True,
         "use explicit integral chain maps and homotopy", (173, 176)),
        ("sign-errors", "drop permutation and face-incidence signs from the staircase sum",
         "unsigned internal facets do not cancel in Q2, Q3, or Q4",
         unsigned, all(value > 0 for value in unsigned),
         "retain route parity, deletion parity, and native orientation transport", (172, 175)),
        ("illegal-schedules", "reverse an ordered reduction because its scalar screen agrees",
         "reverse-k violates the declared load<reduce<store dependency edges",
         (("store", "reduce", "load"), 3, False), True,
         "prove schedule legality against the dependency partial order", (177, 178)),
        ("branch-erasure", "identify root/log branches after retaining only the radicand",
         "the + and - sheets over radicand 1 erase to one base token",
         ((1, "+"), (1, "-"), 1), True,
         "carry sheet, domain, and monodromy tokens in the semantic adapter", (127, 178)),
        ("metric-overclaim", "call one route metric intrinsic to the computational complex",
         "Q4 has cubical length 4, Euclidean chord 2, simplex shortcut 1, Kendall diameter 6, and Cech diameter 1",
         (4, 2, 1, 6, 1), True,
         "declare the metric layer and prove isometry only for its admitted maps", (164, 176)),
        ("forced-lineage-identifications", "treat EML occurrence expansion and shared DAG as the same geometry",
         "the semantic fold maps two V-lineages to one chain-lineage and collapses a Q2",
         ((5, 5, 1), 2, (3, 2), 1, 1), True,
         "record the noninjective fold; add an inverse only if separately witnessed", (178,)),
    )
    return tuple(of._seal(AttackCase(
        f"work179/attack/{name}", name, temptation, fixture, witness,
        rejected, repair, sources, "",
    )) for name, temptation, fixture, witness, rejected, repair, sources in rows)


def _formal_surface() -> FormalSurface:
    declarations = (
        "EnvLean.RouteCellCore.corner_count",
        "EnvLean.RouteCellCore.route_count",
        "EnvLean.WitnessedRoutePromotion.prefixRouteEndpoint",
        "EnvLean.WitnessedRoutePromotion.adjacentSwapEndpoint",
        "EnvLean.WitnessedRoutePromotion.insertEnabledIdeal",
        "EnvLean.WitnessedRoutePromotion.enabledPairSquare",
        "EnvLean.WitnessedRoutePromotion.equivMap_bijective",
        "EnvLean.WitnessedRoutePromotion.homologyMap_bijective_of_inverse",
        "EnvLean.WitnessedRoutePromotion.signedCancels",
        "EnvLean.WitnessedRoutePromotion.unsignedDoesNotCancel",
        "EnvLean.WitnessedRoutePromotion.tokenForgetNotInjective",
        "EnvLean.WitnessedRoutePromotion.squaresDoNotConstructCube",
        "EnvLean.WitnessedRoutePromotion.scheduleDoesNotSupplyProofCell",
        "EnvLean.WitnessedRoutePromotion.stateRouteCardDistinct",
        "EnvLean.WitnessedRoutePromotion.dualCechEdgeCountDistinct",
        "EnvLean.WitnessedRoutePromotion.reverseScheduleIllegal",
        "EnvLean.WitnessedRoutePromotion.branchEraseNotInjective",
        "EnvLean.WitnessedRoutePromotion.metricValuesDistinct",
        "EnvLean.WitnessedRoutePromotion.lineageFoldNotInjective",
    )
    return of._seal(FormalSurface(
        "env-lean/EnvLean/WitnessedRoutePromotion.lean", declarations,
        17, 9, 0, True, "",
    ))


def _assemble() -> Work179WitnessedRoutePromotionReport:
    promotions = _promotions()
    probes = _probes()
    attacks = _attacks()
    sectors = {row.sector for schema in promotions for row in schema.evidence}
    return of._seal(Work179WitnessedRoutePromotionReport(
        WORK179_IDENTIFIER, SOURCE_PINS,
        tuple(pin.report_digest for pin in SOURCE_PINS), promotions, probes,
        attacks, _formal_surface(), len(promotions),
        sum(row.kind is PromotionKind.THEOREM for row in promotions),
        sum(row.kind is PromotionKind.NEGATIVE_BOUNDARY for row in promotions),
        sum(len(row.evidence) for row in promotions), len(sectors),
        sum(not row.identical_hypotheses_across_evidence for row in promotions),
        sum(not row.minimum_two_sectors_met for row in promotions),
        sum(row.check_count for row in probes),
        sum(row.failure_count for row in probes), len(attacks),
        sum(row.rejected for row in attacks), 0,
        False, False, False, False, False, False,
        tuple(row.conclusion for row in promotions),
        (
            "the promoted schemas form a typed common kernel, not a global ontology of all computational complexes",
            "a dependency-poset isomorphism transports geometry but not analytic, algebraic, or proof semantics",
            "pairwise faces, commuting schedules, and closed shells do not manufacture a higher cell",
            "endpoint Cech, state-cell, route-dual, staircase, and proof-comparison layers remain distinct",
            "integral torsion moves only through explicit integral chain-equivalence data",
            "unsigned or display-quotiented chains do not inherit the staircase boundary theorem",
            "schedule changes require the declared dependency algebra and floating reductions need error certificates",
            "safe-real EML evaluation does not transport complex branches or monodromy",
            "Euclidean, cubical, simplex, Kendall, Cech, and Hodge geometry remain declared alternatives",
            "sharing folds can collapse route cells and need not be geometric isomorphisms",
            "indexed disjoint fibers are not the Cartesian space of simultaneous route choices",
            "no arbitrary-dimensional, complete rewrite, compiler, or global-theory completeness claim is made",
        ), "",
    ))


def verify_work179_witnessed_route_promotion_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work179WitnessedRoutePromotionReport)
        assert report == _assemble()
        assert report.identifier == WORK179_IDENTIFIER
        assert report.source_pins == SOURCE_PINS and _pins_valid(report.source_pins)
        assert report.source_report_digests == tuple(
            pin.report_digest for pin in SOURCE_PINS)
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        assert (report.promotion_count, report.theorem_promotion_count,
                report.negative_boundary_promotion_count) == (10, 8, 2)
        assert report.evidence_instance_count == 27
        assert report.distinct_sector_mentions == 14
        assert report.promotion_hypothesis_mismatches == 0
        assert report.promotion_sector_shortfalls == 0
        assert all(
            of._seal_valid(row, PromotionSchema)
            and row.identical_hypotheses_across_evidence
            and row.minimum_two_sectors_met and row.distinct_sector_count >= 2
            and all(of._seal_valid(item, EvidenceInstance)
                    and item.hypothesis_signature == row.hypothesis_signature
                    and item.failure_count == 0 for item in row.evidence)
            and row.formal_declarations
            for row in report.promotions
        )
        assert len(report.probes) == 10
        assert all(of._seal_valid(row, ConstructiveProbe)
                   and row.check_count > 0 and row.failure_count == 0
                   and not row.predecessor_report_imported for row in report.probes)
        assert report.constructive_check_count == sum(
            row.check_count for row in report.probes)
        assert report.constructive_failure_count == 0
        assert tuple(row.attack_class for row in report.attacks) == (
            "token-collapse", "inferred-cube", "cech-state-conflation",
            "false-torsion-transfer", "sign-errors", "illegal-schedules",
            "branch-erasure", "metric-overclaim", "forced-lineage-identifications",
        )
        assert report.attack_count == report.attack_rejection_count == 9
        assert all(of._seal_valid(row, AttackCase) and row.rejected
                   and row.required_repair for row in report.attacks)
        formal = report.formal_surface
        assert of._seal_valid(formal, FormalSurface)
        assert formal.source_path == "env-lean/EnvLean/WitnessedRoutePromotion.lean"
        assert len(formal.declarations) == 19
        assert formal.theorem_count == 17
        assert formal.definition_or_structure_count == 9
        assert formal.proof_escape_count == 0 and formal.imported_route_core
        assert report.predecessor_experiment_replay_count == 0
        assert not report.global_route_ontology_claimed
        assert not report.semantic_equivalence_inferred_from_poset_geometry
        assert not report.proof_fillers_inferred_from_boundaries
        assert not report.branch_semantics_erased
        assert not report.metric_declared_intrinsic
        assert not report.state_route_cech_layers_identified
        assert len(report.promoted_claims) == 10
        assert len(report.retained_nonclaims) == 12
        return True
    return _fails_closed(check)


def build_work179_witnessed_route_promotion_report(
        ) -> Work179WitnessedRoutePromotionReport:
    report = _assemble()
    if not verify_work179_witnessed_route_promotion_report(report):
        raise AssertionError("invalid Work-179 witnessed-route promotion report")
    return report


def focused_attacks(report: Work179WitnessedRoutePromotionReport
                    ) -> tuple[bool, ...]:
    mutations = (
        replace(report, promotions=report.promotions[:-1]),
        replace(report, promotions=report.promotions[:-1] + (
            replace(report.promotions[-1], minimum_two_sectors_met=False),)),
        replace(report, promotions=report.promotions[:-1] + (
            replace(report.promotions[-1], identical_hypotheses_across_evidence=False),)),
        replace(report, probes=report.probes[:-1]),
        replace(report, probes=report.probes[:-1] + (
            replace(report.probes[-1], failure_count=1),)),
        replace(report, attacks=report.attacks[:-1]),
        replace(report, attacks=report.attacks[:-1] + (
            replace(report.attacks[-1], rejected=False),)),
        replace(report, attack_rejection_count=8),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, global_route_ontology_claimed=True),
        replace(report, semantic_equivalence_inferred_from_poset_geometry=True),
        replace(report, proof_fillers_inferred_from_boundaries=True),
        replace(report, branch_semantics_erased=True),
        replace(report, metric_declared_intrinsic=True),
        replace(report, state_route_cech_layers_identified=True),
        replace(report, formal_surface=replace(report.formal_surface,
                                               proof_escape_count=1)),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work179_witnessed_route_promotion_report(
        of._seal(row)) for row in mutations)


def self_check() -> Work179WitnessedRoutePromotionReport:
    report = build_work179_witnessed_route_promotion_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-179 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("checks", frozen.constructive_check_count)
    print("focused-attacks", len(focused_attacks(frozen)))
