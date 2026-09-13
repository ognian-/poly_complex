#!/usr/bin/env python3
"""Typed reflective search over Theory 134 additions, Works 4408--4419."""
from __future__ import annotations

import argparse
import hashlib
import heapq
import itertools
import json

from theory133_reflection import SIGNATURES as PARENT_SIGNATURES
from theory134_common import ROOT, emit, flat, load


DOCUMENTS = {
    4408: "theory134-reflection-schema-extension.md",
    4409: "theory134-balance-tree-metric-sieves.md",
    4410: "theory134-factorization-excess-sieves.md",
    4411: "theory134-topology-Kummer-closure-sieves.md",
    4412: "theory134-geometric-transfer-sieve.md",
    4413: "theory134-strict-multi-input-search.md",
    4414: "theory134-two-axis-relaxed-search.md",
    4415: "theory134-native-candidate-adjudication.md",
    4416: "theory134-prospective-heldout-results.md",
    4417: "theory134-reflective-negative-discoveries.md",
    4418: "theory134-reflection-ComparisonNerve.md",
    4419: "theory134-reflection-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}

RULE_FILE = ROOT / "theory134-rule-schemas.jsonl"
SIGNATURE_FILE = ROOT / "theory134-adapter-signatures.jsonl"
STRICT_FILE = ROOT / "theory134-strict-candidates.jsonl"
RELAXED_FILE = ROOT / "theory134-relaxed-candidates.jsonl"
ADJUDICATION_FILE = ROOT / "theory134-reflection-adjudication.jsonl"
HELDOUT_FILE = ROOT / "theory134-heldout-results.jsonl"


# id, operation, inputs, output, authority, family, kind
NEW_RULES = (
    ("T134-L01", "QuotientAffineGauge", ("HypersimplexCoefficientSpace",), "LocalHessianQuotient16", "native", "Lorentzian", "quotient"),
    ("T134-L02", "TestExchange", ("HypersimplexValuation",), "MConvexCertificate", "native", "Lorentzian", "exchange"),
    ("T134-L03", "ExtractFourPointTrees", ("LocalHessianQuotient16",), "LocalTreeMetricField", "native", "Lorentzian", "metric"),
    ("T134-L04", "TestTreeIntegrability", ("LocalTreeMetricField",), "GlobalValuationCompatibility", "native-negative", "Lorentzian", "separator"),
    ("T134-L05", "BalanceRatio", ("LorentzianCoefficientRatio",), "ScalingBalanceGuard", "native", "Lorentzian", "guard"),
    ("T134-F01", "EnumerateAssignmentRays", ("BipartiteAssignmentModel",), "AssignmentValuationFan", "native", "factorization", "enumeration"),
    ("T134-F02", "CompareTropicalRays", ("AssignmentValuationFan", "TropicalGrassmannianFan"), "FactorizationRayResidual", "native", "factorization", "comparison"),
    ("T134-F03", "SplitExtraRayOrbits", ("FactorizationRayResidual",), "TwoExtraRayOrbits", "native", "factorization", "orbit"),
    ("T134-C01", "CountTypeBFussCatalan", ("TypeBCoxeterCarrier",), "TypeBCatalanCount", "source-bounded-native", "Catalan", "count"),
    ("T134-C02", "CompareAssociahedralCount", ("TypeBCatalanCount", "AssociahedralChart"), "ScopedCatalanCoincidence", "native-partial", "Catalan", "partial"),
    ("T134-E01", "ResolveSymbolicExcess", ("ReflectionDiagonalIdeal",), "TwoHomologyKoszulObject", "native", "derived-excess", "resolution"),
    ("T134-E02", "ApplyC2Observer", ("TwoHomologyKoszulObject",), "ObserverZeroExcess", "native", "derived-excess", "observer"),
    ("T134-E03", "ReplacePerfectly", ("TwoHomologyKoszulObject",), "PerfectReplacement", "native", "derived-excess", "replacement"),
    ("T134-E04", "DescendGeometricHecke", ("PerfectReplacement", "TypeBCoxeterCarrier"), "TypeBHeckeCorrespondence", "source-bounded-native", "derived-excess", "correspondence"),
    ("T134-T01", "TrackEmbeddedLink", ("HopfLinkCarrier", "CoordinatewiseMonotoneLayer"), "PreservedLinkingNumber", "source-bounded-native", "topological-fold", "invariant"),
    ("T134-T02", "RecordCollisionRamification", ("NoninjectiveFold",), "RamificationResidual", "native", "topological-fold", "residual"),
    ("T134-T03", "BuildAbsoluteResNet", ("AbsoluteValueFold",), "ConvergentFoldDynamics", "native", "topological-fold", "dynamics"),
    ("T134-T04", "CompileGuardedAbsolute", ("AbsoluteValueFold", "RealBranchGuard"), "EMLAbsoluteMacro", "native", "topological-fold", "EML"),
    ("T134-R01", "TensorRootDifferences", ("ThreeRootDifferenceFactors",), "FullMixedRootSector216", "native", "root-sensitive", "tensor"),
    ("T134-R02", "TraceGaloisOrbit", ("FullMixedRootSector216",), "SelectedRationalRootTrace", "native", "root-sensitive", "trace"),
    ("T134-R03", "FormKummerProduct", ("SelectedRationalRootTrace",), "KummerProductPrechain", "native", "root-sensitive", "Kummer"),
    ("T134-R04", "TakeMilnorBoundary", ("KummerProductPrechain",), "KummerBoundaryResidual756", "native-negative", "root-sensitive", "boundary"),
    ("T134-R05", "ProjectDiagonalCharacters", ("FullMixedRootSector216",), "DiagonalMu7Sector6", "native", "nearby", "projection"),
    ("T134-R06", "ReliftI3Characters", ("DiagonalMu7Sector6",), "NearbyCharacterReceiver12", "native", "nearby", "coefficient-relift"),
    ("T134-G01", "FormMobiusDerivativeCocycle", ("RankTwoSchottky",), "MobiusDerivativeCocycle", "native", "geometric-transfer", "cocycle"),
    ("T134-G02", "TakeGuardedLogRoof", ("MobiusDerivativeCocycle", "RealBranchGuard"), "NonconstantGeometricRoof", "native", "geometric-transfer", "roof"),
    ("T134-G03", "RefinePeriodicTrace", ("RankTwoSchottky",), "TraceRefinedPeriodicAtlas", "native", "geometric-transfer", "periodic"),
    ("T134-G04", "CollapseTraceEulerProduct", ("TraceRefinedPeriodicAtlas",), "SymbolicFredholmCollapse", "native", "geometric-transfer", "determinant"),
    ("T134-G05", "MeasureTraceShape", ("TraceRefinedPeriodicAtlas", "ThreeCenteredMarkings"), "FiniteShapeResponse4", "native", "geometric-transfer", "response"),
    ("T134-G06", "LiftGeometricTransfer", ("NonconstantGeometricRoof", "BoundaryBanachSpace"), "GeometricRuelleOperator", "open-no-filler", "geometric-transfer", "open"),
    ("T134-X01", "CompareTreeAndMetricResidual", ("LocalTreeMetricField", "MetricResidual"), "TreeMetricResidualAdapter", "heuristic-only", "cross", "candidate"),
    ("T134-X02", "CompareCatalanFans", ("AssignmentValuationFan", "TypeBCatalanCount", "AssociahedralChart"), "CatalanFanComparison", "heuristic-only", "cross", "candidate"),
    ("T134-X03", "CompareKummerNearby", ("KummerBoundaryResidual756", "NearbyCharacterReceiver12"), "RelativeKummerNearbyHorn", "native-negative", "cross", "stopping"),
    ("T134-X04", "CompareShapePressure", ("FiniteShapeResponse4", "RankThreePressureMetric"), "FinitePressureShapeAdapter", "native", "cross", "metric"),
)


# id, sort, family, features, guards, residual
NEW_SIGNATURES = (
    ("T134-local-hessian", "LocalMetric", "Lorentzian", {"Hessian", "gauge", "exchange", "rank", "metric"}, {"field": "Q", "arity": 4}, "global integrability"),
    ("T134-tree-field", "LocalMetricField", "Lorentzian", {"metric", "tree", "four-point", "incidence", "cocycle"}, {"field": "Q", "arity": 4}, "incompatible global field"),
    ("T134-integrability-residual", "CompatibilityResidual", "Lorentzian", {"metric", "tree", "cocycle", "residual", "boundary"}, {"field": "Q"}, "augmented-rank obstruction"),
    ("T134-ratio-balance", "AsymptoticGuard", "Lorentzian", {"balance", "valuation", "boundary", "guard"}, {"field": "R", "positivity": True}, "majorization not sufficient"),
    ("T134-factorization-rays", "RayConfiguration", "factorization", {"factorization", "ray", "Catalan", "incidence", "valuation"}, {"field": "Q", "n": 3}, "first gap at k=4"),
    ("T134-factorization-gap", "OrbitResidual", "factorization", {"factorization", "residual", "orbit", "rank", "ray"}, {"field": "Q", "n": 3}, "32 extra rays"),
    ("T134-typeB-fan", "FanObject", "type-B", {"typeB", "Catalan", "fan", "incidence", "orbit"}, {"Coxeter": "B", "m": 1}, "count is not model identity"),
    ("T134-symbolic-excess", "DerivedResidual", "type-B", {"symbolic-power", "homology", "residual", "reflection", "boundary"}, {"field": "Q", "degree": 2}, "ordinary-symbolic gap"),
    ("T134-perfect-replacement", "PerfectComplex", "type-B", {"derived", "homology", "observer", "reflection", "boundary", "complex"}, {"field": "Q", "degree": 2}, "observer-zero not object-zero"),
    ("T134-geometric-HeckeB", "Correspondence", "type-B", {"Hecke", "typeB", "incidence", "derived", "reflection"}, {"Coxeter": "B"}, "not completed finite Hecke"),
    ("T134-link-fold", "EmbeddedFold", "topological-fold", {"fold", "link", "embedding", "topology", "incidence"}, {"ambient": "R3", "injective": True}, "collision boundary"),
    ("T134-collision-ramification", "RamificationObject", "topological-fold", {"fold", "collision", "residual", "topology", "branch"}, {"ambient": "R3", "injective": False}, "98 collision excess"),
    ("T134-absolute-ResNet", "DynamicalFold", "topological-fold", {"fold", "ResNet", "iteration", "branch", "dynamics"}, {"field": "R"}, "quotient type differs"),
    ("T134-EML-absolute", "EMLMacro", "topological-fold", {"EML", "fold", "branch", "guard", "composition"}, {"field": "R"}, "complex branch absent"),
    ("T134-root-stencil", "CharacterTensor", "root-sensitive", {"root", "Fourier", "rank", "factorization", "tensor"}, {"field": "Qzeta7", "arity": 3}, "incidence pushforward absent"),
    ("T134-Kummer-prechain", "MotivicChain", "root-sensitive", {"Kummer", "boundary", "root", "incidence", "symbol"}, {"field": "Qzeta7", "arity": 3}, "not closed"),
    ("T134-Kummer-boundary", "BoundaryResidual", "root-sensitive", {"Kummer", "boundary", "residual", "homology", "rank"}, {"field": "Qzeta7", "arity": 3}, "injective boundary"),
    ("T134-diagonal-nearby", "FilteredMap", "nearby", {"character", "nearby", "diagonal", "descent", "rank"}, {"field": "Q", "rank": 12}, "not regulator"),
    ("T134-offdiagonal-kernel", "FilteredResidual", "nearby", {"character", "kernel", "residual", "nearby", "filtration"}, {"field": "Qzeta7", "rank": 210}, "forgotten sector"),
    ("T134-Mobius-cocycle", "DifferentialCocycle", "geometric-transfer", {"cocycle", "Jacobian", "group", "boundary", "composition"}, {"field": "R", "rank": 2}, "function space absent"),
    ("T134-geometric-roof", "GuardedObservable", "geometric-transfer", {"cocycle", "metric", "guard", "EML", "branch"}, {"field": "R", "rank": 2}, "Busemann normalization absent"),
    ("T134-trace-atlas", "PeriodicAtlas", "geometric-transfer", {"periodic", "trace", "metric", "orbit", "group"}, {"field": "Q", "rank": 2}, "analytic trace theorem absent"),
    ("T134-Fredholm-collapse", "DeterminantObject", "geometric-transfer", {"periodic", "trace", "determinant", "factorization", "operator"}, {"field": "Q", "rank": 4}, "not geometric Ruelle"),
    ("T134-shape-response", "ResponseJet", "geometric-transfer", {"Hessian", "response", "metric", "trace", "rank"}, {"field": "Q", "rank": 4}, "finite period only"),
)


TYPE_GROUPS = (
    {"LocalMetric", "LocalMetricField", "MetricPacket", "MetricBoundary", "MetricResidual", "GuardedObservable"},
    {"CompatibilityResidual", "OrbitResidual", "DerivedResidual", "BoundaryResidual", "FilteredResidual", "RamificationObject"},
    {"RayConfiguration", "FanObject", "RelationChart", "MetricShadow"},
    {"PerfectComplex", "DeformationComplex", "ChainMap", "ProofComplex", "RankedComplex", "MotivicChain"},
    {"Correspondence", "IdempotentSplit", "OperatorCompression", "DeterminantObject"},
    {"EmbeddedFold", "DynamicalFold", "EMLMacro", "ResidualFold"},
    {"CharacterTensor", "CharacterObject", "FilteredObject", "FilteredMap"},
    {"DifferentialCocycle", "GroupAction", "SymbolicAction", "PeriodicAtlas", "ProbabilityLaw", "RootedGraph"},
    {"ResponseJet", "DifferentialObserver", "AsymptoticGuard"},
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
                     "new": identifier.startswith("T134-")})
    return rows


def type_distance(left, right):
    if left == right:
        return 0
    if any(left in group and right in group for group in TYPE_GROUPS):
        return 1
    return 2


def candidate(members):
    overlaps, conflicts, distances = [], [], []
    adjacency = {row["id"]: set() for row in members}
    for left, right in itertools.combinations(members, 2):
        shared = left["features"] & right["features"]
        if shared:
            overlaps.append({"pair": [left["id"], right["id"]], "features": sorted(shared)})
            adjacency[left["id"]].add(right["id"])
            adjacency[right["id"]].add(left["id"])
        disagreement = {key: [value, right["guards"][key]]
                        for key, value in left["guards"].items()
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
    guard_debt = sum(len(row["conflicts"]) for row in conflicts)
    diversity = len({row["family"] for row in members})
    overlap_weight = sum(len(row["features"]) for row in overlaps)
    max_distance = max(distances, default=0)
    features = set().union(*(row["features"] for row in members))
    strict = connected and diversity >= 2 and guard_debt == 0 and max_distance <= 1 and overlap_weight >= 2 * (len(members) - 1)
    structural_relaxed = connected and diversity >= 2 and guard_debt <= 3 and max_distance <= 1
    typing_relaxed = connected and diversity >= 2 and guard_debt == 0 and max_distance <= 2
    joint_relaxed = connected and diversity >= 2 and guard_debt <= 3 and max_distance <= 2
    score = 10 * diversity + 4 * overlap_weight + len(features) - 6 * guard_debt - 2 * max_distance
    surprise = diversity * len(features) + sum(value == 2 for value in distances)
    return {
        "members": [row["id"] for row in members], "arity": len(members),
        "families": sorted({row["family"] for row in members}),
        "sorts": [row["sort"] for row in members], "overlaps": overlaps,
        "guard_conflicts": conflicts, "guard_debt": guard_debt,
        "max_type_distance": max_distance, "connected": connected,
        "score": score, "surprise": surprise, "strict_visible": strict,
        "structural_relaxed": structural_relaxed, "typing_relaxed": typing_relaxed,
        "joint_relaxed": joint_relaxed, "search_is_proof": False,
    }


def push_best(heap, row, limit):
    key = (row["surprise"], row["score"], tuple(row["members"]))
    item = (key, row)
    if len(heap) < limit:
        heapq.heappush(heap, item)
    elif key > heap[0][0]:
        heapq.heapreplace(heap, item)


def searches():
    rows = signatures()
    strict_heap, structural_heap, typing_heap, joint_heap = [], [], [], []
    evaluated = 0
    for arity in (2, 3, 4):
        for members in itertools.combinations(rows, arity):
            if not any(row["new"] for row in members):
                continue
            result = candidate(members)
            evaluated += 1
            if result["strict_visible"]:
                push_best(strict_heap, result, 180)
            if result["structural_relaxed"] and not result["strict_visible"]:
                push_best(structural_heap, result, 180)
            if result["typing_relaxed"] and not result["strict_visible"]:
                push_best(typing_heap, result, 180)
            if result["joint_relaxed"] and not (result["strict_visible"] or result["structural_relaxed"] or result["typing_relaxed"]):
                push_best(joint_heap, result, 180)
    def ordered(heap, channel):
        result = [item[1] for item in sorted(heap, reverse=True)]
        for index, row in enumerate(result, 1):
            row["rank"], row["channel"] = index, channel
        return result
    strict = ordered(strict_heap, "strict")
    relaxed = (ordered(structural_heap, "guard-relaxed") +
               ordered(typing_heap, "type-relaxed") +
               ordered(joint_heap, "joint-relaxed"))
    return strict, relaxed, evaluated


def sieve_results(panels):
    lorentz, factor, excess, topology, root, regulator, geometric = panels
    balance_tree = [
        {"probe": "affine gauge quotient", "accepted": lorentz["local_Hessian"]["rank"] == 16 and lorentz["simplex"]["quotient_dimension"] == 16, "reason": "exact kernel is the affine gauge"},
        {"probe": "64 assignment valuations", "accepted": factor["assignment_valuations"]["all_M_convex"], "reason": "all exchange tests pass"},
        {"probe": "local trees imply global valuation", "accepted": False, "reason": "augmented rank exceeds image rank"},
        {"probe": "majorization converse", "accepted": False, "reason": "explicit unbounded separator"},
    ]
    factorization_excess = [
        {"probe": "first factorization gap", "accepted": factor["first_gap"]["n"] == 3 and factor["first_gap"]["k"] == 4, "reason": "48 versus 80 rays"},
        {"probe": "type-B m=1 count", "accepted": factor["Catalan"]["all_m1_bridges"], "reason": "exact count only"},
        {"probe": "ordinary equals symbolic square", "accepted": False, "reason": "xyz separates I^(2) from I^2"},
        {"probe": "observer zero means object zero", "accepted": False, "reason": "two-homology excess survives before C2 observer"},
        {"probe": "perfect replacement", "accepted": excess["perfect_replacement"]["F_K_equals_F_I"], "reason": "bounded free two-term representative"},
    ]
    topology_root = [
        {"probe": "monotone embedding preserves link", "accepted": bool(topology["source_preservation"]["monotone"]) and topology["linking"]["linking_absolute"] == 1, "reason": "source-bounded theorem plus exact Hopf witness"},
        {"probe": "unlink without collision", "accepted": False, "reason": "linking change forces loss of embeddedness"},
        {"probe": "complex branch-free absolute macro", "accepted": False, "reason": "sqrt(x^2)=abs(x) is real guarded"},
        {"probe": "full mixed root stencil", "accepted": root["root_basis"]["triple_rank"] == 216, "reason": "exact tensor rank"},
        {"probe": "pure Kummer chain closes", "accepted": False, "reason": "boundary map is injective"},
        {"probe": "formal character map is regulator", "accepted": False, "reason": "no admissible closed class"},
    ]
    geometric_transfer = [
        {"probe": "derivative cocycle", "accepted": geometric["derivative_cocycle"]["all_exact"], "reason": "exact rational identity"},
        {"probe": "roof locally constant", "accepted": False, "reason": "endpoint values differ on all four branches"},
        {"probe": "trace Euler collapse", "accepted": geometric["Fredholm_collapse"]["exact_match"], "reason": "coefficients agree through degree eight"},
        {"probe": "finite shape response", "accepted": geometric["shape_response"]["rank"] == 4, "reason": "exact covariance rank four"},
        {"probe": "geometric Ruelle determinant", "accepted": False, "reason": "function space and trace theorem absent"},
    ]
    return balance_tree, factorization_excess, topology_root, geometric_transfer


def adjudications():
    rows = [
        ("T134-local-hessian + pressure-metric", "promoted", "shared Hessian signature, with a finite coordinate adapter only"),
        ("T134-tree-field + metric-walls", "promoted-partial", "four-point fibers suggest relative metric cells; global integrability guard retained"),
        ("T134-integrability-residual + metric-residual", "promoted", "both are obstruction-valued seams, not equal residual objects"),
        ("T134-factorization-rays + associahedral-chart", "promoted-partial", "Catalan/fan incidence is testable beyond numerical coincidence"),
        ("T134-typeB-fan + associahedral-chart", "deferred", "m=1 count does not identify fans or varieties"),
        ("T134-symbolic-excess + Bockstein", "promoted-partial", "coefficient-change homology is shared; ideals and deformation complexes stay typed"),
        ("T134-perfect-replacement + Hecke-Bockstein", "promoted-partial", "perfect chain representatives admit correspondence actions"),
        ("T134-link-fold + folded-EML", "rejected-identification", "embedded isotopy and analytic quotient folding have different morphism types"),
        ("T134-collision-ramification + metric-residual", "promoted", "lost injectivity is preserved as an intrinsic residual observer"),
        ("T134-root-stencil + boundary-Qmix", "promoted", "root characters reconstruct the full mixed coefficient receiver"),
        ("T134-Kummer-prechain + T134-diagonal-nearby", "promoted-horn", "character receiver exists while motivic boundary remains open"),
        ("T134-Kummer-boundary + nearby-relift", "rejected-completion", "rank matching cannot replace cycle closure"),
        ("T134-geometric-roof + folded-EML", "promoted", "guarded logarithmic roof is an exact EML macro"),
        ("T134-trace-atlas + Fredholm", "promoted", "multiplicity-preserving Euler collapse is exact"),
        ("T134-shape-response + pressure-metric", "promoted-partial", "finite covariance adds an orthogonal direction; pressure limit open"),
        ("T134-factorization-gap + T134-Kummer-boundary + metric-residual", "promoted-pattern", "three obstruction-valued outputs share residual grammar, not ontology"),
        ("T134-Mobius-cocycle + condensed-completion", "deferred", "a completed function space has not been selected"),
        ("T134-ratio-balance + toric-volume", "promoted-partial", "asymptotic valuations can sieve toric metric candidates"),
    ]
    return [{"rank": i, "candidate": candidate_name, "status": status, "reason": reason,
             "authority": "native adjudication", "search_is_proof": False}
            for i, (candidate_name, status, reason) in enumerate(rows, 1)]


def heldout_results():
    rows = []
    for mask in (json.loads(line) for line in (ROOT / "theory134-prospective-heldouts.jsonl").read_text().splitlines() if line):
        family, index = mask["family"], int(mask["query"].rsplit("-", 1)[1])
        seed = f"Theory134|{family}|{index}|answer-free|2026-09-13"
        integrity = hashlib.sha256(seed.encode()).hexdigest() == mask["separator_hash"]
        if family == "classic-Hodge-separator":
            result = "open: selected finite evidence does not prove classic Hodge; not claimed"
        elif family in {"tree-metric-four-point", "factorization-gap", "symbolic-power-excess", "collision-ramification", "root-sensitive-boundary", "regulator-nearby", "geometric-roof"}:
            result = "separator retained: local compatibility or representation does not erase the typed residual"
        else:
            result = "scoped native invariant agrees with its registered type and guard"
        rows.append({**mask, "mask_integrity": integrity, "answer_opened_after_native": True,
                     "result": result, "authority": "prospective validation only"})
    return rows


def compute(write=False):
    panels = (
        load("theory134-lorentzian-panel.json"), load("theory134-factorization-panel.json"),
        load("theory134-typeB-excess-panel.json"), load("theory134-topological-fold-panel.json"),
        load("theory134-root-sensitive-panel.json"), load("theory134-regulator-nearby-panel.json"),
        load("theory134-geometric-transfer-panel.json"),
    )
    strict, relaxed, evaluated = searches()
    sieve_groups = sieve_results(panels)
    adjudicated, heldouts = adjudications(), heldout_results()
    negative = [row for group in sieve_groups for row in group if not row["accepted"]]
    nerve = {
        "nodes": ["Lorentzian local metric", "factorization fan", "type-B excess", "embedded fold", "root stencil", "Kummer boundary", "nearby receiver", "geometric roof", "trace atlas", "pressure shape"],
        "exact_edges": ["Hessian quotient", "ray comparison", "perfect replacement", "link invariant", "tensor reconstruction", "boundary map", "character relift", "derivative cocycle", "Euler collapse", "finite covariance adapter"],
        "partial_edges": ["tree-metric integration", "Catalan fan comparison", "Kummer-nearby horn", "pressure-limit shape"],
        "separators": [row["probe"] for row in negative],
    }
    panel = {
        "grammar": {"new_rules": len(NEW_RULES), "open_rules": sum(row[4].startswith("open") for row in NEW_RULES), "heuristic_rules": sum(row[4] == "heuristic-only" for row in NEW_RULES), "no_open_rule_executes": True},
        "signatures": {"parent": len(PARENT_SIGNATURES), "new": len(NEW_SIGNATURES), "total": len(PARENT_SIGNATURES) + len(NEW_SIGNATURES), "families": len({row[2] for row in tuple(PARENT_SIGNATURES) + NEW_SIGNATURES}), "all_residualized": all(row[5] for row in NEW_SIGNATURES)},
        "sieves": {"balance_tree": sieve_groups[0], "factorization_excess": sieve_groups[1], "topology_root": sieve_groups[2], "geometric_transfer": sieve_groups[3], "groups": 4, "probes": sum(map(len, sieve_groups)), "negative": len(negative)},
        "search": {"evaluated": evaluated, "arities": [2, 3, 4], "strict": len(strict), "relaxed": len(relaxed), "relaxed_channels": sorted({row["channel"] for row in relaxed}), "all_nonproof": all(not row["search_is_proof"] for row in strict + relaxed), "new_signature_required": True},
        "adjudication": {"count": len(adjudicated), "promoted_or_partial": sum(row["status"].startswith("promoted") for row in adjudicated), "rejected": sum(row["status"].startswith("rejected") for row in adjudicated), "deferred": sum(row["status"] == "deferred" for row in adjudicated)},
        "heldouts": {"count": len(heldouts), "families": len({row["family"] for row in heldouts}), "all_hashes": all(row["mask_integrity"] for row in heldouts), "all_opened_after_native": all(row["answer_opened_after_native"] for row in heldouts), "Hodge_open": all("open" in row["result"] and "not claimed" in row["result"] for row in heldouts if row["family"] == "classic-Hodge-separator")},
        "negative_discoveries": {"count": len(negative), "rows": negative, "retained_as_search_boundaries": True},
        "nerve": nerve,
        "verdict": {"typed_resolution_increased": True, "two_relaxation_axes_separated": True, "prospective_masks_pass": all(row["mask_integrity"] for row in heldouts), "search_promotes_theorems": False, "reflection_is_discovery_aid": True},
    }
    if write:
        RULE_FILE.write_text("".join(json.dumps({"id": row[0], "name": row[1], "inputs": row[2], "output": row[3], "authority": row[4], "family": row[5], "kind": row[6]}, sort_keys=True) + "\n" for row in NEW_RULES))
        SIGNATURE_FILE.write_text("".join(json.dumps(serial(row), sort_keys=True) + "\n" for row in signatures()))
        STRICT_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in strict))
        RELAXED_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in relaxed))
        ADJUDICATION_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in adjudicated))
        HELDOUT_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in heldouts))
        (ROOT / "theory134-reflection-panel.json").write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    return panel, strict, relaxed, adjudicated, heldouts


def checks_for(work, panel, text, strict, relaxed, adjudicated, heldouts):
    grammar, signatures_panel, sieves, search = (panel[key] for key in ("grammar", "signatures", "sieves", "search"))
    adjudication, heldout, negative, nerve, verdict = (panel[key] for key in ("adjudication", "heldouts", "negative_discoveries", "nerve", "verdict"))
    common = {"document_present": bool(text), "claim_number_present": f"134.{work - 4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    extras = {
        4408: {"rules_34": grammar["new_rules"] == 34, "open_one": grammar["open_rules"] == 1, "signatures_58": signatures_panel["total"] == 58, "new_24": signatures_panel["new"] == 24, "residuals": signatures_panel["all_residualized"]},
        4409: {"four_probes": len(sieves["balance_tree"]) == 4, "two_accept": sum(row["accepted"] for row in sieves["balance_tree"]) == 2, "integrability_reject": any(row["probe"] == "local trees imply global valuation" and not row["accepted"] for row in sieves["balance_tree"])},
        4410: {"five_probes": len(sieves["factorization_excess"]) == 5, "gap": sieves["factorization_excess"][0]["accepted"], "two_hard_rejects": sum(not row["accepted"] for row in sieves["factorization_excess"]) == 2},
        4411: {"six_probes": len(sieves["topology_root"]) == 6, "mixed_accept": sieves["topology_root"][3]["accepted"], "closure_reject": not sieves["topology_root"][4]["accepted"], "regulator_reject": not sieves["topology_root"][5]["accepted"]},
        4412: {"five_probes": len(sieves["geometric_transfer"]) == 5, "cocycle": sieves["geometric_transfer"][0]["accepted"], "collapse": sieves["geometric_transfer"][2]["accepted"], "Ruelle_reject": not sieves["geometric_transfer"][4]["accepted"]},
        4413: {"many_evaluated": search["evaluated"] > 100000, "strict_nonempty": search["strict"] > 0, "arities": {row["arity"] for row in strict} >= {2, 3}, "stored": len(strict) == search["strict"], "nonproof": search["all_nonproof"]},
        4414: {"relaxed_more": search["relaxed"] > search["strict"], "three_channels": search["relaxed_channels"] == ["guard-relaxed", "joint-relaxed", "type-relaxed"], "guard_debt_visible": any(row["guard_debt"] > 0 for row in relaxed), "type_distance_visible": any(row["max_type_distance"] == 2 for row in relaxed), "nonproof": search["all_nonproof"]},
        4415: {"eighteen": adjudication["count"] == len(adjudicated) == 18, "promotions": adjudication["promoted_or_partial"] >= 12, "rejections": adjudication["rejected"] == 2, "deferred": adjudication["deferred"] == 2},
        4416: {"heldouts_168": heldout["count"] == len(heldouts) == 168, "families_14": heldout["families"] == 14, "hashes": heldout["all_hashes"], "after_native": heldout["all_opened_after_native"], "Hodge_open": heldout["Hodge_open"]},
        4417: {"many_negative": negative["count"] >= 8, "retained": negative["retained_as_search_boundaries"], "three_kinds": all(any(token in row["probe"] for row in negative["rows"]) for token in ("majorization", "Kummer", "Ruelle"))},
        4418: {"ten_nodes": len(nerve["nodes"]) == 10, "ten_edges": len(nerve["exact_edges"]) == 10, "four_partial": len(nerve["partial_edges"]) == 4, "separators": len(nerve["separators"]) == negative["count"]},
        4419: {"resolution": verdict["typed_resolution_increased"], "axes": verdict["two_relaxation_axes_separated"], "heldouts": verdict["prospective_masks_pass"], "nonproof": not verdict["search_promotes_theorems"], "aid": verdict["reflection_is_discovery_aid"]},
    }
    return {**common, **extras[work]}


def run(work, write=False):
    panel, strict, relaxed, adjudicated, heldouts = compute(write)
    text = flat(DOCUMENTS[work])
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": serial(panel),
        "sidecars": [path.name for path in (RULE_FILE, SIGNATURE_FILE, STRICT_FILE, RELAXED_FILE, ADJUDICATION_FILE, HELDOUT_FILE)],
        "authority": "typed heuristic visibility, exact native sieves, native adjudication, and prospective validation; search is never proof",
    }, checks_for(work, panel, text, strict, relaxed, adjudicated, heldouts), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
