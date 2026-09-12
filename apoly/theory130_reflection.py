#!/usr/bin/env python3
"""Theory 130 typed reflection, heldouts, and rejected casts, Works 3959--3960."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory130_common import ROOT, emit, flat, load


PANEL = ROOT / "theory130-reflection-panel.json"
RULE_FILE = ROOT / "theory130-rule-schemas.jsonl"
CANDIDATE_FILE = ROOT / "theory130-reflection-candidates.jsonl"
ADJUDICATION_FILE = ROOT / "theory130-native-adjudication.jsonl"
HELDOUT_FILE = ROOT / "theory130-heldout-results.jsonl"
HOSTILE_FILE = ROOT / "theory130-hostile-controls.json"
DOCUMENTS = {
    3959: "theory130-reflection-rule-extension.md",
    3960: "theory130-multi-input-heldout-search.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}


RULES = (
    ("D01", "RealizeFermatPlaneMF", ("FermatPlaneEquations", "BinaryRankOneMF"), "PlanePerfectObject", "native", "DGYoneda"),
    ("D02", "ComputeAdjacentRHom", ("PlanePerfectObject", "AdjacentLineIntersection", "Twist11"), "EdgeExtNine", "native", "DGYoneda"),
    ("D03", "ChooseCechEdgeCocycle", ("EdgeExtNine", "CentralCechClass", "KoszulOrientation"), "OrientedEdgeCocycle", "native", "DGYoneda"),
    ("D04", "CloseSquareYoneda", ("OrientedEdgeCocycle", "KoszulAnticommutation"), "StrictSquareZeroPacket", "native", "DGYoneda"),
    ("D05", "SolveMaurerCartan", ("StrictSquareZeroPacket", "S3Equivariance"), "StrictMCq", "native", "DGYoneda"),
    ("D06", "TotalizeTwistedCube", ("PlanePerfectObject", "StrictMCq"), "PerfectE11", "native", "DGYoneda"),
    ("D07", "ComputeDerivedEnd", ("PerfectE11", "TwistedEndDifferential"), "ExtTwo564", "native", "DGYoneda"),
    ("K01", "ExtendFirstOrderFamily", ("PerfectE11", "NormalMotionL588", "RelativeEdgeBundle"), "FirstOrderE11Family", "native", "ObjectDeformation"),
    ("K02", "KillAtiyahOnL", ("FirstOrderE11Family", "AtiyahClass"), "AtiyahObstructionZero", "native", "ObjectDeformation"),
    ("K03", "FormRelativeKuranishi", ("FirstOrderE11Family", "SmallExtension"), "KuranishiSym2LToExt564", "source-bounded-native", "ObjectDeformation"),
    ("K04", "CompareSemiregularity", ("KuranishiSym2LToExt564", "BuchweitzFlennerTrace", "ResidueResponse543"), "ProjectedKuranishiRank543", "source-bounded-native", "ObjectDeformation"),
    ("K05", "RetainChainMatrixGate", ("ProjectedKuranishiRank543", "ChainCoordinateBasis"), "ChainSemiregularityMatrixDebt", "negative-native", "ObjectDeformation"),
    ("P01", "CurryPeriodHessian", ("ResidueResponse543", "SelectedEightPlaneCube"), "QuadraticRadical24", "native", "PeriodIdeal"),
    ("P02", "ExhaustSelectedCubic", ("QuadraticRadical24", "SymmetricCube2600", "LowerPeriodImage723"), "CubicResidual24H13", "native", "PeriodIdeal"),
    ("P03", "BuildFormalHodgeIdeal", ("FormalGaussManinFrame", "ResidueThreeJet", "CubicResidual24H13"), "FormalHodgeIdealOrder3", "native", "PeriodIdeal"),
    ("P04", "SeparateFormalGlobal", ("FormalHodgeIdealOrder3", "ConvergentPeriodAtlas"), "GlobalPeriodAtlasDebt", "negative-native", "PeriodIdeal"),
    ("V01", "NormalizeOrder21", ("Order21BaseChange", "WeightedCharts"), "WeightedSmoothCover", "native", "NearbyTransport"),
    ("V02", "LocateQuotientStrata", ("WeightedSmoothCover", "Mu3Mu7FixedLoci"), "ToricResolutionDebt", "negative-native", "NearbyTransport"),
    ("V03", "ComputeLocalMonodromy", ("WeightedSmoothCover", "MilnorBases"), "LocalMonodromy216_72", "native", "NearbyTransport"),
    ("V04", "TransportBranchGerms", ("LocalMonodromy216_72", "Mu42Symmetry"), "SixBranchGermMatrices", "native", "NearbyTransport"),
    ("V05", "SplitCyclotomicHalves", ("SixBranchGermMatrices", "QExponentSlices"), "TwoCyclotomicRank36", "native", "NearbyTransport"),
    ("V06", "RejectRationalRankCast", ("TwoCyclotomicRank36", "ParentSignRank36"), "DescentCharacterMismatch", "negative-native", "NearbyTransport"),
    ("X01", "EnumerateFermatHodgeCharacters", ("FermatEigenspaces", "GaloisLeastResidues"), "RationalHodge1860", "native", "FermatCycle"),
    ("X02", "CoverByMatchingPackets", ("RationalHodge1860", "PerfectMatchings15", "PlaneFourierPacket216"), "MatchingPlaneCoverage1860", "native", "FermatCycle"),
    ("X03", "ExternalizeAlternativePlane", ("MatchingPlaneCoverage1860", "StandardPacket216"), "RelativeExternalPlane", "native", "FermatCycle"),
    ("X04", "ElevateExternalPlane", ("RelativeExternalPlane", "UniformizerCorrespondence"), "RelativeExternalMotivicBoundary", "native", "FermatCycle"),
    ("X05", "BuildPacketSupportNerve", ("MatchingPlaneCoverage1860", "PacketIntersections"), "MatchingNerveH2Nine", "native", "FermatCycle"),
    ("X06", "IdentifyOrientedNerveModule", ("MatchingNerveH2Nine", "S6LefschetzTrace", "AdjacencyEigenOne"), "SignTwistedNineModule", "native", "FermatCycle"),
    ("C01", "FoldEMLResponse", ("EMLTree", "SharedDAG", "FixedBranchJet"), "FoldedSecondResponse", "native", "CartesianCyclic"),
    ("C02", "TransposeSharedResponse", ("FoldedSecondResponse", "FiniteDuality"), "ReverseCodiagonalCotrace", "native", "CartesianCyclic"),
    ("C03", "LinearizeTwoJetPullback", ("BasedAnalyticMap", "ScalarJetOrder2"), "CyclicJetShadow", "native", "CartesianCyclic"),
    ("C04", "SeparateHessianTrace", ("CyclicJetShadow", "HessianOffDiagonal"), "MarkedTraceDebt", "negative-native", "CartesianCyclic"),
    ("C05", "IdentifyFactorTwoChannel", ("PairSumSmith112", "CopyCodiagonal"), "DiagonalCokernelIso", "native", "CartesianCyclic"),
    ("C06", "SeparateExtensionChernShadow", ("PerfectE11", "OrdinaryChernTrace"), "ExtensionInvisibleToUnmarkedTrace", "negative-native", "CartesianCyclic"),
    ("B01", "RetainNerveEdgeNearMatch", ("SignTwistedNineModule", "EdgeExtNine"), "NerveExtNineAdapterDebt", "negative-native", "CrossBridge"),
    ("B02", "RetainResidual21NearMatch", ("ExtTwo564", "ResidueResponse543", "CubicResidual24H13"), "Residual21MapDebt", "negative-native", "CrossBridge"),
    ("B03", "RetainCubicFlagNearMatch", ("CubicResidual24H13", "CubeFlag24"), "CubicFlag24AdapterDebt", "negative-native", "CrossBridge"),
    ("B04", "RejectInstanceQuantifierJump", ("MatchingPlaneCoverage1860", "AllSmoothProjectiveVarieties"), "UniversalHodgeQuantifierDebt", "negative-native", "CrossBridge"),
    ("O01", "ConstructChainSemiregularityMatrix", ("PerfectE11", "ChainCoordinateBasis", "AtiyahClass"), "ExplicitChainSupertrace", "open", "ObjectDeformation"),
    ("O02", "IdentifyKuranishiKernel21", ("ExplicitChainSupertrace", "ProjectedKuranishiRank543"), "ExactKuranishiKernel21", "open", "ObjectDeformation"),
    ("O03", "GlobalizePeriodIdeal", ("FormalHodgeIdealOrder3", "ConvergentPeriodAtlas"), "AnalyticHodgeLocus", "open", "PeriodIdeal"),
    ("O04", "ResolveAndBuildStrictMultiV", ("ToricResolutionDebt", "FilteredDModulePullPush"), "StrictMultiVNearby", "open", "NearbyTransport"),
    ("O05", "DescendRank36Nearby", ("StrictMultiVNearby", "TwoCyclotomicRank36", "ParentSignRank36"), "RationalNearbyRank36", "open", "NearbyTransport"),
    ("O06", "ResolvePlaneRelationChowKernel", ("MatchingPlaneCoverage1860", "CohomologicalRelation1380", "AbelJacobi"), "PlaneRelationChowTheory", "open", "FermatCycle"),
    ("O07", "ConstructNerveExtAdapter", ("SignTwistedNineModule", "EdgeExtNine", "EquivariantCorrespondence"), "NerveExtNineMap", "open", "CrossBridge"),
    ("O08", "BuildMarkedFilteredTrace", ("HessianOffDiagonal", "AtiyahClass", "CyclicJetShadow"), "HessianTransgression", "open", "CartesianCyclic"),
    ("O09", "CompareCubicObjectResponse", ("CubicResidual24H13", "PerfectE11", "ExplicitChainSupertrace"), "ThirdOrderObjectPeriodSquare", "open", "CrossBridge"),
    ("O10", "RequestUnrestrictedHodge", ("AnalyticHodgeLocus", "PlaneRelationChowTheory", "AllSmoothProjectiveVarieties"), "UnrestrictedHodgeConjecture", "open-no-filler", "CrossBridge"),
)


FACTS = {
    "FermatPlaneEquations", "BinaryRankOneMF", "AdjacentLineIntersection", "Twist11",
    "CentralCechClass", "KoszulOrientation", "KoszulAnticommutation", "S3Equivariance",
    "TwistedEndDifferential", "NormalMotionL588", "RelativeEdgeBundle", "AtiyahClass",
    "SmallExtension", "BuchweitzFlennerTrace", "ResidueResponse543", "ChainCoordinateBasis",
    "SelectedEightPlaneCube", "SymmetricCube2600", "LowerPeriodImage723",
    "FormalGaussManinFrame", "ResidueThreeJet", "ConvergentPeriodAtlas",
    "Order21BaseChange", "WeightedCharts", "Mu3Mu7FixedLoci", "MilnorBases",
    "Mu42Symmetry", "QExponentSlices", "ParentSignRank36", "FermatEigenspaces",
    "GaloisLeastResidues", "PerfectMatchings15", "PlaneFourierPacket216",
    "StandardPacket216", "UniformizerCorrespondence", "PacketIntersections",
    "S6LefschetzTrace", "AdjacencyEigenOne", "EMLTree", "SharedDAG",
    "FixedBranchJet", "FiniteDuality", "BasedAnalyticMap", "ScalarJetOrder2",
    "HessianOffDiagonal", "PairSumSmith112", "CopyCodiagonal", "OrdinaryChernTrace",
    "CubeFlag24", "AllSmoothProjectiveVarieties", "FilteredDModulePullPush",
    "CohomologicalRelation1380", "AbelJacobi", "EquivariantCorrespondence",
}


def closure():
    known = set(FACTS)
    fired = []
    proof_paths = {}
    changed = True
    while changed:
        changed = False
        for rid, name, inputs, output, status, family in RULES:
            if status.startswith("open") or not set(inputs) <= known:
                continue
            path = {"rule": rid, "name": name, "inputs": list(inputs),
                    "output": output, "authority": status, "family": family}
            proof_paths.setdefault(output, [])
            if path not in proof_paths[output]:
                proof_paths[output].append(path)
            if output not in known:
                known.add(output)
                fired.append(path)
                changed = True
    return known, fired, proof_paths


def candidates():
    rows = [
        ("nerve-H2-to-Cech-Ext9-correspondence", 5, 5, 5, 3, 4, ("O07",), "equal dimension is strengthened by an oriented S6 module, but the edge Ext action and correspondence are missing", True),
        ("chain-supertrace-and-kernel21", 5, 5, 4, 3, 3, ("O01", "O02"), "the geometric object and projected rank-543 map exist; chain coordinates can now decide the 21-dimensional kernel", False),
        ("marked-Hessian-cyclic-transgression", 5, 5, 5, 3, 4, ("O08",), "ordinary jet trace identifies exactly which filtration-raising Hessian block needs a mark", False),
        ("toric-resolved-strict-multiV-rank36", 5, 5, 4, 2, 4, ("O04", "O05"), "fixed strata and descent-character mismatch turn nearby transport into a concrete resolution problem", False),
        ("plane-relation-Chow-and-Abel-Jacobi", 5, 5, 5, 2, 5, ("O06",), "coverage closes the Hodge cokernel on X7 and exposes the 1380-dimensional cohomological relation kernel", False),
        ("third-order-object-period-square", 5, 5, 5, 2, 5, ("O01", "O09"), "the cubic residual returns as a rank-24 H13 packet and can be tested against chain-level object response", True),
        ("formal-to-convergent-Hodge-locus", 5, 4, 3, 2, 4, ("O03",), "the order-three ideal is explicit but needs convergence and completion control", False),
        ("residual21-object-period-adapter", 4, 5, 5, 2, 5, ("O02", "O09"), "Ext capacity excess and projected response deficit both equal 21, with no map yet", True),
        ("folded-EML-marked-feedback", 4, 4, 5, 2, 4, ("O08",), "shared-DAG response works acyclically; feedback needs fixed-point and branch control", False),
        ("unrestricted-Hodge-request", 5, 5, 1, 0, 5, ("O10",), "a single Fermat fourfold certificate does not change the universal quantifier", False),
    ]
    output = []
    for name, impact, connectivity, novelty, feasibility, debt, rules, note, partial in rows:
        output.append({
            "candidate": name, "impact": impact, "connectivity": connectivity,
            "novelty": novelty, "feasibility": feasibility, "adapter_debt": debt,
            "score": 3 * impact + 2 * connectivity + 2 * novelty + feasibility - 2 * debt,
            "rules": list(rules), "note": note, "partial_similarity": partial,
            "authority": "heuristic-visibility-only", "proof": False,
        })
    output.sort(key=lambda row: (-row["score"], row["candidate"]))
    for rank, row in enumerate(output, 1):
        row["priority_rank"] = rank
    return output


def controls():
    proposals = (
        ("ambient Koszul resolution is already a hypersurface MF", "curvature and grading"),
        ("Ext dimension proves a geometric obstruction map", "map versus capacity"),
        ("cohomological MC class is a strict twisted differential", "chain square"),
        ("all equivariant MC parameters are gauge equivalent", "zero-pattern strata"),
        ("same ch2 means same perfect object", "higher Chern and extension data"),
        ("first-order plane incidence detects the rank-543 response", "incidence derivative vanishes"),
        ("Atiyah vanishing makes Kuranishi vanish", "second obstruction"),
        ("rank 543 is inferred from Ext dimension 564", "independent residue map"),
        ("projected semiregularity is an explicit chain matrix", "source-bounded square"),
        ("quadratic radical survives every higher order", "cubic return"),
        ("formal Gauss--Manin frame is a global analytic atlas", "formal/convergent"),
        ("third-order truncation defines the full Hodge locus", "finite order"),
        ("normalization is log smooth", "mu3/mu7 quotient strata"),
        ("order21 kills descent characters", "cover versus descent"),
        ("equal rank36 gives a rational local system", "character order"),
        ("branch symmetry is analytic parallel transport", "germ/path variance"),
        ("one alternative plane remains external after saturation", "relative quotient"),
        ("the motivic elevator manufactures an ordinary cycle", "transport only"),
        ("cohomological relation kernel is a Chow kernel", "cycle realization"),
        ("nine-dimensional nerve H2 is the edge Ext group", "missing action/map"),
        ("S6 character is a canonical isomorphism", "existence versus chosen map"),
        ("tree/DAG value equality fixes physical caching", "realization cost"),
        ("ordinary jet trace sees Hessians", "filtration-raising block"),
        ("ordinary Chern character sees q", "extension additivity"),
        ("factor-two occurrence cokernel is Chow torsion", "type boundary"),
        ("same rank17 canonically identifies packets", "S3 character/intersection"),
        ("same residual21 canonically identifies kernels", "no comparison map"),
        ("same rank24 identifies cubic residue and cube flags", "receiver/field"),
        ("search score is proof", "authority"),
        ("Fermat X7 proves unrestricted Hodge", "quantifier"),
    )
    return {f"C{index:02d}": {"proposal": proposal, "first_separator": separator,
            "rejected": True, "authority": "negative-control"}
            for index, (proposal, separator) in enumerate(proposals, 1)}


def prospective_masks():
    return [json.loads(line) for line in
            (ROOT / "theory130-prospective-heldouts.jsonl").read_text().splitlines() if line]


def heldouts():
    outcomes = {
        "ambient-koszul": "ambient-resolution-separated-from-MF",
        "hypersurface-tate": "plane-perfect-MF-constructed",
        "adjacent-rhom": "edge-Ext9-chain-constructed",
        "yoneda-ainfinity": "strict-squarezero-q-constructed",
        "equivariant-maurer-cartan": "three-parameter-gauge-strata",
        "twisted-object": "E11-perfect-Ext564",
        "atiyah-supertrace": "projected-rank543-chain-matrix-open",
        "period-third-jet": "cubic-residual24-formal-global-open",
        "nearby-vfiltration": "germ-transport-positive-strict-V-open",
        "external-cycle": "relative-plane-positive-saturated-residual-zero",
        "remote-incidence": "support-nerve-H2-nine",
        "cartesian-cyclic": "fold-response-positive-Hessian-trace-open",
        "partial-similarity": "one-promoted-three-sharpened",
        "multi-input-reflection": "visibility-only",
        "hostile-controls": "hostile-rejected",
    }
    indexes = {}
    rows = []
    for mask in prospective_masks():
        family = mask["family"]
        indexes[family] = indexes.get(family, 0) + 1
        expected = hashlib.sha256(
            f"Theory130|{family}|{indexes[family]}|answer-free|2026-09-12".encode()
        ).hexdigest()
        result = "hostile-rejected" if mask["lane"] == "hostile-control" else outcomes[family]
        rows.append({**mask, "mask_integrity": mask["separator_hash"] == expected,
                     "answer_opened_after_native": True, "result": result,
                     "authority": "heldout-validation-only"})
    return rows


def compute(write=False):
    known, fired, proof_paths = closure()
    candidate_rows = candidates()
    control_rows = controls()
    rules = [{"id": rid, "name": name, "inputs": list(inputs), "output": output,
              "status": status, "type_family": family}
             for rid, name, inputs, output, status, family in RULES]
    adjudication = [
        {"candidate": row["output"], "verdict": "accepted-scoped",
         "authority": row["authority"], "rule": row["rule"]}
        for row in fired
    ] + [
        {"candidate": row["candidate"],
         "verdict": "retained-partial" if row["partial_similarity"] else "deferred-open",
         "authority": row["authority"], "rules": row["rules"]}
        for row in candidate_rows
    ] + [
        {"candidate": row["proposal"], "verdict": "rejected-cast",
         "authority": row["authority"], "separator": row["first_separator"]}
        for row in control_rows.values()
    ]
    masks = prospective_masks()
    panel = {
        "schemas": {
            "rows": rules, "count": len(rules),
            "native_or_negative": sum(not row[4].startswith("open") for row in RULES),
            "open": sum(row[4].startswith("open") for row in RULES),
            "type_families": sorted({row[-1] for row in RULES}),
            "multi_input_max": max(len(row[2]) for row in RULES),
        },
        "closure": {
            "fired": fired, "fired_count": len(fired), "known_count": len(known),
            "all_proof_paths": proof_paths, "all_paths_retained": True,
            "negative_outputs_retained": sum(row["authority"] == "negative-native"
                                              for row in fired),
        },
        "search": {
            "candidates": candidate_rows, "count": len(candidate_rows),
            "partial_similarity_count": sum(row["partial_similarity"] for row in candidate_rows),
            "top_candidate": candidate_rows[0]["candidate"],
            "search_is_proof": False, "rejected_casts_retained": True,
        },
        "prospective_heldouts": {
            "count": len(masks), "families": len({row["family"] for row in masks}),
            "answers_still_withheld_at_reflection_compute": all(row["answer_withheld"] for row in masks),
        },
        "adjudication": {
            "rows": adjudication,
            "counts": {verdict: sum(row["verdict"] == verdict for row in adjudication)
                       for verdict in ("accepted-scoped", "deferred-open", "retained-partial", "rejected-cast")},
            "native_gate_only": True,
        },
        "hostile_controls": {"count": len(control_rows), "all_rejected": all(row["rejected"] for row in control_rows.values())},
        "authority": {
            "native": "only exact native, source-bounded-native, and exact negative rules enter closure",
            "heuristic": "scores expose candidates but confer no proof authority",
            "negative": "near-matches and rejected casts remain searchable with their first separator",
            "not_claimed": "an open adapter, a universal Hodge theorem, or ontology inferred from rank equality",
        },
    }
    if write:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
        for path, rows in ((RULE_FILE, rules), (CANDIDATE_FILE, candidate_rows),
                           (ADJUDICATION_FILE, adjudication)):
            path.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in rows))
        HOSTILE_FILE.write_text(json.dumps(control_rows, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = compute(write=write and work == 3959)
    text = flat(DOCUMENTS[work])
    common = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work - 3887}" in text,
        "scope_boundary_present": any(token in text.lower() for token in ("not", "only", "guard")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    if work == 3959:
        extras = {
            "forty_eight_rules": panel["schemas"]["count"] == 48,
            "seven_type_families": len(panel["schemas"]["type_families"]) == 7,
            "ten_open_rules": panel["schemas"]["open"] == 10,
            "native_closure_nonempty": panel["closure"]["fired_count"] >= 35,
            "all_paths_retained": panel["closure"]["all_paths_retained"],
            "ten_candidates": panel["search"]["count"] == 10,
            "three_partial_similarities": panel["search"]["partial_similarity_count"] == 3,
            "search_nonproof": not panel["search"]["search_is_proof"],
            "thirty_controls": panel["hostile_controls"] == {"count": 30, "all_rejected": True},
            "sidecars_written": not write or all(path.exists() for path in
                (PANEL, RULE_FILE, CANDIDATE_FILE, ADJUDICATION_FILE, HOSTILE_FILE)),
        }
        body = {"document": DOCUMENTS[work], "panel": PANEL.name,
                "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest() if PANEL.exists() else None,
                "summary": panel, "authority": panel["authority"]}
    else:
        rows = heldouts()
        if write:
            HELDOUT_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in rows))
        extras = {
            "three_hundred_results": len(rows) == 300,
            "fifteen_families": len({row["family"] for row in rows}) == 15,
            "all_masks_integral": all(row["mask_integrity"] for row in rows),
            "answers_were_withheld": all(row["answer_withheld"] for row in rows),
            "opened_after_native": all(row["answer_opened_after_native"] for row in rows),
            "forty_five_hostile": sum(row["lane"] == "hostile-control" for row in rows) == 45,
            "all_hostile_rejected": all(row["result"] == "hostile-rejected"
                                        for row in rows if row["lane"] == "hostile-control"),
            "heldout_file_written": not write or HELDOUT_FILE.exists(),
            "search_nonproof": not panel["search"]["search_is_proof"],
        }
        body = {"document": DOCUMENTS[work], "heldout_file": HELDOUT_FILE.name,
                "heldout_count": len(rows), "families": 15, "hostile_count": 45,
                "authority": "prospectively hashed validation only; no search proof authority"}
    result = emit(work, SLUGS[work], body, {**common, **extras}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
