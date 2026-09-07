"""Work 1816: prospective rule complex and homological visibility sieve.

No row in this module has promotion authority.  Work 1819 reconstructs the
native deck before Work 1821 may extend the persistent grammar.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1816-Krasner-reflective-rule-complex/v1"
ARCHIVE_PATH = "evidence/Krasner-reflective-rule-complex-v1.json"
PARENT = "evidence/controlled-decomposition-promoted-grammar-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def spec(work, name, inputs, output, lane, residual=""):
    return (work, name, tuple(inputs), output, lane, residual)


SPECS = (
    spec(1775,"CharterKrasnerResidualCampaign",("ControlledResponseIndependentValidation",),"KrasnerResidualCampaignCharter","charter"),
    spec(1776,"ImportHyperfieldSourceContract",("KrasnerResidualCampaignCharter",),"HyperfieldSourceContract","source"),
    spec(1777,"BuildFiniteQuotientHyperfields",("HyperfieldSourceContract",),"FiniteQuotientHyperfieldAtlas","quotient"),
    spec(1778,"TransferQuotientAdditionToRelation",("FiniteQuotientHyperfieldAtlas","HyperfieldSourceContract"),"RelationalResidualTransfer","quotient","representative witnesses"),
    spec(1779,"BuildHyperadditionWitnessFibration",("RelationalResidualTransfer",),"HyperadditionWitnessFibration","witness","witness fibres"),
    spec(1780,"ClassifyQuotientHyperfieldMorphism",("FiniteQuotientHyperfieldAtlas","RelationalResidualTransfer"),"QuotientHyperfieldMorphism","quotient","colax/strong gap"),
    spec(1781,"LiftETPToRelationalHyperoperation",("RelationalResidualTransfer","NormalizedRuleSpanComplexV2"),"RelationalETPHyperoperation","ETP","all evaluation lifts"),
    spec(1782,"RetainEMLHyperfieldDescentObstruction",("RelationalResidualTransfer","SafeEMLCompiler"),"EMLHyperfieldDescentBoundary","EML","analytic modulus/branch data"),
    spec(1783,"BuildAssociativityCommonRefinement",("HyperadditionWitnessFibration","RelationalResidualTransfer"),"HyperadditionAssociativitySpan","coherence","intermediate histories"),
    spec(1784,"BuildHyperassociahedronPentagon",("HyperadditionAssociativitySpan","RelationalETPHyperoperation"),"HyperassociahedronPentagon","coherence","five parenthesized histories"),
    spec(1785,"ComputeWitnessGraphHomology",("HyperassociahedronPentagon","HyperadditionWitnessFibration"),"HyperassociahedronWitnessHomology","homology","H0 and H1"),
    spec(1786,"FillNativeWitnessRectangles",("HyperassociahedronWitnessHomology","HyperadditionAssociativitySpan"),"HyperassociahedronRectangleFillers","homology","unfilled H0 sectors"),
    spec(1787,"RetainRelativeGaugeSectors",("HyperassociahedronRectangleFillers","QuotientHyperfieldMorphism"),"HyperassociahedronGaugeSectors","coherence","relative gauge components"),
    spec(1788,"CalibrateHyperfieldHomologicalSieve",("HyperassociahedronWitnessHomology","HyperassociahedronRectangleFillers","DerivationFibreComplexV2"),"HyperfieldHomologicalSieve","reflection","ranking without promotion"),
    spec(1789,"ComposeNestedRelationalFolds",("RelationalResidualTransfer","HyperadditionAssociativitySpan","ControlledFoldDecomposition"),"NestedHyperfieldResidualFold","fold","compatible lift tree"),
    spec(1790,"ReviewWitnessCoherenceGate",("HyperassociahedronGaugeSectors","HyperfieldHomologicalSieve","NestedHyperfieldResidualFold"),"HyperfieldWitnessGateReview","review"),
    spec(1791,"BuildSignKrasnerCoefficientLadder",("HyperfieldSourceContract","QuotientHyperfieldMorphism"),"SignKrasnerCoefficientLadder","coefficient","lost sign"),
    spec(1792,"EvaluateTropicalNewtonRoots",("HyperfieldSourceContract","ResidueAwareTropicalSpectrumV2"),"TropicalHyperfieldNewtonPacket","polynomial","coefficient residues"),
    spec(1793,"ExposeHyperpolynomialNonassociativity",("SignKrasnerCoefficientLadder","RelationalETPHyperoperation"),"HyperpolynomialAssociativityBoundary","polynomial","parenthesization/system envelope"),
    spec(1794,"ExposeHyperrootLiftObstruction",("FiniteQuotientHyperfieldAtlas","HyperpolynomialAssociativityBoundary"),"HyperrootLiftBoundary","factorization","simultaneous representatives"),
    spec(1795,"ComputeSignDescartesMultiplicity",("SignKrasnerCoefficientLadder","HyperrootLiftBoundary"),"SignDescartesMultiplicityPacket","factorization","source root realization"),
    spec(1796,"SeparateSignedTropicalCollision",("SignDescartesMultiplicityPacket","TropicalHyperfieldNewtonPacket"),"SignedTropicalCollisionBoundary","collision","discriminant/deeper residue"),
    spec(1797,"TransportPlueckerCoefficientLadder",("SignKrasnerCoefficientLadder","TropicalHyperfieldNewtonPacket"),"PlueckerHyperfieldLadder","matroid","source realizability"),
    spec(1798,"ReconstructTriangleBergmanFan",("PlueckerHyperfieldLadder",),"TriangleBergmanHyperfieldReconstruction","matroid","initial residue"),
    spec(1799,"SeparateMatroidCoefficientShadows",("PlueckerHyperfieldLadder","SignKrasnerCoefficientLadder"),"MatroidCoefficientShadowBoundary","matroid","orientation and valuation"),
    spec(1800,"ReviewHyperfieldFactorizationGate",("HyperrootLiftBoundary","SignedTropicalCollisionBoundary","TriangleBergmanHyperfieldReconstruction","MatroidCoefficientShadowBoundary"),"HyperfieldFactorizationGateReview","review"),
    spec(1801,"BuildModulusQuotientHyperfield",("HyperfieldSourceContract","ControlledFoldDecomposition"),"ModulusQuotientHyperfield","geometry","circle orbit fibre"),
    spec(1802,"ClassifyTriangleWitnessRamification",("ModulusQuotientHyperfield","HyperadditionWitnessFibration"),"TriangleWitnessRamification","geometry","phase sheets"),
    spec(1803,"ComputeModulusComplementObserver",("TriangleWitnessRamification","CannonQuinnShapeBoundary"),"ModulusWitnessComplementObserver","topology","ambient complement"),
    spec(1804,"PromoteCollisionBlockProjector",("SignedTropicalCollisionBoundary","OffDiagonalProjectorResponseJet"),"BlockSpectralCollisionTheorem","collision","approach frame"),
    spec(1805,"MeasureTropicalCollisionOrder",("BlockSpectralCollisionTheorem","TropicalHyperfieldNewtonPacket"),"TropicalBlockCollisionPacket","collision","projector residue"),
    spec(1806,"BuildReesHNCollisionBlock",("TropicalBlockCollisionPacket","ResidueAwareHNBuildingPacket"),"ReesHNCollisionBlock","valuation","framed residue"),
    spec(1807,"ProveNoncommutingSinkStarLyapunov",("SourceNativeMatrixFlow","PositiveSemidefiniteLoewnerOrder"),"NoncommutingSinkStarAttractor","dynamics","mixed internal vertices"),
    spec(1808,"LiftBGPToParameterConnection",("EndpointBGPDynamicBoundaryV2","NoncommutingSinkStarAttractor"),"BGPCentralParameterConnection","BGP","moving endpoint response"),
    spec(1809,"TransportBGPHyperfieldRankShadow",("BGPCentralParameterConnection","PlueckerHyperfieldLadder"),"BGPHyperfieldRankShadow","BGP","Hermitian norm"),
    spec(1810,"ReviewCollisionBGPGate",("ModulusWitnessComplementObserver","ReesHNCollisionBlock","NoncommutingSinkStarAttractor","BGPHyperfieldRankShadow"),"CollisionBGPGateReview","review"),
    spec(1811,"BuildValuedHyperfieldTruncationTower",("HyperfieldSourceContract","TropicalHyperfieldNewtonPacket"),"ValuedHyperfieldTruncationTower","valuation","angular digits"),
    spec(1812,"ResolveValuedCancellationLiftTree",("ValuedHyperfieldTruncationTower","NestedHyperfieldResidualFold"),"ValuedCancellationLiftTree","valuation","inverse-limit effectivity"),
    spec(1813,"CompareTruncatedDVRPrecision",("ValuedHyperfieldTruncationTower","ValuedCancellationLiftTree"),"TruncatedDVRPrecisionComparison","valuation","diagonal precision budget"),
    spec(1814,"AttachPerfectoidValuedHyperfieldPort",("TruncatedDVRPrecisionComparison","PerfectoidComparisonNerve"),"PerfectoidValuedHyperfieldPort","perfectoid","fractional value strata"),
    spec(1815,"AttachJunHPointBerkovichReceiver",("TropicalHyperfieldNewtonPacket","PerfectoidValuedHyperfieldPort"),"JunHPointBerkovichAdapter","analytic","fine topology and initial residue"),
)

EVIDENCE_PATHS = {
1775:"evidence/krasner-residual-hypergeometry-charter-v1.json",1776:"evidence/hyperfield-source-contract-v1.json",1777:"evidence/finite-quotient-hyperfield-v1.json",1778:"evidence/relational-residual-transfer-v1.json",1779:"evidence/hyperaddition-witness-fibration-v1.json",1780:"evidence/quotient-hyperfield-morphism-v1.json",1781:"evidence/relational-ETP-hyperoperation-v1.json",1782:"evidence/EML-hyperfield-descent-obstruction-v1.json",1783:"evidence/hyperaddition-associativity-span-v1.json",1784:"evidence/hyperassociahedron-pentagon-v1.json",1785:"evidence/hyperassociahedron-witness-homology-v1.json",1786:"evidence/hyperassociahedron-rectangle-fillers-v1.json",1787:"evidence/hyperassociahedron-gauge-sectors-v1.json",1788:"evidence/hyperfield-homological-sieve-v1.json",1789:"evidence/nested-hyperfield-residual-fold-v1.json",1790:"evidence/hyperfield-witness-coherence-gate-review-v1.json",1791:"evidence/sign-Krasner-hyperfield-ladder-v1.json",1792:"evidence/tropical-hyperfield-Newton-v1.json",1793:"evidence/sign-hyperpolynomial-associativity-v1.json",1794:"evidence/hyperroot-lift-obstruction-v1.json",1795:"evidence/sign-Descartes-multiplicity-v1.json",1796:"evidence/signed-tropical-collision-shadow-v1.json",1797:"evidence/Pluecker-hyperfield-ladder-v1.json",1798:"evidence/triangle-Bergman-hyperfield-reconstruction-v1.json",1799:"evidence/matroid-coefficient-shadow-separation-v1.json",1800:"evidence/hyperfield-factorization-gate-review-v1.json",1801:"evidence/modulus-quotient-hyperfield-v1.json",1802:"evidence/triangle-witness-fibre-topology-v1.json",1803:"evidence/modulus-witness-complement-observer-v1.json",1804:"evidence/block-spectral-collision-theorem-v1.json",1805:"evidence/tropical-block-collision-packet-v1.json",1806:"evidence/Rees-HN-collision-block-v1.json",1807:"evidence/noncommuting-sink-star-Lyapunov-v1.json",1808:"evidence/BGP-central-parameter-connection-v1.json",1809:"evidence/BGP-hyperfield-rank-shadow-v1.json",1810:"evidence/collision-BGP-gate-review-v1.json",1811:"evidence/valued-hyperfield-truncation-tower-v1.json",1812:"evidence/valued-cancellation-lift-tree-v1.json",1813:"evidence/truncated-DVR-precision-comparison-v1.json",1814:"evidence/perfectoid-valued-hyperfield-port-v1.json",1815:"evidence/Jun-Hpoint-Berkovich-adapter-v1.json"}


def components(vertices, edges):
    parent = {v: v for v in vertices}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a != b: parent[b] = a
    for a, b, _ in edges: union(a, b)
    return len({find(v) for v in vertices})


def build(write=False):
    parent_grammar = json.loads((ROOT / PARENT).read_text())
    parent_output = {row["output_sort"]: row["id"] for row in parent_grammar["productions"]
                     if row.get("output_sort")}
    rules = []
    for index, (work, name, inputs, output, lane, residual) in enumerate(SPECS, 650):
        path = EVIDENCE_PATHS[work]; raw = (ROOT / path).read_bytes(); data = json.loads(raw)
        rules.append({"id": f"P{index}", "work": work, "name": name,
                      "input_sorts": inputs, "output_sort": output, "arity": len(inputs),
                      "lane": lane, "residual": residual,
                      "evidence": path, "evidence_sha256": hashlib.sha256(raw).hexdigest(),
                      "evidence_passes": data.get("failures") == 0,
                      "status": "awaiting-independent-campaign-adjudication",
                      "authority": "candidate visibility only"})
    producer = dict(parent_output); producer.update({r["output_sort"]: r["id"] for r in rules})
    edges = tuple((producer[input_sort], rule["id"], slot)
                  for rule in rules for slot, input_sort in enumerate(rule["input_sorts"])
                  if input_sort in producer)
    vertices = tuple(parent_output.values()) + tuple(r["id"] for r in rules)
    outgoing = defaultdict(list)
    for source, target, slot in edges: outgoing[source].append((target, slot))
    paths = []
    for source in vertices:
        for middle, first_slot in outgoing[source]:
            for target, second_slot in outgoing[middle]:
                paths.append((source, middle, target, first_slot, second_slot))
    fibres = defaultdict(list)
    for path in paths: fibres[(path[0], path[2])].append(path)
    shells = []
    lane_of = {r["id"]: r["lane"] for r in rules}
    for (source, target), fibre in fibres.items():
        if len(fibre) < 2: continue
        middle_lanes = {lane_of.get(path[1], "inherited") for path in fibre}
        score = 4 * len(fibre) + 3 * len(middle_lanes) + int(target in lane_of)
        shells.append({"source": source, "target": target,
                       "path_count": len(fibre), "middle_nodes": tuple(p[1] for p in fibre),
                       "middle_lane_count": len(middle_lanes), "sieve_score": score,
                       "status": "unfilled-ranked-shell"})
    shells = tuple(sorted(shells, key=lambda row: (-row["sieve_score"], row["source"], row["target"])))
    component_count = components(vertices, edges)
    cycle_rank = len(edges) - len(vertices) + component_count
    checks = {
        "parent_has_649_productions": len(parent_grammar["productions"]) == 649,
        "forty_one_prospective_rules": len(rules) == 41,
        "candidate_ids_650_through_690": tuple(r["id"] for r in rules) == tuple(f"P{i}" for i in range(650, 691)),
        "works_1775_through_1815": tuple(r["work"] for r in rules) == tuple(range(1775, 1816)),
        "all_evidence_receipts_pass": all(r["evidence_passes"] for r in rules),
        "all_interfaces_typed": all(r["arity"] == len(r["input_sorts"]) and r["output_sort"] for r in rules),
        "dependency_edges_nonempty": len(edges) > len(rules),
        "parallel_two_step_shells_found": bool(shells),
        "sieve_scores_sorted": all(a["sieve_score"] >= b["sieve_score"] for a, b in zip(shells, shells[1:])),
        "all_shells_unfilled": all(row["status"] == "unfilled-ranked-shell" for row in shells),
        "promotion_count_zero": all(r["authority"] == "candidate visibility only" for r in rules),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "Works 1775-1815 normalize to 41 typed prospective productions; their incidence generates a ranked family of parallel derivation shells, while the homological sieve grants none proof authority",
        "parent_grammar": PARENT, "parent_production_count": len(parent_grammar["productions"]),
        "prospective_rules": tuple(rules), "dependency_edges": edges,
        "graph_counts": {"vertices_with_parent": len(vertices), "new_dependency_edges": len(edges),
                         "components": component_count, "undirected_cycle_rank": cycle_rank,
                         "two_step_paths": len(paths), "parallel_shells": len(shells)},
        "ranked_shells": shells,
        "sieve_semantics": "score uses path multiplicity and middle-lane diversity to order review; a native equality proof or obstruction is still required",
        "promotion_count": 0,
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
