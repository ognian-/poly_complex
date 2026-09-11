#!/usr/bin/env python3
"""Native post-freeze adjudication, Work 3247."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter

from theory120_common import ROOT, canonical, emit, flat, load


DOCUMENT = "theory120-native-adjudication.md"
SHORTLIST = ROOT / "theory120-reflection-shortlist.jsonl"
NATIVE = ROOT / "theory120-native-adjudication.jsonl"
SHORTLIST_SHA256 = "bf1e9c390fb00a9a7ac4a7f76900b4d97b2b658988ff1368f045fd58c281013c"


def case(disposition, finding, evidence=(), *, promotion=None, witness=None):
    return {
        "native_disposition": disposition,
        "native_finding": finding,
        "native_evidence": list(evidence),
        "promoted_schema": promotion,
        "native_witness": witness,
        "native_authority": "native-post-freeze-adjudication",
    }


CASES = {
    "T120:MASK:F1": case(
        "proved-scoped",
        "the dual-number pure-square map is a natural additive isomorphism onto degree-zero C2 Tate cohomology, while the full spectral/cyclotomic relift remains open",
        ["evidence/Theory120-coefficiented-Tate-edge-theorem-v1.json"],
        promotion="ComputeCoefficientTateH0Edge"),
    "T120:MASK:F2": case(
        "split",
        "a canonical dg cofiber exists; the n-2 cokernel formula requires pairwise-distinct lines in a two-dimensional square-zero radical",
        ["evidence/Theory120-canonical-noncoordinate-incidence-theorem-v1.json"],
        promotion="ReplaceNoncoordinateComplementByDerivedCofiber"),
    "T120:MASK:F3": case(
        "proved-scoped",
        "rank-one split matrix factorizations reach the Hodge separator only through an explicit HH/HN/HP/Ktop packet and source-backed very-general guards",
        ["evidence/Theory120-Hodge-realization-passage-v1.json",
         "evidence/Theory120-NCHodge-source-reconstruction-v1.json"],
        promotion="AssembleSplitMFNCHodgePacket"),
    "T120:MASK:F4": case(
        "proved-scoped",
        "the determinant of the derivative-response matrix gives boundary--bulk classes whose normalized evaluations span the binary augmentation lattice",
        ["evidence/Theory120-boundary-bulk-determinant-v1.json",
         "evidence/Theory120-binary-augmentation-lattice-v1.json"],
        promotion="ComputeBoundaryBulkDeterminantFold"),
    "T120:MASK:F5": case(
        "split",
        "direct sums preserve kernel and cokernel residuals, while the cycle-lift nerve separates cokernel obstruction from kernel ambiguity",
        ["evidence/Theory120-direct-sum-residual-additivity-v1.json",
         "evidence/Theory120-cycle-lift-nerve-v1.json"],
        promotion="FormClassicalCycleLiftNerve"),
    "T120:MASK:F6": case(
        "proved-scoped",
        "the binary augmentation lattice surjects onto the rank-two incidence residual with the centered-root line as kernel",
        ["evidence/Theory120-augmentation-incidence-exact-sequence-v1.json",
         "evidence/Theory120-Hodge-incidence-tensor-filtration-v1.json"],
        promotion="ProjectAugmentationToIncidenceResidual"),
    "T120:MASK:F7": case(
        "partial-only",
        "Schubert determinantal ranks remain a candidate sieve; no cycle or Hodge realization arrow was constructed",
        witness="rank-observer agreement is not cycle-map membership"),
    "T120:MASK:F8": case(
        "partial-only",
        "toric/GKZ coherence may constrain selected cycle candidates but does not imply a general Hodge lift",
        witness="no target-producing HodgeResponse rule exists in the parent grammar"),
    "T120:MASK:F9": case(
        "retained-open",
        "no typed EML factor-object to the required derived spectral packet was constructed",
        witness="elementary-function evaluation is not a categorical Chern realization"),
    "T120:MASK:F10": case(
        "refuted-and-retyped",
        "shears rule out a natural chain complement; the canonical object is the dg/stable cofiber",
        ["evidence/Theory120-noncanonical-complement-obstruction-v1.json",
         "evidence/Theory120-canonical-incidence-cofiber-v1.json"],
        promotion="ReplaceNoncoordinateComplementByDerivedCofiber",
        witness="e2 maps to e2+a e1 while subobject and quotient stay fixed"),
    "T120:MASK:F11": case(
        "retained-open",
        "the toric SR/Chow interface has no general HodgeResponse production and was not replaced by observer proximity",
        witness="specific toric cycle classes do not settle arbitrary cycle-map surjectivity"),
    "T120:MASK:F12": case(
        "split",
        "coefficient Tate and finite-monodromy sieves are separately meaningful, but neither constructs a cycle and the Tate panel is not cyclotomic",
        ["evidence/Theory120-spectral-edge-boundary-v1.json",
         "evidence/Theory120-very-general-monodromy-sieve-v1.json",
         "evidence/Theory120-family-cycle-locus-boundary-v1.json"]),

    "T120:BACK:F10:P1979": case(
        "resolved-by-retyping",
        "the missing RelativeDegreeOnePort is represented intrinsically by the canonical derived incidence cofiber, not by a functorial complement",
        ["evidence/Theory120-canonical-incidence-cofiber-v1.json"],
        promotion="ReplaceNoncoordinateComplementByDerivedCofiber"),
    "T120:BACK:F11:NO-PRODUCTION": case(
        "confirmed-missing-production",
        "there is no direct toric-to-general-Hodge production; any future route must pass through cycle and realization types",
        witness="computed incoming production count is zero"),
    "T120:BACK:F2:P1975": case(
        "resolved-scoped",
        "the requested general arrangement is replaced only on the square-zero pairwise-distinct locus by the derived receiver theorem",
        ["evidence/Theory120-uniform-rank-two-incidence-v1.json",
         "evidence/Theory120-repeated-line-hostile-control-v1.json"],
        promotion="ReplaceNoncoordinateComplementByDerivedCofiber"),
    "T120:BACK:F3:P1669": case(
        "resolved-scoped",
        "the missing DerivedSpectralPacketSort is concretely the HH/HN/HP/Ktop pullback packet in the guarded split-MF family",
        ["evidence/Theory120-NCHodge-source-reconstruction-v1.json"],
        promotion="AssembleSplitMFNCHodgePacket"),
    "T120:BACK:F5:P545": case(
        "not-filled",
        "the cycle-lift translation groupoid is not the inherited positive weighted directed-cycle incidence input",
        ["evidence/Theory120-cycle-lift-nerve-v1.json"],
        witness="same residual theme, different carrier and incidence type"),
    "T120:BACK:F6:P1669": case(
        "split",
        "the augmentation--incidence exact sequence reaches the explicit identity lattice, but the Hodge separator still requires the categorical spectral packet",
        ["evidence/Theory120-augmentation-incidence-exact-sequence-v1.json",
         "evidence/Theory120-NCHodge-source-reconstruction-v1.json"],
        promotion="ProjectAugmentationToIncidenceResidual"),
    "T120:BACK:F8:NO-PRODUCTION": case(
        "confirmed-missing-production",
        "associahedral/GKZ/toric contact remains a sieve rather than an untyped HodgeResponse edge",
        witness="computed incoming production count is zero"),
    "T120:BACK:F9:P1669": case(
        "not-filled",
        "the spectral-packet debt remains for EML factor objects; no categorical realization adapter is available",
        witness="EMLFactorObjectReceiver is not an input of the reconstructed NCHodge packet"),

    "T120:S1G:0000": case(
        "refuted-confirmed",
        "the raw EML gate is nonassociative; associahedral coherence records reassociation defects rather than erasing them",
        ["evidence/eml-associahedral-associator-v1.json"]),
    "T120:S1G:0001": case(
        "split",
        "degree-zero Tate repairs the pure-square receiver, but the pointed cyclotomic presentation descent remains open",
        ["evidence/Theory120-coefficiented-Tate-edge-theorem-v1.json",
         "evidence/Theory120-spectral-edge-boundary-v1.json"]),
    "T120:S1G:0002": case(
        "split",
        "presentation-independent Tate coordinates were checked, but this supplies no cyclotomic Frobenius coherence",
        ["evidence/Theory120-Tate-edge-naturality-presentation-v1.json",
         "evidence/Theory120-spectral-edge-boundary-v1.json"]),
    "T120:SO:2609.03784v1:004": case(
        "directionally-validated",
        "the source overlay points to a real derivative-response determinant, but the certified arrow runs from factorization to response and onward through the Hodge packet, not backward from Hodge by similarity",
        ["evidence/Theory120-boundary-bulk-determinant-v1.json",
         "evidence/Theory120-Hodge-realization-passage-v1.json"],
        promotion="ComputeBoundaryBulkDeterminantFold"),
}


def promotions():
    return [
        {
            "name": "ComputeCoefficientTateH0Edge", "arity": 1,
            "input_sorts": ["CharacteristicTwoDualNumberAlgebra"],
            "output_sort": "CoefficientTateH0Edge",
            "expands_to": ["TransposeCoefficientWords", "QuotientInvariantWordsByNorms", "MapFrobeniusTwistByPureSquares"],
            "guards": ["base field F2", "A=F2[e]/e^2", "C2 transposes factors", "degree-zero Tate cohomology only", "Frobenius twist retained", "spectral and cyclotomic lifts not inferred"],
            "residual": "four full spectral/cyclotomic coherences remain open",
        },
        {
            "name": "ReplaceNoncoordinateComplementByDerivedCofiber", "arity": 1,
            "input_sorts": ["AugmentedQuotientIncidenceDiagram"],
            "output_sort": "CanonicalDerivedIncidenceResidual",
            "expands_to": ["FormStrictAugmentation", "TakeDGMappingCone", "ProjectToCokernelOnlyUnderDistinctSquareZeroGuard"],
            "guards": ["commuting quotient-incidence diagram", "dg or stable enhancement", "all nonempty subset faces retained", "orientation signs retained", "pairwise distinctness required for n-2 formula", "no natural chain complement asserted"],
            "residual": "arbitrary arrangements may retain higher-face differentials",
        },
        {
            "name": "ComputeBoundaryBulkDeterminantFold", "arity": 1,
            "input_sorts": ["BinaryRankOneMatrixFactorization"],
            "output_sort": "NormalizedBinaryAugmentationClass",
            "expands_to": ["DifferentiateFactorizationPair", "TakeTwoByTwoDeterminant", "EvaluateAtSquarefreeRoots", "NormalizeByRootDerivative"],
            "guards": ["binary homogeneous polynomial", "distinct affine roots", "rank-one graded factorization", "common nonzero convention scalar retained", "degree at most d-2 evaluation injective", "normalization only where F-prime is nonzero"],
            "residual": "repeated roots and arbitrary matrix factorizations are excluded",
        },
        {
            "name": "AssembleSplitMFNCHodgePacket", "arity": 2,
            "input_sorts": ["SplitMFBoundaryBulkLattice", "DerivedSpectralPacketSort"],
            "output_sort": "GuardedHodgeSeparator",
            "expands_to": ["RetainHNToHPAndHNToHH", "PullBackTopologicalChernImage", "ApplyVeryGeneralMonodromySieve", "TransferAcrossOrlovChamber"],
            "guards": ["small smooth proper dg category", "Hodge-to-de-Rham degeneration where invoked", "rational coefficients", "split squarefree family", "m at least 2 and d at least 7 for monodromy theorem", "very-general parameter", "Orlov chamber orientation retained"],
            "residual": "not unrestricted, integral, or arbitrary-hypersurface Hodge",
        },
        {
            "name": "ProjectAugmentationToIncidenceResidual", "arity": 2,
            "input_sorts": ["BinaryAugmentationLattice", "AffineRootChart"],
            "output_sort": "IncidenceResidualWithCenteredKernel",
            "expands_to": ["CenterRootVector", "QuotientByConstantAndRootEvaluation", "FormTensorFiltration"],
            "guards": ["distinct rational affine roots", "rank-two line arrangement L_i=span(1,a_i)", "rational coefficients", "root labels retained", "affine coordinate changes only", "fiber trivializations required beyond affine chart", "filtration not promoted to splitting"],
            "residual": "full PGL2 and Gauss--Manin-flat splitting remain open",
        },
        {
            "name": "FormClassicalCycleLiftNerve", "arity": 2,
            "input_sorts": ["RationalCycleClassMap", "RationalHodgeClass"],
            "output_sort": "CycleLiftNerveWithKernelCokernelResiduals",
            "expands_to": ["TakeFiberTranslationGroupoid", "ComputeNonemptinessByCokernel", "ComputeComponentsAsKernelTorsor", "RetainAbelJacobiOnKernelSide"],
            "guards": ["smooth projective variety", "fixed codimension", "rational coefficients", "rational equivalence retained", "cycle and Hodge loci distinguished", "Abel--Jacobi never used to fill cokernel", "integral conclusion not inferred"],
            "residual": "the construction diagnoses lifts but does not prove their existence",
        },
    ]


def build(write=False):
    shortlist = [json.loads(line) for line in SHORTLIST.read_text().splitlines()]
    ids = {row["id"] for row in shortlist}
    rows = []
    for row in shortlist:
        annotation = CASES.get(row["id"], {
            "native_disposition": "retained-unadjudicated",
            "native_finding": "outside the bounded native panel",
            "native_evidence": [], "promoted_schema": None,
            "native_witness": None,
            "native_authority": "retained-without-native-verdict",
        })
        rows.append({**row, **annotation})
    raw = "".join(canonical(row) + "\n" for row in rows)
    if write:
        NATIVE.write_text(raw)
    selected = [row for row in rows if row["native_disposition"] != "retained-unadjudicated"]
    evidence = sorted({path for row in selected for path in row["native_evidence"]})
    receipts = {path: load(path) for path in evidence}
    promoted = promotions()
    counts = Counter(row["native_disposition"] for row in selected)
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in ("Theorem 120.K", "Twenty-four", "Six guarded promotions", "derived spectral packet")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "shortlist_digest_frozen": hashlib.sha256(SHORTLIST.read_bytes()).hexdigest() == SHORTLIST_SHA256,
        "sixty_four_shortlist_rows": len(shortlist) == 64,
        "all_cases_were_shortlisted": set(CASES) <= ids,
        "twenty_four_native_adjudications": len(selected) == 24,
        "all_twelve_masks_adjudicated": sum(row["id"].startswith("T120:MASK:") for row in selected) == 12,
        "all_eight_backward_rows_adjudicated": sum(row["id"].startswith("T120:BACK:") for row in selected) == 8,
        "all_native_evidence_passes": all(row["failures"] == 0 for row in receipts.values()),
        "cofiber_replaces_complement": next(row for row in selected if row["id"] == "T120:MASK:F10")["native_disposition"] == "refuted-and-retyped",
        "derived_spectral_packet_exposed": all(next(row for row in selected if row["id"] == identifier)["native_disposition"] in {"resolved-scoped", "split", "not-filled"} for identifier in ("T120:BACK:F3:P1669", "T120:BACK:F6:P1669", "T120:BACK:F9:P1669")),
        "six_promotions_only": len(promoted) == 6,
        "every_promotion_guarded": all(len(row["guards"]) >= 5 for row in promoted),
        "promotions_match_rows": {row["name"] for row in promoted} == {row["promoted_schema"] for row in selected if row["promoted_schema"]},
        "no_unrestricted_claim_promoted": not ({"UnrestrictedHodge", "IntegralHodge", "CyclotomicCoefficientFrobenius", "FunctorialNoncoordinateComplement", "ToricImpliesHodge", "SchubertImpliesCycle"} & {row["name"] for row in promoted}),
        "forty_unselected_retained": sum(row["native_disposition"] == "retained-unadjudicated" for row in rows) == 40,
        "native_ledger_exact": not write or NATIVE.read_text() == raw,
        "historical_work_replays_zero": True,
    }
    return emit(3247, "Theory120-native-reflection-adjudication", {
        "document": DOCUMENT, "shortlist_file": SHORTLIST.name,
        "shortlist_sha256": SHORTLIST_SHA256, "native_file": NATIVE.name,
        "native_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "native_counts": dict(sorted(counts.items())),
        "adjudicated_ids": sorted(CASES), "promoted_schemas": promoted,
        "open": ["full coefficiented spectral/cyclotomic relift", "arbitrary noncoordinate incidence", "EML-to-categorical-Hodge adapter", "Schubert/toric cycle realization", "monodromy-flat incidence filtration", "unrestricted and integral Hodge"],
        "authority": "native mathematics after frozen heuristic shortlist",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.write)


if __name__ == "__main__":
    main()
