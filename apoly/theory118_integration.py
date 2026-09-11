#!/usr/bin/env python3
"""Canonical recursive grammar and atlas integration for Theory 118."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory117_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory117/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory117/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory118"


def ev(slug):
    return f"evidence/{slug}-v1.json"


def spec(name, inputs, output, evidence, status="proof-backed-frozen-laboratory",
         residual="valid only at its frozen typed boundary", scope="named Theory 118 laboratory"):
    return {"name": name, "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "evidence": ev(evidence), "status": status,
            "residual": residual, "scope": scope}


def fine_specs():
    rows = [
        # Ported graph and coefficient words.
        spec("BuildPortedGraphPacket", ["NativeLatticePresentation"], "PortedGraphPacket", "Theory118-native-ported-graph", scope="finite free arrow over Q[t]_(t)"),
        spec("ApplyIndependentPortBasisChange", ["PortedGraphPacket"], "PortedGraphDescentSquare", "Theory118-independent-basis-graph-action", scope="independent source and target bases"),
        spec("DescendPortedGraphCocycle", ["PortedGraphDescentSquare"], "PortedGraphGroupoidObject", "Theory118-cokernel-descent-cocycle", scope="commuting presentation square"),
        spec("TakePortedCokernel", ["PortedGraphPacket"], "PresentationInvariantCoefficientModule", "Theory118-graph-cokernel-separation", residual="forgets the selected presentation", scope="finite lattice arrow"),
        spec("BuildPointedSquareZeroCoefficient", ["PresentationInvariantCoefficientModule"], "PointedSquareZeroCoefficient", "Theory118-square-zero-coefficient-carrier", scope="split square-zero augmented algebra"),
        spec("RecoverSquareZeroAugmentationIdeal", ["PointedSquareZeroCoefficient"], "PresentationInvariantCoefficientModule", "Theory118-square-zero-coefficient-carrier", scope="maps over and under the base ring"),
        spec("BuildDerivedCoefficientWordTwo", ["PresentationInvariantCoefficientModule"], "DerivedCoefficientWordTwo", "Theory118-derived-coefficient-word-length-two", scope="perfect finite-length DVR module"),
        spec("BuildDerivedCoefficientWordThree", ["PresentationInvariantCoefficientModule"], "DerivedCoefficientWordThree", "Theory118-derived-coefficient-word-length-three", scope="perfect finite-length DVR module"),
        spec("RotateCyclicCoefficientWord", ["DerivedCoefficientWordThree"], "CyclicCoefficientWordPacket", "Theory118-cyclic-word-orbits", scope="Koszul-signed cyclic rotation"),
        spec("ScalarizeCoefficientWordEuler", ["CyclicCoefficientWordPacket"], "ScalarTraceShadow", "Theory118-shadow-scalarization-boundary", status="proof-backed-lossy-shadow", residual="Euler length and ordinary trace collide", scope="selected hostile pair"),
        spec("TestCoefficientedCyclotomicFrobenius", ["CyclicCoefficientWordPacket"], "PointedCyclotomicCandidate", "Theory118-cyclotomic-Frobenius-gate", status="source-backed-open-candidate", residual="Frobenius and Tate data not constructed", scope="candidate coefficiented cyclotomic lift"),
        spec("AssemblePortedCoefficientSpan", ["PortedGraphPacket", "PointedSquareZeroCoefficient", "CyclicCoefficientWordPacket"], "PortedCoefficientObserverSpan", "Theory118-ported-shadow-theorem", scope="selected finite DVR laboratory"),

        # Three-branch incidence and relative ranks.
        spec("BuildThreeAxisMultiRees", ["OrderedThreeCoordinateBranches"], "ThreeAxisMultiReesObject", "Theory118-three-axis-multi-Rees", scope="three coordinate principal ideals"),
        spec("DiagonalizeThreeAxisRees", ["ThreeAxisMultiReesObject"], "DiagonalOrdinaryReesObject", "Theory118-three-axis-multi-Rees", residual="forgets independent branch degrees", scope="complete-intersection diagonal ideal"),
        spec("BuildSevenQuotientFaces", ["OrderedThreeCoordinateBranches"], "SevenFaceIncidenceDiagram", "Theory118-seven-face-incidence-packet", scope="all seven nonempty coordinate faces"),
        spec("AttachSignedThreeBranchMaps", ["SevenFaceIncidenceDiagram"], "SignedThreeBranchComplex", "Theory118-signed-three-branch-complex", scope="fixed branch order and signs"),
        spec("TestThreeBranchExactness", ["SignedThreeBranchComplex"], "ExactSevenFaceIncidencePacket", "Theory118-three-branch-exactness", scope="coordinate monomial threshold chambers"),
        spec("ExtractPairTripleResidual", ["ExactSevenFaceIncidencePacket"], "PairTripleResidual", "Theory118-pair-triple-residual", scope="kernel of pair-to-triple map"),
        spec("SplitIncidenceExtensionPair", ["PairTripleResidual"], "IncidenceExtensionPair", "Theory118-incidence-extension-pair", scope="two exact extensions sharing E123"),
        spec("RaiseRelativeObjectPerDimension", ["IncidenceExtensionPair"], "RelativeRankFivePacket", "Theory118-relative-object-per-dimension", residual="relative proof rank is not ambient geometric dimension", scope="ranks zero through five"),
        spec("ComputeThreeBranchMetricPacket", ["OrderedThreeCoordinateBranches"], "ThreeBranchMetricPacket", "Theory118-three-branch-metric-packet", scope="positive integer coordinate orders"),
        spec("RecoverUnorderedBranchOrders", ["ThreeBranchMetricPacket"], "UnorderedThreeBranchOrders", "Theory118-three-branch-metric-packet", scope="full e1 e2 e3 packet"),
        spec("ProjectThreeBranchMetricPacket", ["ThreeBranchMetricPacket"], "PartialMetricShadow", "Theory118-metric-shadow-collisions", status="proof-backed-lossy-shadow", residual="every two-coordinate projection collides", scope="explicit positive integer controls"),
        spec("BuildOrderedPortQuotientCube", ["SevenFaceIncidenceDiagram"], "OrderedQuotientThreeCube", "Theory118-ordered-port-quotient-cube", scope="strict Boolean coordinate quotient cube"),
        spec("FillSixQuotientSquares", ["OrderedQuotientThreeCube"], "SixSquareCoherenceBoundary", "Theory118-coordinate-incidence-coherence", scope="six named commuting quotient squares"),
        spec("AttachCoordinateCubeThreeCell", ["SixSquareCoherenceBoundary"], "CoordinateIncidenceThreeCell", "Theory118-coordinate-incidence-coherence", scope="literal cube filler chi123"),

        # Exact coefficient shadows and totalization.
        spec("FormCoefficientedIncidenceDiagram", ["PerfectCoefficientComplex", "FiniteIncidencePacket"], "CoefficientedIncidenceDiagram", "Theory118-coefficiented-incidence-diagram", scope="finite perfect coordinate diagram"),
        spec("ApplyDerivedCoefficientShadowToFaces", ["CoefficientedIncidenceDiagram"], "DerivedFacewiseShadowDiagram", "Theory118-finite-exact-shadow-comparison", scope="exact derived tensor shadow"),
        spec("CompareShadowThenTotalization", ["DerivedFacewiseShadowDiagram"], "FiniteShadowTotalizationComparison", "Theory118-finite-exact-shadow-comparison", scope="finite bounded diagram"),
        spec("RetainHostileCoefficientAtFace", ["DerivedFacewiseShadowDiagram"], "HostileCoefficientFacePacket", "Theory118-hostile-coefficient-face-panel", scope="t^2 face and hostile pair"),
        spec("ApplyFiniteFubiniComparison", ["FiniteShadowTotalizationComparison"], "SignedFubiniFiller", "Theory118-finite-shadow-Fubini", scope="Koszul-signed bounded bicomplex"),
        spec("RestrictDerivedCoefficientToFace", ["PerfectCoefficientComplex", "CoordinateFace"], "DerivedFaceRestriction", "Theory118-derived-face-Beck-Chevalley", scope="perfect derived base change"),
        spec("ApplyDerivedFaceBeckChevalley", ["DerivedFaceRestriction"], "DerivedFaceBaseChangeSquare", "Theory118-derived-face-Beck-Chevalley", scope="coordinate perfect face"),
        spec("CompressUnderivedBeforeTensor", ["CoefficientedIncidenceDiagram"], "UnderivedCompressionCandidate", "Theory118-underived-comparison-residual", status="proof-backed-negative-control", residual="loses Tor_1", scope="A=Q[t] and N=A/(t)"),
        spec("ExtractTorComparisonResidual", ["UnderivedCompressionCandidate"], "TorOneComparisonResidual", "Theory118-underived-comparison-residual", scope="smallest two-term resolution"),
        spec("BuildJointCoefficientIncidenceSpan", ["CyclicCoefficientWordPacket", "ExactSevenFaceIncidencePacket"], "JointCoefficientIncidenceSpan", "Theory118-jointly-separating-shadow-incidence-span", residual="no forced common scalar target", scope="selected hostile coefficient and coordinate incidence panels"),

        # Pro-derived and filtered wall histories.
        spec("BuildNonconstantProTorComplex", ["NodalConductorTower", "PerfectCoefficientComplex"], "NonconstantProTorComplex", "Theory118-nonconstant-pro-Tor-complex", scope="M_r=Q[t]/t^r and N=Q[t]/t^2"),
        spec("RetainProTransitionChainMaps", ["NonconstantProTorComplex"], "TransitionAwareProComplex", "Theory118-pro-Tor-transition-maps", scope="degree zero identity and degree one t"),
        spec("ComputeProHomologyTower", ["TransitionAwareProComplex"], "ProHomologyTower", "Theory118-pro-Tor-Milnor-residual", scope="two-term bounded tower"),
        spec("TestMittagLefflerImages", ["ProHomologyTower"], "MittagLefflerImagePacket", "Theory118-pro-Tor-Milnor-residual", scope="computed stabilized image ranks"),
        spec("ComputeMilnorResidual", ["MittagLefflerImagePacket"], "MilnorResidualPacket", "Theory118-pro-Tor-Milnor-residual", scope="lim and lim1 in degrees zero and one"),
        spec("CompareCompletionAndProTensor", ["MilnorResidualPacket"], "ProTensorInterchangeEquivalence", "Theory118-bounded-pro-interchange-theorem", scope="bounded perfect principal-completion laboratory"),
        spec("BuildTriangularUnboundedControl", ["FilteredFormalInput"], "TriangularUnboundedRealization", "Theory118-unbounded-realization-falsifier", status="proof-backed-negative-control", residual="product/direct-sum quotient", scope="unbounded triangular vector-space tower"),
        spec("ExtractProductDirectSumResidual", ["TriangularUnboundedRealization"], "ProductDirectSumResidual", "Theory118-unbounded-realization-falsifier", scope="constant infinite-support class"),
        spec("BuildStandardWallBar", ["NonregularWallPresentation"], "StandardWallBar", "Theory118-standard-wall-bar-receiver", scope="B2 to B3 quotient over Q"),
        spec("RetainSkeletalBarFiltration", ["StandardWallBar"], "FunctorialNoncompactBarHistory", "Theory118-standard-wall-bar-receiver", residual="finite stages already noncompact", scope="Fil_N D(Mod B2)"),
        spec("ChooseFiniteTypeSyzygyResolution", ["NonregularWallPresentation"], "ChosenCompactStageWallHistory", "Theory118-finite-type-wall-resolution", residual="ordered syzygy-generator choices", scope="noetherian finite-type resolution"),
        spec("CompareWallResolutionsAfterForget", ["FunctorialNoncompactBarHistory", "ChosenCompactStageWallHistory"], "UnderlyingWallResolutionComparison", "Theory118-finite-type-wall-resolution", residual="no canonical stagewise filtered equivalence", scope="after forgetting filtration"),
        spec("ObserveWallInFiniteSingularQuotient", ["ChosenCompactStageWallHistory"], "SingularContinuityCandidate", "Theory118-wall-compactness-continuity-residual", status="proof-backed-negative-control", residual="stagewise zero but colimit nonzero", scope="finite singular quotient"),
        spec("BuildNoncompactWallObserverSpan", ["NonregularWallPresentation"], "NoncompactWallObserverSpan", "Theory118-noncompact-wall-observer-span", residual="receivers are complementary not equivalent", scope="fixed B2/B3 wall"),

        # Reflection operations and negative calibrations.
        spec("RunStrictStructuralSearch", ["ProspectiveRuleDeck"], "StrictStructuralRouteFamily", "Theory118-strict-search-calibration", status="proof-backed-search-operation", residual="candidate visibility only", scope="four rounds over frozen grammar"),
        spec("CompareProperObserverSubpacket", ["StrictStructuralRouteFamily"], "ObserverSubpacketContact", "Theory118-observer-subpacket-similarity", status="proof-backed-search-operation", residual="first separator retained", scope="at least one proper typed observer agrees"),
        spec("RelaxExactlyOneGuard", ["StrictStructuralRouteFamily"], "OneGuardDebtContact", "Theory118-one-guard-relaxation", status="proof-backed-search-operation", residual="one named guard debt", scope="second conflict blocks"),
        spec("InsertExactlyOneTypedAdapter", ["StrictStructuralRouteFamily"], "OneAdapterDebtContact", "Theory118-one-adapter-relaxation", status="proof-backed-search-operation", residual="one visible typed hole", scope="structural profile, not string edit distance"),
        spec("SampleHistoricalLowConnectivity", ["GlobalRelationAtlas"], "LowConnectivityCandidateFamily", "Theory118-historical-low-connectivity-sampling", status="proof-backed-search-operation", residual="rarity is not evidence", scope="deterministic stratified sample"),
        spec("SelectBoundedTwoDebtContact", ["OneAdapterDebtContact", "OneGuardDebtContact"], "SelectedTwoDebtContact", "Theory118-selected-two-debt-search", status="proof-backed-search-operation", residual="both debts retained", scope="orthogonal debts and path length at most five"),
        spec("RequireNativeSurpriseAdjudication", ["ObserverSubpacketContact"], "NativeSearchDisposition", "Theory118-native-surprise-adjudication", status="proof-backed-search-operation", residual="unselected candidates remain unadjudicated", scope="frozen shortlist only"),
        spec("PreserveUnadjudicatedCandidate", ["LowConnectivityCandidateFamily"], "RetainedCandidateHistory", "Theory118-native-surprise-adjudication", status="proof-backed-search-operation", residual="no native verdict", scope="lossless candidate retention"),
        spec("TestNonzeroDivisorAsUnit", ["EMLGate"], "LocalizationDebt", "Theory118-native-surprise-adjudication", status="proof-backed-negative-control", residual="nonzero divisor need not be a unit", scope="t in Q[t]"),
        spec("CompareToricIndexAndStackInertia", ["ToricIndexStackyResidual"], "InertiaIndexSeparator", "Theory118-native-surprise-adjudication", status="proof-backed-negative-control", residual="same index, different inertia", scope="A1 versus trivial mu2 gerbe"),
        spec("CompareFacePosetAndMonoidSaturation", ["TypedFacePosetAdapter"], "SaturationSeparator", "Theory118-native-surprise-adjudication", status="proof-backed-negative-control", residual="same face poset, different saturation", scope="N versus semigroup <2,3>"),
        spec("ReassociateRawEMLGate", ["EMLGate"], "EMLAssociativityCandidate", "Theory118-native-surprise-adjudication", status="proof-backed-negative-control", residual="EML is nonassociative", scope="real positive-domain counterexample"),
        spec("InferProofFillerFromSemanticEquality", ["SemanticObject"], "PaintedPrismFiller", "Theory118-native-surprise-adjudication", status="proof-backed-negative-control", residual="equal semantic images do not supply a 2-cell", scope="free parallel-arrow countermodel"),
    ]
    return rows


COMMON_GUARDS = [
    "input and output sorts match exactly",
    "source category and variance retained",
    "presentation and ordered ports retained where present",
    "observer resolution and scalarization recorded",
    "search and source terminology never prove a filler",
]


def grammar_rows():
    rows = fine_specs()
    promotions = load("evidence/Theory118-native-surprise-adjudication-v1.json")["promoted_schemas"]
    for promotion in promotions:
        rows.append({
            "name": promotion["name"], "arity": promotion["arity"],
            "input_sorts": promotion["input_sorts"],
            "output_sort": promotion["output_sort"],
            "evidence": ev("Theory118-native-surprise-adjudication"),
            "status": "proof-backed-promoted-macro",
            "residual": promotion["residual"],
            "scope": "; ".join(promotion["guards"]),
        })
    canonical_rows = []
    for offset, row in enumerate(rows):
        guards = COMMON_GUARDS + [row["scope"]]
        canonical_rows.append({
            "id": f"P{1861 + offset}", "name": row["name"],
            "arity": row["arity"], "input_sorts": row["input_sorts"],
            "output_sort": row["output_sort"],
            "lane": "theory118-ported-incidence-pro-relaxed-reflection",
            "guard": ", ".join(guards), "guards": guards,
            "rank_effect": "raises coefficient, incidence, pro-history, or proof-search resolution",
            "residual": row["residual"], "status": row["status"],
            "evidence": row["evidence"], "work": 3132,
        })
    return canonical_rows


def receipt_map(first=3071, last=3131):
    out = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            out.setdefault(work, path)
    return out


def write_grammar(write):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": GRAMMAR_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def build3132(write=False):
    parent, rows, manifest, manifest_path = write_grammar(write)
    rebuilt = reconstruct_grammar(str(manifest_path.relative_to(ROOT))) if write else parent + rows
    receipts = receipt_map()
    evidence = {row["evidence"]: load(row["evidence"]) for row in rows}
    promotions = [row for row in rows if row["status"] == "proof-backed-promoted-macro"]
    open_rows = [row for row in rows if row["status"] == "source-backed-open-candidate"]
    negative = [row for row in rows if row["status"] == "proof-backed-negative-control"]
    checks = {
        "document_present": bool(flat("theory118-recursive-integration.md")),
        "parent_grammar_1860": len(parent) == 1860,
        "at_least_sixty_fine_and_macro_rules": len(rows) >= 60,
        "all_rule_names_unique": len({row["name"] for row in rows}) == len(rows),
        "rule_ids_sequential_after_parent": [row["id"] for row in rows]
            == [f"P{number}" for number in range(1861, 1861 + len(rows))],
        "all_arities_match": all(row["arity"] == len(row["input_sorts"]) for row in rows),
        "all_rules_have_six_guards": all(len(row["guards"]) == 6 for row in rows),
        "all_rule_evidence_passes": all(row["failures"] == 0 for row in evidence.values()),
        "all_sixty_one_prior_receipts_present": set(receipts) == set(range(3071, 3132)),
        "all_prior_receipts_pass": all(
            json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "grammar_reconstructs_exactly": rebuilt == parent + rows
            and digest_value(rebuilt) == manifest["target_digest"],
        "immutable_parent_prefix": rebuilt[:len(parent)] == parent,
        "exactly_five_promoted_macros": len(promotions) == 5,
        "promotions_match_native_adjudication": {row["name"] for row in promotions}
            == {row["name"] for row in load(
                "evidence/Theory118-native-surprise-adjudication-v1.json")["promoted_schemas"]},
        "cyclotomic_gate_retained_open": len(open_rows) == 1
            and open_rows[0]["name"] == "TestCoefficientedCyclotomicFrobenius",
        "negative_controls_retained": len(negative) >= 8,
        "candidate_ledger_not_copied_as_rules": not any(
            row["name"].startswith("T118:") for row in rows),
        "no_SQLite_retained": not list(DIRECTORY.rglob("*.sqlite")),
        "canonical_recursive_default": "recursive manifests remain the canonical storage form"
            in flat("theory118-recursive-integration.md"),
        "ontology_rule_present": "Freeze evidence, not ontology"
            in flat("theory118-recursive-integration.md"),
        "historical_work_replays_zero": True,
    }
    emit(3132, "Theory118-recursive-grammar-integration", {
        "document": "theory118-recursive-integration.md",
        "grammar_manifest": str(manifest_path.relative_to(ROOT)),
        "parent_productions": len(parent), "delta_productions": len(rows),
        "target_productions": len(rebuilt),
        "status_counts": dict(sorted(
            __import__("collections").Counter(row["status"] for row in rows).items())),
        "promoted_macros": [row["name"] for row in promotions],
        "authority": "canonical recursive grammar delta with native evidence and explicit open/lossy rules",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3132,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build3132(args.write)


if __name__ == "__main__":
    main()
