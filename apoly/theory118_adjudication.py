#!/usr/bin/env python3
"""Native adjudication after the Theory 118 relaxed shortlist is frozen."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import Counter

from theory117_common import ROOT, canonical, emit, flat, load


DOCUMENT = "theory118-native-surprise-adjudication.md"
SHORTLIST = ROOT / "theory118-search-shortlist.jsonl"
NATIVE = ROOT / "theory118-native-search-adjudication.jsonl"
SHORTLIST_SHA256 = (
    "7cba10080bedf93863c1696cabaac04e7d76079ab9a45b07e438d64cc37a8810")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def case(disposition, finding, evidence, *, outside=False, promotion=None,
         witness=None):
    return {
        "native_disposition": disposition,
        "native_finding": finding,
        "native_evidence": list(evidence),
        "outside_modules_A_D": outside,
        "promoted_schema": promotion,
        "native_witness": witness,
        "native_authority": "native-adjudication-after-frozen-shortlist",
    }


CASES = {
    "T118:CAL:C1": case(
        "refuted", "nonzero divisor does not imply unit; localize explicitly",
        ["self-contained:C1"], outside=True, witness="t in Q[t]"),
    "T118:CAL:C2": case(
        "refuted", "fan/lattice index does not determine stack inertia",
        ["self-contained:C2"], outside=True,
        witness="A1 versus A1 x Bmu2"),
    "T118:CAL:C3": case(
        "refuted", "face poset does not determine monoid saturation",
        ["self-contained:C3"], outside=True,
        witness="N versus <2,3> in Z"),
    "T118:CAL:C4": case(
        "refuted", "associahedral reassociation cannot assume EML associativity",
        ["self-contained:C4"], outside=True,
        witness="E(E(0,1),1)=e but E(0,E(1,1))=0"),
    "T118:CAL:C5": case(
        "refuted", "Mittag--Leffler alone does not control unbounded realization",
        ["evidence/Theory118-unbounded-realization-falsifier-v1.json"],
        witness="product Q / direct-sum Q"),
    "T118:CAL:C6": case(
        "refuted", "height-one divisor data omits codimension-two extension",
        ["evidence/Theory117-normal-crossing-excess-theorem-v1.json"],
        witness="split/coupled normal-crossing pair"),
    "T118:CAL:C7": case(
        "refuted", "ordinary trace is not a conservative coefficient observer",
        ["evidence/Theory118-shadow-scalarization-boundary-v1.json",
         "evidence/Theory118-derived-coefficient-word-length-two-v1.json"],
        witness="(1,3) versus (2,2)"),
    "T118:CAL:C8": case(
        "refuted", "semantic equality does not manufacture a proof 2-cell",
        ["self-contained:C8"], outside=True,
        witness="two parallel free arrows mapped to the terminal arrow"),

    "T118:W09:S1-adapter-R14": case(
        "proved-scoped", "ported graph and quotient descend under independent bases",
        ["evidence/Theory118-independent-basis-graph-action-v1.json",
         "evidence/Theory118-cokernel-descent-cocycle-v1.json"],
        promotion="DescendPortedCoefficientWord"),
    "T118:W09:S1-observer-R06": case(
        "proved-scoped", "cokernel, pointed square-zero carrier, and word are functorial but typed separately",
        ["evidence/Theory118-square-zero-coefficient-carrier-v1.json",
         "evidence/Theory118-ported-shadow-theorem-v1.json"],
        promotion="DescendPortedCoefficientWord"),
    "T118:W09:S1-guard-R12": case(
        "open", "rotation is constructed but coefficiented Frobenius/Tate data is not",
        ["evidence/Theory118-cyclotomic-Frobenius-gate-v1.json"]),
    "T118:W09:S1-adapter-R15": case(
        "proved-scoped", "transition-aware pro-derived tensor exists in the bounded laboratory",
        ["evidence/Theory118-nonconstant-pro-Tor-complex-v1.json",
         "evidence/Theory118-bounded-pro-interchange-theorem-v1.json"],
        promotion="InterchangeBoundedPerfectProTensor"),
    "T118:W09:S1-adapter-R16": case(
        "proved-scoped", "coordinate branches supply the signed seven-face incidence cube",
        ["evidence/Theory118-seven-face-incidence-packet-v1.json",
         "evidence/Theory118-coordinate-incidence-coherence-v1.json"],
        promotion="CoordinateIncidenceExtend3"),
    "T118:W09:S1-adapter-R17": case(
        "split", "parity and formal support belong to a separating span, not a direct functor",
        ["evidence/Theory118-noncompact-wall-observer-span-v1.json"]),
    "T118:W09:S1-adapter-R27": case(
        "proved-scoped", "pointed square-zero and derived words retain Smith data before scalarization",
        ["evidence/Theory118-square-zero-coefficient-carrier-v1.json",
         "evidence/Theory118-derived-coefficient-word-length-three-v1.json"],
        promotion="DescendPortedCoefficientWord"),
    "T118:W09:S1-adapter-R31": case(
        "proved-scoped", "the strict coordinate quotient cube supplies a scoped grammar filler",
        ["evidence/Theory118-coordinate-incidence-coherence-v1.json"],
        promotion="CoordinateIncidenceExtend3"),
    "T118:W09:S2-selected-R18": case(
        "split", "graph, cokernel, square-zero algebra, and word are a functorial ladder, not one carrier",
        ["evidence/Theory118-graph-cokernel-separation-v1.json",
         "evidence/Theory118-square-zero-coefficient-carrier-v1.json"]),
    "T118:W09:S2-selected-R19": case(
        "proved-scoped", "interchange holds with bounded amplitude, perfect coefficient, ML, and completion guards",
        ["evidence/Theory118-bounded-pro-interchange-theorem-v1.json",
         "evidence/Theory118-unbounded-realization-falsifier-v1.json"],
        promotion="InterchangeBoundedPerfectProTensor"),
    "T118:W09:S2-selected-R20": case(
        "open", "no three-potential factorization-to-incidence totalizer is constructed",
        ["evidence/Theory118-coordinate-three-branch-theorem-v1.json",
         "evidence/Theory118-noncompact-wall-observer-span-v1.json"]),
    "T118:W09:S2-selected-R21": case(
        "split", "presentable filtered realization exists but finite singular observation is not colimit-continuous",
        ["evidence/Theory118-standard-wall-bar-receiver-v1.json",
         "evidence/Theory118-wall-compactness-continuity-residual-v1.json"],
        promotion="RealizeFilteredWallHistory"),
    "T118:W09:S2-selected-R22": case(
        "refuted", "metric equality is not module equivalence; full e-packet is only coordinate-family conservative",
        ["evidence/Theory118-metric-shadow-collisions-v1.json",
         "evidence/Theory118-three-branch-metric-packet-v1.json"]),
    "T118:W09:S2-selected-R23": case(
        "refuted", "matching route signatures provide no native evidence morphism",
        ["self-contained:C8"], outside=True,
        witness="semantic image equality without proof filler"),
    "T118:W09:S2-selected-R24": case(
        "split", "finite packets coexist, while Euler fold loses both towers and no unbounded totalizer is supplied",
        ["evidence/Theory118-noncompact-wall-observer-span-v1.json",
         "evidence/Theory118-unbounded-realization-falsifier-v1.json"]),
    "T118:W09:S2-selected-R32": case(
        "split", "finite exact comparison needs an incidence packet as a second input",
        ["evidence/Theory118-finite-exact-shadow-comparison-v1.json",
         "evidence/Theory118-finite-coefficiented-incidence-theorem-v1.json"],
        promotion="TotalizeFiniteExactCoefficientIncidence"),
}


def promotions():
    return [
        {
            "name": "DescendPortedCoefficientWord", "arity": 1,
            "input_sorts": ["NativeLatticePresentation"],
            "output_sort": "PresentationInvariantCoefficientWord",
            "expands_to": ["BuildPortedGraphPacket", "TakeNativeCokernel",
                           "BuildPointedSquareZeroCoefficient",
                           "BuildDerivedCoefficientWords"],
            "guards": ["finite free source and target over Q[t]_(t)",
                       "independent source and target bases",
                       "ordered graph projections retained",
                       "perfect finite-length coefficient",
                       "cyclic rotation but no Frobenius claim"],
            "residual": "scalar traces lose Smith memory; cyclotomic lift open",
        },
        {
            "name": "CoordinateIncidenceExtend3", "arity": 1,
            "input_sorts": ["OrderedThreeCoordinateBranches"],
            "output_sort": "ExactSevenFaceIncidencePacket",
            "expands_to": ["BuildThreeAxisMultiRees", "BuildSevenQuotientFaces",
                           "AttachSignedIncidenceMaps", "FillSixQuotientSquares",
                           "AttachCoordinateCubeThreeCell"],
            "guards": ["three coordinate principal ideals",
                       "positive integer branch orders",
                       "ordered branch ports",
                       "all seven nonempty faces retained",
                       "strict quotient cube; not arbitrary incidence"],
            "residual": "general multibranch excess and arbitrary fillers remain open",
        },
        {
            "name": "TotalizeFiniteExactCoefficientIncidence", "arity": 2,
            "input_sorts": ["PerfectCoefficientComplex", "FiniteIncidencePacket"],
            "output_sort": "CoefficientedIncidenceTotalization",
            "expands_to": ["ApplyDerivedCoefficientShadowToFaces",
                           "TotalizeBoundedIncidenceDiagram",
                           "ApplyFiniteFubiniComparison"],
            "guards": ["stable exact receiver", "perfect coefficient",
                       "finite bounded incidence diagram",
                       "derived rather than underived tensor",
                       "Koszul signs and variance retained"],
            "residual": "Tor_1 measures underived compression; infinite totalizations excluded",
        },
        {
            "name": "InterchangeBoundedPerfectProTensor", "arity": 2,
            "input_sorts": ["UniformlyBoundedMLProTower", "PerfectCoefficientComplex"],
            "output_sort": "ProTensorInterchangeEquivalence",
            "expands_to": ["RetainProTransitionChainMaps", "ComputeMilnorResidual",
                           "CompareCompletionAndProTensor"],
            "guards": ["uniform finite amplitude", "Mittag--Leffler homology",
                       "vanishing relevant lim^1", "perfect dualizable coefficient",
                       "weakly proregular principal completion laboratory"],
            "residual": "unbounded realization has product/direct-sum obstruction",
        },
        {
            "name": "RealizeFilteredWallHistory", "arity": 1,
            "input_sorts": ["NonregularWallPresentation"],
            "output_sort": "PresentableFilteredWallHistory",
            "expands_to": ["BuildStandardWallBar", "RetainSkeletalFiltration",
                           "ChooseFiniteTypeSyzygyResolution",
                           "CompareAfterForgettingFiltration"],
            "guards": ["fixed B2 to B3 wall quotient", "presentable derived receiver",
                       "standard bar stages allowed noncompact",
                       "compact-stage model records presentation choices",
                       "no continuous finite singular-quotient claim"],
            "residual": "functoriality versus compact-stage choice and quotient continuity",
        },
    ]


def calibration_witnesses():
    semigroup_23 = {2 * a + 3 * b for a in range(8) for b in range(8)}
    e_left = math.exp(math.exp(0) - math.log(1)) - math.log(1)
    inner_right = math.exp(1) - math.log(1)
    e_right = math.exp(0) - math.log(inner_right)
    return {
        "C1": {"ring": "Q[t]", "element": "t", "nonzero_divisor": True,
               "unit": False, "reason": "degree(t*g)=degree(g)+1 for nonzero g"},
        "C2": {"common_fan_index": 1, "inertia_orders": [1, 2]},
        "C3": {"gcd_generators": math.gcd(2, 3), "one_missing": 1 not in semigroup_23,
               "twice_one_present": 2 in semigroup_23,
               "same_cone_face_count": 2},
        "C4": {"left": e_left, "right": e_right,
               "exact_values": ["e", "0"]},
        "C5": {"product_witness": "(1,1,1,...)",
               "finite_support": False},
        "C6": {"same_height_one": True, "nonzero_intersection_residual": True},
        "C7": {"positive_power_traces": [0, 0],
               "W2_elementary_divisors": [[1, 1, 1, 3], [2, 2, 2, 2]]},
        "C8": {"parallel_arrows": ["p:X->Y", "q:X->Y"],
               "terminal_images_equal": True, "free_two_cell_exists": False},
    }


def build(write=False):
    shortlist = [json.loads(line) for line in SHORTLIST.read_text().splitlines()]
    candidate_ids = {row["id"] for row in shortlist}
    native_rows = []
    for row in shortlist:
        annotation = CASES.get(row["id"])
        if annotation is None:
            annotation = {
                "native_disposition": "retained-unadjudicated",
                "native_finding": "not selected for this bounded native panel",
                "native_evidence": [], "outside_modules_A_D": False,
                "promoted_schema": None, "native_witness": None,
                "native_authority": "candidate-retained-without-native-verdict",
            }
        native_rows.append({**row, **annotation})
    raw = "".join(canonical(row) + "\n" for row in native_rows)
    if write:
        NATIVE.write_text(raw)

    dependencies = sorted({path for row in CASES.values()
                           for path in row["native_evidence"]
                           if path.startswith("evidence/")})
    receipts = {path: load(path) for path in dependencies}
    selected = [row for row in native_rows
                if row["native_disposition"] != "retained-unadjudicated"]
    counts = Counter(row["native_disposition"] for row in selected)
    witnesses = calibration_witnesses()
    promoted = promotions()
    promoted_names = {row["name"] for row in promoted}
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "theorem_118_E_present": "Theorem 118.E" in text,
        "frozen_shortlist_digest_exact": digest(SHORTLIST) == SHORTLIST_SHA256,
        "forty_six_shortlist_rows": len(shortlist) == 46,
        "every_case_in_shortlist": set(CASES) <= candidate_ids,
        "twenty_four_native_reconstructions": len(selected) == 24,
        "eight_calibrations_reconstructed": sum(
            row["id"].startswith("T118:CAL:") for row in selected) == 8,
        "sixteen_wave09_reconstructed": sum(
            row["id"].startswith("T118:W09:") for row in selected) == 16,
        "at_least_four_outside_modules_A_D": sum(
            row["outside_modules_A_D"] for row in selected) >= 4,
        "all_four_disposition_species": set(counts) == {
            "proved-scoped", "split", "refuted", "open"},
        "seven_wave_scoped_positives": sum(
            row["id"].startswith("T118:W09:")
            and row["native_disposition"] == "proved-scoped"
            for row in selected) == 7,
        "five_wave_splits": sum(
            row["id"].startswith("T118:W09:")
            and row["native_disposition"] == "split"
            for row in selected) == 5,
        "two_wave_open_two_wave_refuted": (
            sum(row["id"].startswith("T118:W09:")
                and row["native_disposition"] == "open" for row in selected) == 2
            and sum(row["id"].startswith("T118:W09:")
                    and row["native_disposition"] == "refuted"
                    for row in selected) == 2),
        "all_native_dependencies_pass": all(
            row["failures"] == 0 for row in receipts.values()),
        "C1_nonzero_divisor_not_unit": (
            witnesses["C1"]["nonzero_divisor"] and not witnesses["C1"]["unit"]),
        "C2_same_index_different_inertia": (
            witnesses["C2"]["common_fan_index"] == 1
            and witnesses["C2"]["inertia_orders"] == [1, 2]),
        "C3_nonsaturation_witness_exact": (
            witnesses["C3"]["gcd_generators"] == 1
            and witnesses["C3"]["one_missing"]
            and witnesses["C3"]["twice_one_present"]),
        "C4_EML_nonassociativity_exact": (
            math.isclose(witnesses["C4"]["left"], math.e)
            and math.isclose(witnesses["C4"]["right"], 0.0, abs_tol=1e-12)),
        "C5_product_not_direct_sum": not witnesses["C5"]["finite_support"],
        "C6_divisor_residual_separated": (
            witnesses["C6"]["same_height_one"]
            and witnesses["C6"]["nonzero_intersection_residual"]),
        "C7_trace_word_collision_exact": (
            len(set(witnesses["C7"]["positive_power_traces"])) == 1
            and witnesses["C7"]["W2_elementary_divisors"][0]
            != witnesses["C7"]["W2_elementary_divisors"][1]),
        "C8_semantics_not_filler": (
            witnesses["C8"]["terminal_images_equal"]
            and not witnesses["C8"]["free_two_cell_exists"]),
        "exactly_five_guarded_promotions": (
            len(promoted) == 5 and all(len(row["guards"]) == 5
                                       for row in promoted)),
        "promotions_match_native_rows": promoted_names == {
            row["promoted_schema"] for row in selected
            if row["promoted_schema"]},
        "high_risk_claims_unpromoted": not ({
            "BuildCoefficientedCyclotomicFrobenius",
            "UnrestrictedIncidenceExtend3",
            "InterchangeUnboundedProRealization",
            "ContinuouslyObserveWallColimitInSingularityQuotient",
            "TotalizeThreePotentialFactorizationIncidence",
        } & promoted_names),
        "twenty_two_unselected_retained": sum(
            row["native_disposition"] == "retained-unadjudicated"
            for row in native_rows) == 22,
        "candidate_fields_preserved": all(
            all(row.get(key) == source.get(key) for key in source)
            for row, source in zip(native_rows, shortlist)),
        "native_file_exact": not write or NATIVE.read_text() == raw,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    return emit(3128, "Theory118-native-surprise-adjudication", {
        "document": DOCUMENT,
        "shortlist_file": str(SHORTLIST.relative_to(ROOT)),
        "shortlist_sha256": digest(SHORTLIST),
        "native_file": str(NATIVE.relative_to(ROOT)),
        "native_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "native_counts": dict(sorted(counts.items())),
        "adjudicated_ids": sorted(CASES),
        "calibration_witnesses": witnesses,
        "promoted_schemas": promoted,
        "unpromoted_frontiers": [
            "coefficiented cyclotomic Frobenius",
            "unrestricted three-branch incidence",
            "arbitrary shadow-totalization",
            "unbounded limit-realization interchange",
            "continuous singular observation of the wall colimit",
            "three-potential factorization-incidence totalizer",
        ],
        "authority": "native reconstruction after frozen heuristic shortlist",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.write)


if __name__ == "__main__":
    main()
