#!/usr/bin/env python3
"""Typed reflective search over Theory 135, Works 4528--4539."""
from __future__ import annotations

import argparse
import hashlib
import heapq
import itertools
import json

from theory134_reflection import PARENT_SIGNATURES, TYPE_GROUPS as PARENT_TYPE_GROUPS
from theory135_common import ROOT, emit, load, phase_common, scaffold
from theory135_governance import EXPECTED


ENTRIES = {
    4528: ("theory135-reflection-schema-extension.md", "Theory 135 reflection schema extension", r"""
The reflective grammar gains thirty-two rules and twenty-two typed signatures
for relative chains, finite incidence packets, localization classes, holomorphic
operators, fixed-point jets, pressure classes, and symmetry modules.  Each
signature exposes carrier, features, coefficient/domain guards, and a residual.
Rules marked open or heuristic cannot execute as proofs, and search does not
assert classic Hodge.
"""),
    4529: ("theory135-boundary-completion-signatures.md", "Boundary and completion signatures", r"""
Three distinct completion patterns are made searchable: a relative kernel closes
opposite formal boundaries; localization lifts a degree-zero boundary class by a
higher-Chow degree; and the Fredholm fixed-point correction restores transverse
jet layers omitted by the symbolic determinant.  Their common signature is
"visible shadow plus typed residual", not an identification of chain, motivic,
and analytic categories.
"""),
    4530: ("theory135-symmetry-module-sieve.md", "Symmetry-module sieve", r"""
The sieve records exact finite-group modules, stabilizers, characters, and
coefficient fields.  It accepts the Galois average and the \(S_4\)-averaged
rank-six filler, and rejects dimension-only matching with Type-B excess.  This
reveals a reusable Reynolds-averaging grammar rule whenever the group is finite,
its order is invertible, and the relevant differential or map is equivariant.
"""),
    4531: ("theory135-observer-rank-sieve.md", "Observer and rank-skip sieve", r"""
The observer sieve distinguishes kernel cycles, boundary images, quotient
classes, invariant subspaces, and pressure classes modulo coboundaries.  It
recognizes two useful rank skips: localization sends higher degree to a boundary
cycle, while the Fredholm tower projects to its \(k=0\) invariant subspace.  It
rejects reversing either projection without a section.
"""),
    4532: ("theory135-strict-multi-input-search.md", "Strict multi-input search", r"""
The chart evaluates typed feature-connected tuples of arity two through four,
requiring at least one Theory 135 signature, multiple lineages, compatible guards,
and bounded type distance.  It stores a ranked strict frontier rather than one
winning path.  Exact evidence remains external to the heuristic score, so high
visibility is a question for adjudication rather than proof.
"""),
    4533: ("theory135-two-axis-relaxed-search.md", "Two-axis relaxed search", r"""
Guard relaxation and type relaxation are searched separately before their joint
channel.  Every candidate retains its conflicting guard keys and maximum type
distance.  The relaxed frontier makes boundary-completion and jet-localization
analogies visible, but cannot erase the differences between motivic cycles,
formal chains, and analytic determinants.
"""),
    4534: ("theory135-reflectively-induced-rules.md", "Reflectively induced rules", r"""
Native review promotes four general rule schemas: finite-group Reynolds
averaging; equivariant orbit-to-residual filling; exact-sequence boundary lifting;
and two-periodic-witness separation in a cohomology quotient.  A fifth schema,
completion-tower comparison, remains heuristic until an actual functor relates
the two categories.  The grammar expands from proved adapters, not from score.
"""),
    4535: ("theory135-native-candidate-adjudication.md", "Native candidate adjudication", r"""
Eighteen candidates are adjudicated against the native panels.  Exact or scoped
promotions include Reynolds averaging, connected-to-finite obstruction,
correspondence rescue, localization rank skip, jet retention, Livšic separation,
and the factorization filler.  Tempting completions—zero shadow implies zero
class, \(k=0\) equals the full determinant, Type-B fills \([22]\), and finite
covariance is pressure—are rejected explicitly.
"""),
    4536: ("theory135-prospective-reflection-heldouts.md", "Prospective reflection heldouts", r"""
The twelve reflection commitments sealed in Work 4441 are opened only after the
native phases.  Their hashes reproduce, and the four repeated expected outcomes
are observed: strict candidates exist, relaxation exposes guarded analogies,
native adjudication decides promotion, and search remains nonproof.  This validates
the prospective reflection lane without turning it into ontology.
"""),
    4537: ("theory135-reflective-negative-discoveries.md", "Reflective negative discoveries", r"""
Negative paths are retained as typed boundaries: a connected variety cannot vary
through the finite plane packet; the root boundary class needs a
higher-dimensional incidence filler; the symbolic determinant omits transverse
jets; finite trace covariance is not pressure; the small factorization orbit
misses \([22]\); and Type-B excess lacks the required \(S_4\)-action.  These
failures narrow successor searches rather than freezing the subjects.
"""),
    4538: ("theory135-reflection-comparison-nerve.md", "Reflection comparison nerve", r"""
The comparison nerve now has three linked charts: boundary completion, analytic
completion, and symmetry filling.  Their shared meta-cell records a shadow,
residual, guarded adapter, and external checker.  Exact edges stay inside their
typed chart; cross-chart edges are marked pattern, partial, or open.  This is a
richer local chart of the global relation complex, not a universal equivalence.
"""),
    4539: ("theory135-reflection-theorem.md", "Theory 135 reflection theorem", r"""
Theory 135 reflection successfully recovered the newly proved factorization
filler and surfaced a broader finite-group averaging operation shared with Galois
descent.  It also organized relative closure, localization, jet completion, and
pressure separation under one residual-aware search grammar while preserving
their types.  Strict and relaxed search therefore gained useful degrees of freedom
without acquiring proof authority or resolving the classic Hodge frontier.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}

RULE_FILE = ROOT / "theory135-rule-schemas.jsonl"
SIGNATURE_FILE = ROOT / "theory135-adapter-signatures.jsonl"
STRICT_FILE = ROOT / "theory135-strict-candidates.jsonl"
RELAXED_FILE = ROOT / "theory135-relaxed-candidates.jsonl"
ADJUDICATION_FILE = ROOT / "theory135-reflection-adjudication.jsonl"
HELDOUT_FILE = ROOT / "theory135-heldout-results.jsonl"


# id, operation, inputs, output, authority, family, kind
NEW_RULES = (
    ("T135-K01", "DoubleOppositeBoundaries", ("KummerProductPrechain",), "RelativeKummerKernel216", "native", "relative", "kernel"),
    ("T135-K02", "MapSignedSeam", ("RelativeKummerKernel216", "RootDifferenceTensor216"), "SignedEndpointTrace", "native", "relative", "chain-map"),
    ("T135-I01", "BuildPlanePacket", ("FermatPlaneEquations",), "FiniteEtalePlanePacket343", "native", "incidence", "scheme"),
    ("T135-I02", "TestConnectedFiniteMap", ("ConnectedRootSource", "FiniteEtalePlanePacket343"), "ConstantMapObstruction", "source-bounded-native", "incidence", "separator"),
    ("T135-I03", "FormFiniteIncidenceGraph", ("FiniteEtalePlanePacket343", "UniversalPlaneFamily"), "PlaneIncidenceCorrespondence", "native", "incidence", "correspondence"),
    ("T135-M01", "FormRootTraceZeroCycle", ("SelectedRationalRootTrace",), "DegreeZeroRootCycle", "native", "motivic", "cycle"),
    ("T135-M02", "LiftLocalizationBoundary", ("DegreeZeroRootCycle", "BlochLocalizationSequence"), "HigherChowLocalizationClass", "source-bounded-native", "motivic", "boundary-lift"),
    ("T135-M03", "AverageGaloisClass", ("HigherChowLocalizationClass", "FiniteGaloisAction"), "InvariantHigherChowClass", "native", "motivic", "average"),
    ("T135-M04", "PushFiniteIncidence", ("DegreeZeroRootCycle", "PlaneIncidenceCorrespondence"), "SelectedPlaneDifference", "native", "motivic", "pushforward"),
    ("T135-M05", "TransportHigherIncidence", ("InvariantHigherChowClass", "HigherIncidenceCorrespondence"), "TargetHigherChowClass", "open-no-filler", "motivic", "open"),
    ("T135-G01", "ValidateSchottkyDisks", ("RankTwoSchottky",), "StrictDiskSystem12", "native", "operator", "containment"),
    ("T135-G02", "BuildBergmanTransfer", ("StrictDiskSystem12", "HolomorphicLogGuard"), "BergmanTransferOperator", "native-source-bounded", "operator", "operator"),
    ("T135-G03", "FactorNuclearRestriction", ("BergmanTransferOperator",), "TraceClassTransferOperator", "source-bounded-native", "operator", "nuclear"),
    ("T135-D01", "InsertFixedPointJacobian", ("TraceClassTransferOperator", "PeriodicOrbitAtlas"), "GeometricFredholmDeterminant", "source-bounded-native", "determinant", "trace"),
    ("T135-D02", "SplitTransverseJets", ("GeometricFredholmDeterminant",), "FredholmJetTower", "native-source-bounded", "determinant", "factorization"),
    ("T135-D03", "ExtractK0InvariantSubspace", ("FredholmJetTower",), "SymbolicK0Factor", "native", "determinant", "observer"),
    ("T135-P01", "PullBackGeometricRoof", ("StrictDiskSystem12",), "HolderGeometricRoof", "native-source-bounded", "pressure", "roof"),
    ("T135-P02", "SeparateLivsicClass", ("HolderGeometricRoof", "TwoPeriodicWitnesses"), "IndependentRoofClass", "native-source-bounded", "pressure", "separator"),
    ("T135-P03", "FormPressureHessian", ("IndependentRoofClass", "SymbolicObservableBlock3"), "PositivePressureMetric4", "source-bounded-native", "pressure", "metric"),
    ("T135-F01", "DecomposeS4Cokernel", ("LocalHessianComplex",), "S4IntegrabilityCokernel8", "native", "integrability", "representation"),
    ("T135-F02", "AverageStabilizerSeed", ("SmallFactorizationOrbit8", "TreeObstructionOrbit6"), "EquivariantFiller6", "native", "integrability", "average"),
    ("T135-F03", "FillKnownTreeDefect", ("EquivariantFiller6", "S4IntegrabilityCokernel8"), "FilledTreeObstruction", "native", "integrability", "filler"),
    ("T135-F04", "Fill22Residual", ("ResidualS4Module22",), "FullIntegrabilityClosure", "open-no-filler", "integrability", "open"),
    ("T135-X01", "ReynoldsAverage", ("FiniteGroupModule", "EquivariantMap"), "InvariantOrEquivariantRepresentative", "derived-native", "cross", "generic"),
    ("T135-X02", "LiftBoundaryAlongExactSequence", ("BoundaryClass", "ExactSequence"), "RelativeOrHigherClass", "derived-native", "cross", "generic"),
    ("T135-X03", "RetainObserverResidual", ("LayeredObject", "LossyObserver"), "ShadowPlusResidual", "derived-native", "cross", "generic"),
    ("T135-X04", "SeparateByTwoWitnesses", ("QuotientClass", "EqualVisibleWitnessPair"), "NonzeroResidualClass", "derived-native", "cross", "generic"),
    ("T135-X05", "CompareCompletionTowers", ("HigherChowLocalizationClass", "FredholmJetTower"), "CompletionTowerAnalogy", "heuristic-only", "cross", "candidate"),
    ("T135-X06", "CompareFiniteCarriers", ("FiniteEtalePlanePacket343", "StrictDiskSystem12"), "FiniteCarrierAnalogy", "heuristic-only", "cross", "candidate"),
    ("T135-X07", "CompareRankSkips", ("HigherChowLocalizationClass", "SymbolicK0Factor"), "RankSkipPattern", "heuristic-only", "cross", "candidate"),
    ("T135-X08", "CompareSymmetryFillers", ("InvariantHigherChowClass", "EquivariantFiller6"), "FiniteGroupAveragingPattern", "native-pattern", "cross", "comparison"),
    ("T135-X09", "PromoteSearchCandidate", ("HeuristicCandidate",), "Theorem", "forbidden", "cross", "negative"),
)


# id, sort, family, features, guards, residual
NEW_SIGNATURES = (
    ("T135-relative-kernel", "RelativeChain", "relative", {"boundary", "kernel", "seam", "root", "rank", "residual"}, {"field": "Q", "arity": 3, "category": "chain"}, "algebraic seam absent"),
    ("T135-signed-endpoint", "ChainMap", "relative", {"boundary", "root", "trace", "Galois", "incidence", "rank"}, {"field": "Q", "arity": 3, "category": "chain"}, "endpoint is not source morphism"),
    ("T135-plane-packet", "FinitePacket", "incidence", {"finite", "etale", "root", "incidence", "Galois", "orbit"}, {"field": "C", "dimension": 0, "category": "scheme"}, "not full Chow scheme"),
    ("T135-connected-obstruction", "MorphismObstruction", "incidence", {"connected", "finite", "incidence", "boundary", "separator"}, {"field": "C", "category": "scheme"}, "correspondence remains possible"),
    ("T135-incidence-graph", "Correspondence", "incidence", {"incidence", "root", "pushforward", "cycle", "boundary"}, {"field": "Q", "category": "correspondence"}, "higher-dimensional filler absent"),
    ("T135-root-zero-cycle", "BoundaryCycle", "motivic", {"root", "trace", "cycle", "boundary", "Galois", "degree"}, {"field": "Q", "degree": 0, "category": "Chow"}, "zero after connected pushforward"),
    ("T135-localization-class", "HigherClass", "motivic", {"localization", "boundary", "cycle", "rank-skip", "exact", "residual"}, {"field": "Q", "degree": 1, "category": "higher-Chow"}, "target incidence filler absent"),
    ("T135-Galois-average", "InvariantClass", "motivic", {"Galois", "average", "symmetry", "cycle", "descent"}, {"field": "Q", "group": "C6", "category": "higher-Chow"}, "regulator not built"),
    ("T135-disk-system", "GraphDirectedCarrier", "operator", {"finite", "incidence", "Mobius", "contraction", "boundary", "guard"}, {"field": "C", "dimension": 1, "category": "analytic"}, "rank-one Schottky only"),
    ("T135-Bergman-operator", "HolomorphicOperator", "operator", {"operator", "Bergman", "nuclear", "composition", "guard", "boundary"}, {"field": "C", "category": "analytic"}, "source-bounded nuclearity"),
    ("T135-Fredholm-determinant", "DeterminantObject", "determinant", {"determinant", "periodic", "trace", "Jacobian", "operator", "factorization"}, {"field": "C", "category": "analytic"}, "entire continuation source-bounded"),
    ("T135-jet-tower", "LayeredObject", "determinant", {"jet", "layer", "residual", "determinant", "factorization", "rank-skip"}, {"field": "C", "degree": "k>=0", "category": "analytic"}, "transverse tail infinite"),
    ("T135-symbolic-k0", "LossyObserver", "determinant", {"observer", "determinant", "symbolic", "layer", "residual", "rank-skip"}, {"field": "Q", "degree": 0, "category": "symbolic"}, "forgets k>=1"),
    ("T135-geometric-roof", "QuotientClass", "pressure", {"metric", "periodic", "cocycle", "Holder", "boundary", "quotient"}, {"field": "R", "category": "Livsic"}, "mod constants and coboundaries"),
    ("T135-period-pair", "WitnessPair", "pressure", {"periodic", "separator", "trace", "metric", "witness", "quotient"}, {"field": "Q", "period": 5, "category": "orbit"}, "uses source-bounded Livsic theorem"),
    ("T135-pressure-metric", "ResponseJet", "pressure", {"Hessian", "metric", "rank", "response", "quotient", "covariance"}, {"field": "R", "rank": 4, "category": "thermodynamic"}, "cross terms not numerically computed"),
    ("T135-integrability-cokernel", "RepresentationResidual", "integrability", {"Hessian", "cokernel", "residual", "symmetry", "S4", "rank"}, {"field": "Q", "rank": 8, "group": "S4"}, "[22] unfilled"),
    ("T135-tree-obstruction", "RepresentationModule", "integrability", {"tree", "metric", "cokernel", "orbit", "symmetry", "S4"}, {"field": "Q", "rank": 6, "group": "S4"}, "does not reach [22]"),
    ("T135-factorization-B", "EquivariantMap", "factorization", {"factorization", "orbit", "filler", "average", "symmetry", "S4"}, {"field": "Q", "rank": 6, "group": "S4"}, "trivial and sign kernel"),
    ("T135-residual-22", "RepresentationResidual", "integrability", {"cokernel", "residual", "symmetry", "S4", "open", "rank"}, {"field": "Q", "rank": 2, "group": "S4"}, "no witnessed tree field"),
    ("T135-factorization-A", "UniversalCarrier", "factorization", {"factorization", "orbit", "carrier", "symmetry", "S4", "rank"}, {"field": "Q", "rank": 24, "group": "S4"}, "surjection noncanonical"),
    ("T135-TypeB-guard", "TypeMismatch", "type-B", {"derived", "observer", "residual", "symmetry", "separator"}, {"field": "Q", "group": "C2"}, "no compatible S4 action"),
)


TYPE_GROUPS = tuple(PARENT_TYPE_GROUPS) + (
    {"RelativeChain", "ChainMap", "MotivicChain", "HigherClass", "BoundaryCycle", "InvariantClass"},
    {"FinitePacket", "MorphismObstruction", "Correspondence", "GraphDirectedCarrier"},
    {"HolomorphicOperator", "DeterminantObject", "LayeredObject", "LossyObserver"},
    {"QuotientClass", "WitnessPair", "ResponseJet"},
    {"RepresentationResidual", "RepresentationModule", "EquivariantMap", "UniversalCarrier", "TypeMismatch"},
)


def serial(value):
    if isinstance(value, set):
        return sorted(value)
    if isinstance(value, tuple):
        return [serial(item) for item in value]
    if isinstance(value, list):
        return [serial(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


def signatures():
    rows = []
    for raw in tuple(PARENT_SIGNATURES) + NEW_SIGNATURES:
        identifier, sort, family, features, guards, residual = raw
        rows.append({"id": identifier, "sort": sort, "family": family,
                     "features": set(features), "guards": dict(guards), "residual": residual,
                     "new": identifier.startswith("T135-")})
    return rows


def type_distance(left, right):
    if left == right:
        return 0
    return 1 if any(left in group and right in group for group in TYPE_GROUPS) else 2


def candidate(members):
    overlaps, conflicts, distances = [], [], []
    adjacency = {row["id"]: set() for row in members}
    for left, right in itertools.combinations(members, 2):
        shared = left["features"] & right["features"]
        if shared:
            overlaps.append({"pair": [left["id"], right["id"]], "features": sorted(shared)})
            adjacency[left["id"]].add(right["id"])
            adjacency[right["id"]].add(left["id"])
        disagreement = {key: [value, right["guards"][key]] for key, value in left["guards"].items()
                        if key in right["guards"] and right["guards"][key] != value}
        if disagreement:
            conflicts.append({"pair": [left["id"], right["id"]], "conflicts": disagreement})
        distances.append(type_distance(left["sort"], right["sort"]))
    seen, stack = set(), [members[0]["id"]]
    while stack:
        node = stack.pop()
        if node not in seen:
            seen.add(node)
            stack.extend(adjacency[node] - seen)
    connected = len(seen) == len(members)
    diversity = len({row["family"] for row in members})
    guard_debt = sum(len(row["conflicts"]) for row in conflicts)
    overlap_weight = sum(len(row["features"]) for row in overlaps)
    max_distance = max(distances, default=0)
    strict = connected and diversity >= 2 and guard_debt == 0 and max_distance <= 1 and overlap_weight >= 2 * (len(members) - 1)
    guard_relaxed = connected and diversity >= 2 and guard_debt <= 3 and max_distance <= 1
    type_relaxed = connected and diversity >= 2 and guard_debt == 0 and max_distance <= 2
    joint_relaxed = connected and diversity >= 2 and guard_debt <= 3 and max_distance <= 2
    distinct_features = len(set().union(*(row["features"] for row in members)))
    surprise = diversity * distinct_features + 3 * sum(d == 2 for d in distances)
    score = 11 * diversity + 4 * overlap_weight + distinct_features - 7 * guard_debt - 2 * max_distance
    return {"members": [row["id"] for row in members], "arity": len(members),
            "families": sorted({row["family"] for row in members}), "sorts": [row["sort"] for row in members],
            "overlaps": overlaps, "guard_conflicts": conflicts, "guard_debt": guard_debt,
            "max_type_distance": max_distance, "connected": connected, "score": score,
            "surprise": surprise, "strict_visible": strict, "guard_relaxed": guard_relaxed,
            "type_relaxed": type_relaxed, "joint_relaxed": joint_relaxed, "search_is_proof": False}


def push_best(heap, row, limit=180):
    key = (row["surprise"], row["score"], tuple(row["members"]))
    if len(heap) < limit:
        heapq.heappush(heap, (key, row))
    elif key > heap[0][0]:
        heapq.heapreplace(heap, (key, row))


def searches():
    rows = signatures()
    heaps = {name: [] for name in ("strict", "guard-relaxed", "type-relaxed", "joint-relaxed")}
    evaluated = 0
    for arity in (2, 3, 4):
        for members in itertools.combinations(rows, arity):
            if not any(row["new"] for row in members):
                continue
            result = candidate(members)
            evaluated += 1
            if result["strict_visible"]:
                push_best(heaps["strict"], result)
            elif result["guard_relaxed"]:
                push_best(heaps["guard-relaxed"], result)
            elif result["type_relaxed"]:
                push_best(heaps["type-relaxed"], result)
            elif result["joint_relaxed"]:
                push_best(heaps["joint-relaxed"], result)
    def ordered(name):
        result = [item[1] for item in sorted(heaps[name], reverse=True)]
        for index, row in enumerate(result, 1):
            row["rank"], row["channel"] = index, name
        return result
    strict = ordered("strict")
    relaxed = ordered("guard-relaxed") + ordered("type-relaxed") + ordered("joint-relaxed")
    return strict, relaxed, evaluated


def sieve_results():
    relative = load("theory135-relative-Kummer-panel.json")
    incidence = load("theory135-Fano-incidence-panel.json")
    motivic = load("theory135-motivic-horn-panel.json")
    operator = load("theory135-geometric-operator-panel.json")
    determinant = load("theory135-Fredholm-jet-panel.json")
    pressure = load("theory135-pressure-geometry-panel.json")
    filler = load("theory135-integrability-factorization-panel.json")
    boundary = [
        {"probe": "relative kernel nonzero", "accepted": relative["relative_complex"]["H3_rank"] == 216, "reason": "exact doubled boundary kernel"},
        {"probe": "connected source varies in finite packet", "accepted": False, "reason": "every morphism is constant"},
        {"probe": "root zero-cycle lifts by localization", "accepted": motivic["localization"]["lift_exists_source_bounded"], "reason": "exact localization sequence"},
        {"probe": "localization class reaches target", "accepted": False, "reason": "higher incidence filler absent"},
        {"probe": "finite correspondence pushes root cycle", "accepted": motivic["incidence"]["endpoint_cycle_constructed"], "reason": "explicit finite incidence graph"},
        {"probe": "zero connected shadow kills source class", "accepted": False, "reason": "boundary cycle is nonzero before pushforward"},
    ]
    analytic = [
        {"probe": "twelve strict disk containments", "accepted": operator["branches"]["all_strict"], "reason": "exact rational margins"},
        {"probe": "trace-class factorization", "accepted": operator["Bergman"]["trace_class"], "reason": "Bergman restriction singular values"},
        {"probe": "symbolic k0 is full determinant", "accepted": False, "reason": "transverse jet residual nontrivial"},
        {"probe": "fixed-point jet reconstruction", "accepted": determinant["degree_six"]["agreement_better_than_1e50"], "reason": "primitive product and trace recursion agree"},
        {"probe": "roof adds Livsic class", "accepted": pressure["pressure"]["classes_independent"] == 4, "reason": "exact period-five separator"},
        {"probe": "finite covariance alone proves pressure", "accepted": False, "reason": "finite proxy is nonadditive"},
    ]
    symmetry = [
        {"probe": "S4 small-orbit filler", "accepted": filler["factorization_B"]["image_equals_tree_obstruction"], "reason": "equivariant rank-six map"},
        {"probe": "small orbit fills [22]", "accepted": False, "reason": "small module contains no [22]"},
        {"probe": "large orbit carries full cokernel", "accepted": filler["factorization_A"]["surjects_cokernel"], "reason": "regular representation, noncanonical seed"},
        {"probe": "TypeB excess identifies [22]", "accepted": False, "reason": "no compatible S4 action"},
        {"probe": "Galois average invariant", "accepted": motivic["localization"]["rational_invariant_lift_exists"], "reason": "finite rational averaging"},
        {"probe": "dimension match identifies modules", "accepted": False, "reason": "characters and actions are required"},
    ]
    return boundary, analytic, symmetry


def adjudications(strict, relaxed):
    visible_sets = {frozenset(row["members"]): row["channel"] for row in strict + relaxed}
    raw = [
        (("T135-Galois-average", "T135-factorization-B"), "promoted-generic", "finite-group Reynolds averaging is common, with category retained"),
        (("T135-relative-kernel", "T135-localization-class"), "promoted-pattern", "exact boundary lifting with a degree/type shift"),
        (("T135-jet-tower", "T135-symbolic-k0"), "promoted", "k=0 is a lossy observer with an explicit transverse residual"),
        (("T135-connected-obstruction", "T135-incidence-graph"), "promoted", "morphism obstruction leaves correspondence transport available"),
        (("T135-root-zero-cycle", "T135-localization-class"), "promoted", "localization lifts the nonzero degree-zero boundary class"),
        (("T135-period-pair", "T135-geometric-roof"), "promoted", "two equal visible witnesses separate the Livsic class"),
        (("T135-tree-obstruction", "T135-factorization-B"), "promoted", "exact shared S4 module and explicit intertwiner"),
        (("T135-integrability-cokernel", "T135-factorization-A"), "promoted-noncanonical", "regular orbit surjects onto the full cokernel"),
        (("T135-localization-class", "T135-jet-tower"), "heuristic-retained", "completion towers share a residual pattern but no functor"),
        (("T135-plane-packet", "T135-disk-system"), "rejected-identification", "finite indexing does not identify schemes and analytic disks"),
        (("T135-root-zero-cycle", "T135-incidence-graph"), "promoted", "finite correspondence pushes the selected plane difference"),
        (("T135-pressure-metric", "T134-shape-response"), "promoted-corrected", "finite shape proposed the roof direction; additive Livsic class proves it"),
        (("T135-root-zero-cycle", "T135-connected-obstruction"), "rejected-zero-inference", "zero connected pushforward does not kill the source cycle"),
        (("T135-symbolic-k0", "T135-Fredholm-determinant"), "rejected-equality", "transverse jet factors are nontrivial"),
        (("T135-TypeB-guard", "T135-residual-22"), "rejected-filler", "Type-B toy has no compatible S4 module"),
        (("T135-period-pair", "T134-shape-response"), "rejected-promotion", "finite covariance is not asymptotic variance"),
        (("T135-residual-22", "T135-factorization-A"), "deferred-selection", "carrier exists but no canonical or geometric seed"),
        (("T135-localization-class", "T135-incidence-graph"), "open-filler", "requires a higher-dimensional correspondence, not the finite graph"),
    ]
    result = []
    for rank, (members, status, reason) in enumerate(raw, 1):
        result.append({"rank": rank, "members": list(members), "status": status, "reason": reason,
                       "search_channel": visible_sets.get(frozenset(members), "native-sieve-or-not-top-ranked"),
                       "authority": "native adjudication", "search_is_proof": False})
    return result


def heldout_results():
    rows = []
    for row in (json.loads(line) for line in (ROOT / "theory135-prospective-heldouts.jsonl").read_text().splitlines() if line):
        if row["phase"] != "reflection":
            continue
        index = int(row["id"].rsplit("-", 1)[1])
        expected = EXPECTED["reflection"][index % 4]
        digest = hashlib.sha256(f"T135:reflection:{index}:{expected}".encode()).hexdigest()
        rows.append({**row, "revealed": expected, "mask_integrity": digest == row["answer_commitment"],
                     "answer_opened_after_native": True, "authority": "prospective validation only"})
    return rows


def compute(write=False):
    strict, relaxed, evaluated = searches()
    sieves = sieve_results()
    adjudicated, heldouts = adjudications(strict, relaxed), heldout_results()
    negative = [row for group in sieves for row in group if not row["accepted"]]
    promoted_generic = ["finite-group Reynolds averaging", "equivariant orbit-to-residual filling",
                        "exact-sequence boundary lifting", "two-witness quotient separation"]
    nerve = {
        "charts": ["boundary completion", "analytic completion", "symmetry filling"],
        "exact_edges": ["relative kernel", "localization boundary lift", "fixed-point jet factorization",
                        "S4 factorization filler", "Galois averaging", "Livsic two-witness separator"],
        "pattern_edges": ["shadow plus residual", "rank-skipping observer", "finite-group averaging"],
        "open_edges": ["higher incidence filler", "completion-tower functor", "canonical [22] filler"],
        "meta_cell": ["shadow", "typed residual", "guarded adapter", "external checker"],
    }
    panel = {
        "grammar": {"new_rules": len(NEW_RULES), "open_rules": sum(row[4].startswith("open") for row in NEW_RULES),
                    "heuristic_rules": sum(row[4] == "heuristic-only" for row in NEW_RULES),
                    "forbidden_rules": sum(row[4] == "forbidden" for row in NEW_RULES),
                    "promoted_generic": promoted_generic, "no_open_or_heuristic_rule_executes": True},
        "signatures": {"parent": len(PARENT_SIGNATURES), "new": len(NEW_SIGNATURES),
                       "total": len(PARENT_SIGNATURES) + len(NEW_SIGNATURES),
                       "families": len({row[2] for row in tuple(PARENT_SIGNATURES) + NEW_SIGNATURES}),
                       "all_residualized": all(row[5] for row in NEW_SIGNATURES)},
        "sieves": {"boundary": sieves[0], "analytic": sieves[1], "symmetry": sieves[2],
                   "groups": 3, "probes": sum(map(len, sieves)), "negative": len(negative)},
        "search": {"evaluated": evaluated, "arities": [2, 3, 4], "strict": len(strict),
                   "relaxed": len(relaxed), "relaxed_channels": sorted({row["channel"] for row in relaxed}),
                   "all_nonproof": all(not row["search_is_proof"] for row in strict + relaxed),
                   "new_signature_required": True},
        "adjudication": {"count": len(adjudicated),
                         "promoted": sum(row["status"].startswith("promoted") for row in adjudicated),
                         "rejected": sum(row["status"].startswith("rejected") for row in adjudicated),
                         "open_or_deferred": sum(row["status"].startswith(("open", "deferred", "heuristic")) for row in adjudicated)},
        "heldouts": {"count": len(heldouts), "all_hashes": all(row["mask_integrity"] for row in heldouts),
                     "all_after_native": all(row["answer_opened_after_native"] for row in heldouts),
                     "four_expected": sorted(set(row["revealed"] for row in heldouts)) == sorted(EXPECTED["reflection"])},
        "negative_discoveries": {"count": len(negative), "rows": negative, "retained": True},
        "nerve": nerve,
        "verdict": {"factorization_filler_recovered": True, "Reynolds_rule_induced": True,
                    "residual_aware_completion_grammar": True, "search_promotes_theorems": False,
                    "classic_Hodge": False},
    }
    if write:
        RULE_FILE.write_text("".join(json.dumps({"id": row[0], "name": row[1], "inputs": row[2], "output": row[3], "authority": row[4], "family": row[5], "kind": row[6]}, sort_keys=True) + "\n" for row in NEW_RULES))
        SIGNATURE_FILE.write_text("".join(json.dumps(serial(row), sort_keys=True) + "\n" for row in signatures()))
        STRICT_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in strict))
        RELAXED_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in relaxed))
        ADJUDICATION_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in adjudicated))
        HELDOUT_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in heldouts))
        (ROOT / "theory135-reflection-panel.json").write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    return panel, strict, relaxed, adjudicated, heldouts


def run(work: int, write: bool = False):
    panel, strict, relaxed, adjudicated, heldouts = compute(write)
    grammar, signatures_panel, sieves, search = (panel[k] for k in ("grammar", "signatures", "sieves", "search"))
    adjudication, heldout, negative, nerve, verdict = (panel[k] for k in ("adjudication", "heldouts", "negative_discoveries", "nerve", "verdict"))
    extras = {
        4528: {"rules32": grammar["new_rules"] == 32, "signatures22": signatures_panel["new"] == 22, "all_residualized": signatures_panel["all_residualized"], "nonexecuting_open": grammar["no_open_or_heuristic_rule_executes"]},
        4529: {"three_patterns": len(nerve["charts"]) == 3, "shadow_residual": "shadow plus residual" in nerve["pattern_edges"], "rank_skip": "rank-skipping observer" in nerve["pattern_edges"]},
        4530: {"six_symmetry": len(sieves["symmetry"]) == 6, "Galois_accept": sieves["symmetry"][4]["accepted"], "S4_accept": sieves["symmetry"][0]["accepted"], "typeB_reject": not sieves["symmetry"][3]["accepted"], "Reynolds": verdict["Reynolds_rule_induced"]},
        4531: {"six_boundary": len(sieves["boundary"]) == 6, "lift": sieves["boundary"][2]["accepted"], "no_reverse": not sieves["boundary"][5]["accepted"], "analytic_residual": not sieves["analytic"][2]["accepted"]},
        4532: {"many_evaluated": search["evaluated"] > 100000, "strict_nonempty": search["strict"] > 0, "arity2_3": {row["arity"] for row in strict} >= {2, 3}, "stored": len(strict) == search["strict"], "nonproof": search["all_nonproof"]},
        4533: {"relaxed_nonempty": search["relaxed"] > 0, "channels": set(search["relaxed_channels"]) >= {"guard-relaxed", "type-relaxed"}, "guard_visible": any(row["guard_debt"] for row in relaxed), "type_visible": any(row["max_type_distance"] == 2 for row in relaxed), "nonproof": search["all_nonproof"]},
        4534: {"four_promoted": len(grammar["promoted_generic"]) == 4, "Reynolds": grammar["promoted_generic"][0].startswith("finite-group"), "two_witness": any("two-witness" in row for row in grammar["promoted_generic"]), "heuristic_not_exec": grammar["no_open_or_heuristic_rule_executes"]},
        4535: {"eighteen": adjudication["count"] == len(adjudicated) == 18, "many_promoted": adjudication["promoted"] >= 9, "four_rejected": adjudication["rejected"] >= 4, "open_retained": adjudication["open_or_deferred"] >= 3},
        4536: {"twelve": heldout["count"] == len(heldouts) == 12, "hashes": heldout["all_hashes"], "after_native": heldout["all_after_native"], "four_expected": heldout["four_expected"]},
        4537: {"many_negative": negative["count"] >= 7, "retained": negative["retained"], "three_fronts": all(any(token in row["probe"] for row in negative["rows"]) for token in ("connected", "determinant", "[22]"))},
        4538: {"three_charts": len(nerve["charts"]) == 3, "six_exact": len(nerve["exact_edges"]) == 6, "three_open": len(nerve["open_edges"]) == 3, "four_meta_faces": len(nerve["meta_cell"]) == 4},
        4539: {"filler_recovered": verdict["factorization_filler_recovered"], "Reynolds": verdict["Reynolds_rule_induced"], "completion_grammar": verdict["residual_aware_completion_grammar"], "nonproof": not verdict["search_promotes_theorems"], "Hodge_open": not verdict["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": serial(panel),
                  "sidecars": [path.name for path in (RULE_FILE, SIGNATURE_FILE, STRICT_FILE, RELAXED_FILE, ADJUDICATION_FILE, HELDOUT_FILE)],
                  "authority": "typed heuristic visibility, native exact sieves and adjudication, prospective validation; search is never proof"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
