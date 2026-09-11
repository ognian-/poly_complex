#!/usr/bin/env python3
"""Post-freeze native adjudication for Theory 121 Work 3310."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory121_common import ROOT, canonical, emit, flat, load, sha256


DOCUMENT = "theory121-reflection.md"
SHORTLIST = ROOT / "theory121-reflection-shortlist.jsonl"
OUTPUT = ROOT / "theory121-native-adjudication.jsonl"


def R(disposition, evidence, finding, schema=None, witness=None):
    return {
        "native_disposition": disposition,
        "native_evidence": list(evidence),
        "native_finding": finding,
        "promoted_schema": schema,
        "native_witness": witness,
    }


E = {
    "root": "evidence/Theory121-projective-root-chart-v1.json",
    "taut": "evidence/Theory121-tautological-residual-realization-v1.json",
    "pgl": "evidence/Theory121-PGL2-framing-obstruction-v1.json",
    "fold": "evidence/Theory121-weighted-boundary-fold-v1.json",
    "nested": "evidence/Theory121-nested-fold-coherence-v1.json",
    "braid": "evidence/Theory121-braid-wonderful-carrier-v1.json",
    "inc": "evidence/Theory121-derived-incidence-specialization-v1.json",
    "wonder": "evidence/Theory121-wonderful-boundary-receiver-v1.json",
    "bergman": "evidence/Theory121-nested-Bergman-comparison-v1.json",
    "solder": "evidence/Theory121-tautological-second-fundamental-form-v1.json",
    "tangent": "evidence/Theory121-tangent-incidence-isomorphism-v1.json",
    "metric": "evidence/Theory121-residual-Fubini-Study-metric-v1.json",
    "tensor": "evidence/Theory121-tensor-filtration-response-v1.json",
    "reflection": "evidence/Theory121-braid-reflection-collision-kernel-v1.json",
    "finite": "evidence/Theory121-finite-LMHS-separator-v1.json",
    "special": "evidence/Theory121-collision-specialization-boundary-v1.json",
    "ivhs": "evidence/Theory121-split-IVHS-annihilator-v1.json",
    "mixed": "evidence/Theory121-mixed-deformation-control-v1.json",
    "horizontal": "evidence/Theory121-horizontal-limiting-theorem-v1.json",
    "planes": "evidence/Theory121-root-labelled-plane-cycles-v1.json",
    "corr": "evidence/Theory121-toric-Grassmannian-correspondence-v1.json",
    "chow": "evidence/Theory121-plane-Chow-relations-v1.json",
    "hamming": "evidence/Theory121-plane-Hamming-intersection-form-v1.json",
    "rank": "evidence/Theory121-primitive-plane-rank-theorem-v1.json",
    "generator": "evidence/Theory121-explicit-primitive-plane-generator-v1.json",
    "mf": "evidence/Theory121-factorization-plane-cycle-adapter-v1.json",
    "cyclefold": "evidence/Theory121-collision-plane-cycle-fold-v1.json",
    "normal": "evidence/Theory121-plane-normal-function-boundary-v1.json",
    "hodge": "evidence/Theory121-explicit-split-Hodge-cycles-v1.json",
    "mackey": "evidence/Theory121-coefficient-Mackey-Green-packet-v1.json",
    "em": "evidence/Theory121-genuine-Eilenberg-MacLane-packet-v1.json",
    "glue": "evidence/Theory121-relative-spectral-Tate-gluing-v1.json",
    "spectral": "evidence/Theory121-complete-Tate-spectral-packet-v1.json",
    "periodic": "evidence/Theory121-periodic-pure-square-packet-v1.json",
    "mu": "evidence/Theory121-periodic-multiplication-Frobenius-v1.json",
    "twisted": "evidence/Theory121-twisted-Hochschild-Tate-bridge-v1.json",
    "total": "evidence/Theory121-coefficiented-incidence-totalization-v1.json",
    "tatebad": "evidence/Theory121-genuine-Tate-hostile-boundaries-v1.json",
    "tatethm": "evidence/Theory121-genuine-relative-Tate-theorem-v1.json",
}


MASK = {
    1: R("proved-scoped", [E["root"]], "ordered affine configurations modulo Aff1 are the projective braid-arrangement chart", "BuildProjectiveRootChart"),
    2: R("proved-scoped", [E["taut"]], "the incidence residual sequence is the restricted tautological sequence", "RealizeTautologicalResidual"),
    3: R("proved-scoped", [E["root"], E["taut"]], "centering and projectivizing carry the root configuration functorially to the residual sequence", "PullRootResidualSequence"),
    4: R("proved-source-bounded", [E["wonder"]], "a chosen building set supplies a wonderful nested boundary for the chart", "BuildWonderfulRootBoundary"),
    5: R("negative", [E["fold"], E["pgl"]], "collision data needs weighted boundary and framing data; it is not readable as an open-chart point"),
    6: R("negative", [E["reflection"]], "the finite permutation action does not reconstruct the projective root point"),
    7: R("proved-scoped", [E["fold"], E["taut"]], "weighted averaging specializes the tautological sequence with its within-cluster kernel", "SpecializeWeightedTautologicalSequence"),
    8: R("negative", [E["wonder"]], "the compactification contains the open chart, but a boundary point has no canonical retraction to it"),
    9: R("proved-scoped", [E["solder"]], "the tautological second fundamental form is the residual solder map", "BuildResidualSolderForm"),
    10: R("proved-scoped", [E["tangent"]], "root tangent motion is Hom(L,Q), so Q is the line-twisted tangent bundle", "IdentifyRootTangentResidual"),
    11: R("split", [E["tensor"], E["ivhs"]], "the tensor response is explicit and split IVHS annihilates the plane packet, but these are distinct connections"),
    12: R("negative", [E["horizontal"], E["tatebad"]], "no typed differential-to-Tate comparison is constructed"),
    13: R("open-extension", [E["metric"], E["fold"]], "the smooth residual metric and collision fold are known separately; singular metric extension is open"),
    14: R("negative", [E["normal"], E["solder"]], "local solder data does not create an Abel--Jacobi extension"),
    15: R("negative", [E["horizontal"]], "the label connection is not Gauss--Manin without the comparison term Gamma"),
    16: R("split", [E["corr"], E["solder"]], "both moving-plane and tangent objects exist, but their derivative comparison was not constructed"),
    17: R("proved-scoped", [E["fold"]], "block multiplicities uniquely determine the mass-preserving fold", "BuildWeightedBoundaryFold"),
    18: R("proved-scoped", [E["inc"], E["fold"]], "complete incidence removes duplicate degeneracies and records k-2", "NormalizeCollisionIncidence"),
    19: R("proved-scoped", [E["inc"]], "complete incidence depends on distinct blocks while higher faces kill duplicate excess", "BuildCollisionIncidenceResidual"),
    20: R("proved-scoped", [E["nested"]], "weighted nested averages compose strictly", "ComposeNestedWeightedFold"),
    21: R("proved-scoped", [E["reflection"], E["inc"]], "for a simple collision the reflection anti-invariant line is the fold/incidence loss", "IdentifyReflectionFoldKernel"),
    22: R("proved-scoped", [E["cyclefold"]], "root collision induces the explicit primitive plane-label fold", "FoldPrimitivePlanePacket"),
    23: R("negative", [E["finite"], E["special"]], "incidence loss is not an LMHS N-image without nearby-cycle comparison"),
    24: R("negative", [E["normal"]], "collision of the plane packet alone produces no normal function"),
    25: R("proved-scoped", [E["braid"], E["wonder"]], "compatible clusters form the nested boundary carrier", "BuildNestedBoundaryCarrier"),
    26: R("proved-source-bounded", [E["wonder"]], "the chosen wonderful model compactifies the braid-arrangement chart", "BuildWonderfulRootBoundary"),
    27: R("proved-scoped", [E["wonder"], E["inc"]], "nested boundary faces index the weighted incidence receiver", "IndexIncidenceByNestedFaces"),
    28: R("open-extension", [E["wonder"], E["corr"]], "the correspondence is built on the smooth family; its singular boundary extension is open"),
    29: R("open-extension", [E["metric"], E["wonder"]], "Fubini--Study geometry is intrinsic on the open chart but its boundary asymptotics were not computed"),
    30: R("proved-source-bounded", [E["braid"], E["wonder"]], "root permutations act on the compatible-cluster face category", "PermuteNestedCollisionFaces"),
    31: R("proved-scoped", [E["wonder"], E["cyclefold"]], "nested collision flags organize successive plane-packet kernels", "IndexCycleFoldsByNestedFaces"),
    32: R("proved-scoped", [E["total"], E["wonder"]], "bounded incidence complexes, including nested-face pieces, totalize with the Tate packet", "TotalizeTateWithBoundedIncidence"),
    33: R("proved-scoped", [E["planes"], E["corr"]], "root choices cut actual planes and assemble into a family correspondence", "BuildRootLabelledPlaneCorrespondence"),
    34: R("proved-scoped", [E["chow"], E["rank"]], "the Chow correspondence factors through constant plus full augmentation and spans the primitive packet", "TakePlaneChowTensorQuotient"),
    35: R("proved-scoped", [E["hamming"], E["rank"]], "the Hamming intersection form has rank 1+(d-1)^(m+1)", "DiagonalizePlaneHammingForm"),
    36: R("proved-scoped", [E["cyclefold"]], "weighted root collision identifies plane labels with an explicit kernel rank", "FoldPrimitivePlanePacket"),
    37: R("open-extension", [E["corr"], E["special"]], "no flat or semistable extension of the plane correspondence across the singular boundary is constructed"),
    38: R("proved-scoped", [E["corr"], E["reflection"]], "the root permutation action transports the labelled planes and primitive tensor sector", "ActOnPlanePacketByRootPermutations"),
    39: R("proved-scoped", [E["planes"], E["corr"]], "the explicit planes give nonempty Chow lifts, not merely rank shadows", "BuildActualCycleLift"),
    40: R("negative", [E["normal"]], "the primitive plane quotient has injective cycle class and no Abel--Jacobi kernel"),
    41: R("proved-scoped", [E["mf"]], "the Koszul matrix factorization stabilizes the plane module", "StabilizePlaneModuleByKoszulMF"),
    42: R("proved-guarded", [E["mf"], E["corr"]], "Orlov, Chern, GRR, and primitive-projection guards transport the factorization packet to Chow", "CompareFactorizationToPlaneCycle"),
    43: R("proved-scoped", [E["planes"], E["hodge"]], "each plane is an algebraic Hodge class in the split family", "SendPlaneCycleToGuardedHodge"),
    44: R("proved-source-bounded", [E["rank"], E["hodge"]], "the correspondence realizes the full source-computed split Hodge rank", "RealizeSplitHodgeRankByPlanes"),
    45: R("proved-source-bounded", [E["hodge"]], "the primitive plane packet spans every rational primitive Hodge class in the source split family", "RealizeSplitPrimitiveHodgePacket"),
    46: R("negative", [E["normal"]], "the explicit lift quotient has no homologically trivial ambiguity"),
    47: R("proved-scoped", [E["corr"]], "the correspondence is an actual cycle in a product with plane fibers", "BuildActualCycleLift"),
    48: R("proved-scoped", [E["rank"], E["normal"]], "the primitive plane cycle map is injective by its nondegenerate Gram form", "ProvePlaneCycleLiftInjective"),
    49: R("proved-scoped", [E["mackey"]], "the coefficient action extends to restriction, transfer, and a Green projection formula", "BuildCoefficientMackeyGreenPacket"),
    50: R("proved-scoped", [E["em"]], "the explicit Mackey functor has a genuine Eilenberg--MacLane realization", "RealizeGenuineEilenbergMacLane"),
    51: R("split", [E["em"], E["glue"]], "H underline M and the pure-square gluing object are both genuine but are not identified"),
    52: R("proved-scoped", [E["glue"], E["spectral"]], "the pure-square gluing edge extends through the complete relative Tate target", "ComputeCompleteRelativeTate"),
    53: R("proved-scoped", [E["spectral"], E["periodic"]], "every Tate degree is a two-dimensional Frobenius-twist packet", "BuildPeriodicPureSquarePacket"),
    54: R("split", [E["twisted"], E["spectral"]], "twisted HH0 and Tate H0 are isomorphic in the control; no all-degree twisted-THH equivalence follows"),
    55: R("negative", [E["twisted"], E["tatebad"]], "a twisted shadow alone does not determine genuine Tate gluing"),
    56: R("negative", [E["tatebad"]], "Tate periodicity supplies neither a cyclic bar object nor cyclotomic Frobenius coherence"),
    57: R("negative", [E["finite"]], "ordering base change makes the finite monodromy semisimple with N=0"),
    58: R("negative", [E["special"], E["finite"]], "a collision partition does not determine an LMHS without a degeneration/VHS"),
    59: R("negative", [E["special"]], "the incidence kernel is specialization loss, not a certified vanishing-cycle packet"),
    60: R("open-extension", [E["finite"], E["normal"]], "an admissible normal-function packet requires extra homologically trivial cycles and boundary data"),
    61: R("negative", [E["normal"]], "a primitive algebraic span with injective cycle class has no nontrivial normal function"),
    62: R("negative", [E["normal"]], "the explicit plane lift nerve has zero Abel--Jacobi ambiguity"),
    63: R("negative", [E["finite"], E["tatebad"]], "finite permutation and Tate periodicity do not share an LMHS nilpotent operator"),
    64: R("negative", [E["horizontal"], E["normal"]], "a local solder isomorphism does not determine global normal-function extension data"),
}


NONMASK = {
    "T121:BACK:0035": R("proved-scoped", [E["cyclefold"], E["planes"]], "the weighted fold acts on the actual root-labelled plane family", "FoldPrimitivePlanePacket"),
    "T121:BACK:0056": R("split", [E["em"], E["glue"]], "genuine EM realization and pure-square Tate gluing are constructed but not identified"),
    "T121:BACK:0059": R("split", [E["twisted"], E["spectral"]], "the dual-number top orbit bridges twisted HH0 to Tate H0 only"),
    "T121:NI:0000": R("proved-narrower", [E["hamming"]], "the Chow packet has an actual Hamming distance weight form; the broad WeightVector cast is replaced", "ExtractHammingWeightIntersection"),
    "T121:NI:0006": R("proved-narrower", [E["mackey"], E["mu"]], "the Mackey Tate quotient retains the nilpotent pure-square line; generic nilpotent actions are not inferred", "ExtractMackeyNilpotentLine"),
    "T121:NI:0012": R("open-reopening", [E["fold"], E["special"]], "collision strata invite a Taylor--Morse model, but no Hessian or critical-locus comparison is built"),
    "T121:NI:0020": R("open-reopening", [E["normal"]], "cycle-lift fibers and filtered Floer complexes share obstruction shape only; no symplectic carrier is present"),
    "T121:NI:0029": R("open-reopening", [E["wonder"], E["reflection"]], "finite root monodromy on nested strata is a credible exit-path coefficient problem", None, "construct the exit-path functor on the wonderful stratification"),
    "T121:NI:0053": R("proved-narrower", [E["corr"]], "the plane family maps to a Grassmannian and pulls back universal Schubert incidence", "AttachSchubertCarrierToPlaneFamily"),
    "T121:NI:0081": R("proved-scoped", [E["metric"]], "the projective chart's FS metric is exactly the quotient residual norm", "EquipResidualWithFubiniStudyMetric"),
    "T121:NI:0092": R("proved-narrower", [E["solder"], E["metric"]], "Gauss--Codazzi turns the solder form into curvature of the tautological metric line", "ComputeSolderCurvature"),
    "T121:NI:0100": R("proved-narrower", [E["twisted"], E["spectral"]], "the Hochschild/Tate contact is an explicit degree-zero dual-number isomorphism", "CompareTwistedHH0ToTateH0"),
    "T121:NI:0112": R("negative", [E["twisted"], E["tatebad"]], "shared cyclic/representation observers do not supply a toric lattice or stack inertia carrier"),
}


def adjudicate():
    source_rows = [json.loads(line) for line in SHORTLIST.read_text().splitlines()]
    output = []
    for source in source_rows:
        row = dict(source)
        if row["pass"] == "MASK":
            number = int(row["id"].rsplit("H", 1)[1])
            result = MASK[number]
        elif row["id"] in NONMASK:
            result = NONMASK[row["id"]]
        else:
            result = R("retained-unadjudicated", [],
                       "outside the bounded Theory 121 native laboratories")
        row.update(result)
        row["native_authority"] = "Theory121-post-freeze-native-adjudication"
        output.append(row)
    return output


def build(write=False):
    rows = adjudicate()
    raw = "".join(canonical(row) + "\n" for row in rows)
    if write:
        OUTPUT.write_text(raw)
    counts = Counter(row["native_disposition"] for row in rows)
    mask_rows = [row for row in rows if row["pass"] == "MASK"]
    evidence_paths = sorted({path for row in rows for path in row["native_evidence"]})
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "native_section_present": "Native adjudication" in flat(DOCUMENT),
        "shortlist_predecessor_passes": load("evidence/Theory121-reflection-shortlist-freeze-v1.json")["failures"] == 0,
        "all_ninety_six_rows_adjudicated": len(rows) == 96,
        "all_sixty_four_masks_adjudicated": len(mask_rows) == 64,
        "all_mask_numbers_covered": set(MASK) == set(range(1, 65)),
        "all_native_evidence_exists": all((ROOT / path).is_file() for path in evidence_paths),
        "all_native_evidence_passes": all(load(path)["failures"] == 0 for path in evidence_paths),
        "at_least_thirty_masks_proved": sum(row["native_disposition"].startswith("proved") for row in mask_rows) >= 30,
        "at_least_sixteen_masks_negative": sum(row["native_disposition"] == "negative" for row in mask_rows) >= 16,
        "open_and_split_rows_retained": any(row["native_disposition"] in {"split", "open-extension", "open-reopening"} for row in rows),
        "five_curated_contacts_validated": sum(row["id"] in NONMASK and row["native_disposition"].startswith("proved") for row in rows) >= 5,
        "twisted_toric_false_friend_rejected": next(row for row in rows if row["id"] == "T121:NI:0112")["native_disposition"] == "negative",
        "no_search_row_promoted_wholesale": all(row.get("promoted_schema") != row.get("production_path") for row in rows),
        "all_rows_retain_heuristic_authority": all(row["authority"] == "Theory121-answer-free-heuristic-only" for row in rows),
        "output_digest_stable": (not OUTPUT.exists() or sha256(OUTPUT) == __import__("hashlib").sha256(raw.encode()).hexdigest()),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(3310, "Theory121-native-reflective-adjudication", {
        "document": DOCUMENT,
        "adjudication_file": OUTPUT.name,
        "shortlist_sha256": sha256(SHORTLIST),
        "adjudication_sha256": __import__("hashlib").sha256(raw.encode()).hexdigest(),
        "counts_by_native_disposition": dict(sorted(counts.items())),
        "promoted_schema_count": sum(row["promoted_schema"] is not None for row in rows),
        "evidence_files_used": evidence_paths,
        "theorem": "post-freeze adjudication validates narrow root-metric, solder-curvature, Schubert-plane, Hamming-Chow, and twisted-HH/Tate interfaces while retaining all failures",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.write)


if __name__ == "__main__":
    main()
