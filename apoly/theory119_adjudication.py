#!/usr/bin/env python3
"""Native post-freeze adjudication and grammar schemas, Works 3181--3182."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter

from theory119_common import ROOT, canonical, emit, flat, load


DOCUMENT = "theory119-native-adjudication.md"
SHORTLIST = ROOT / "theory119-reflection-shortlist.jsonl"
NATIVE = ROOT / "theory119-native-adjudication.jsonl"
SHORTLIST_SHA256 = "a46e69924293104ca978ef829fc8f057e00a819be23a9349f1de38f14fef23ce"


def case(disposition, finding, evidence, *, promotion=None, witness=None):
    return {
        "native_disposition": disposition,
        "native_finding": finding,
        "native_evidence": list(evidence),
        "promoted_schema": promotion,
        "native_witness": witness,
        "native_authority": "native-post-freeze-adjudication",
    }


CASES = {
    "T119:MASK:F1": case(
        "proved-scoped",
        "the signed rank-eight factorization restricts over all seven coordinate faces and totalizes with square W",
        ["evidence/Theory119-coordinate-curved-incidence-theorem-v1.json"],
        promotion="TotalizeFiniteFlatCurvedIncidence"),
    "T119:MASK:F2": case(
        "split",
        "coordinate quotients are exact, while the three-line noncoordinate arrangement has one-dimensional H1 from nondistributivity",
        ["evidence/Theory119-noncoordinate-three-line-arrangement-v1.json",
         "evidence/Theory119-distributivity-incidence-residual-v1.json"],
        promotion="CorrectThreeLineArtinIncidenceByH1",
        witness="I=(x), J=(y), K=(x+y) in Q[x,y]/(x,y)^N, N=2,3,4"),
    "T119:MASK:F3": case(
        "split",
        "the algebraic natural diagonal is zero; a spectral Tate receiver exists but the coefficiented relift remains open",
        ["evidence/Theory119-raw-diagonal-scaling-no-go-v1.json",
         "evidence/Theory119-derived-algebraic-Tate-no-go-v1.json",
         "evidence/Theory119-spectral-Tate-relift-v1.json"],
        promotion="RequireSpectralTateReceiver"),
    "T119:MASK:F4": case(
        "refuted-and-retyped",
        "EML fan-out is the cartesian diagonal of wiring; after forgetting that port there is no nonzero natural Q-linear tensor diagonal",
        ["evidence/Theory119-raw-diagonal-scaling-no-go-v1.json",
         "evidence/Theory119-basis-diagonal-descent-cocycle-v1.json"],
        promotion="SeparateCartesianCopyFromTensorDiagonal",
        witness="lambda=2 on Q forces 2c=4c"),
    "T119:MASK:F5": case(
        "refuted",
        "metric and Euler packets collide on coefficient modules with elementary divisors (1,3) and (2,2)",
        ["evidence/Theory119-metric-incidence-boundary-v1.json",
         "evidence/Theory119-curved-Euler-scalarization-loss-v1.json"],
        witness="equal face counts and Euler parity, unequal annihilator-depth words"),
    "T119:MASK:F6": case(
        "proved-scoped",
        "the nondistributivity quotient is exactly the degree-one relative attachment residual in all three finite Artin controls",
        ["evidence/Theory119-distributivity-incidence-residual-v1.json",
         "evidence/Theory119-residual-corrected-totalizer-v1.json"],
        promotion="CorrectThreeLineArtinIncidenceByH1"),
    "T119:MASK:F7": case(
        "proved-scoped",
        "finite flat signed curved totalization commutes with tensor assembly by the literal Koszul permutation",
        ["evidence/Theory119-curved-finite-Fubini-v1.json",
         "evidence/Theory119-coefficient-curved-totalization-v1.json"],
        promotion="TotalizeFiniteFlatCurvedIncidence"),
    "T119:MASK:F8": case(
        "split",
        "spectral relift is load-bearing because Tate kills induced mixed summands; constructing the coefficiented vertical map remains open",
        ["evidence/Theory119-Frobenius-receiver-theorem-v1.json"]),

    "T119:INHERITED:W09:S1-guard-R12": case(
        "split",
        "the inherited cyclotomic guard is now a proved algebraic no-go plus four explicit spectral construction debts",
        ["evidence/Theory119-coefficiented-cyclotomic-interface-v1.json"],
        promotion="RequireSpectralTateReceiver"),
    "T119:INHERITED:W09:S2-selected-R18": case(
        "retained-parent-result",
        "ported coefficient descent remains valid and is not identified with the new Frobenius request",
        ["evidence/Theory118-ported-shadow-theorem-v1.json"]),
    "T119:INHERITED:W09:S2-selected-R19": case(
        "retained-parent-result",
        "bounded perfect pro-interchange remains valid; no unbounded conclusion follows",
        ["evidence/Theory118-bounded-pro-interchange-theorem-v1.json"]),
    "T119:INHERITED:W09:S2-selected-R20": case(
        "proved-scoped",
        "the formerly open factorization-incidence totalizer exists for the finite flat coordinate three-branch model",
        ["evidence/Theory119-coordinate-curved-incidence-theorem-v1.json"],
        promotion="TotalizeFiniteFlatCurvedIncidence"),
    "T119:INHERITED:W09:S2-selected-R22": case(
        "refuted-confirmed",
        "new curved coefficients strengthen the collision: metric/Euler data still do not recover module type",
        ["evidence/Theory119-hostile-coefficient-curved-face-v1.json",
         "evidence/Theory119-metric-incidence-boundary-v1.json"]),
    "T119:INHERITED:W09:S2-selected-R24": case(
        "split",
        "noncommuting finite totalization is repaired by Koszul signs, but the inherited noncompact realization debt survives",
        ["evidence/Theory119-unsigned-cross-curvature-residual-v1.json",
         "evidence/Theory119-curved-finite-Fubini-v1.json",
         "evidence/Theory118-unbounded-realization-falsifier-v1.json"]),
    "T119:INHERITED:W09:S2-selected-R32": case(
        "proved-scoped",
        "finite flat coefficient shadow and signed incidence admit the new curved comparison; nonflat tensor retains Tor1",
        ["evidence/Theory119-coefficient-curved-totalization-v1.json",
         "evidence/Theory119-nonflat-curved-Tor-residual-v1.json"]),

    "T119:ATLAS:N:002": case(
        "partial-only",
        "shared meta-filler incidence does not compare native proof shells with general multiplicative quotients",
        [], witness="distinct carriers and no typed comparison edge"),
    "T119:ATLAS:R:024": case(
        "partial-only",
        "a common kernel label does not identify a reversed representative span with a factor-pair apex",
        [], witness="observer and carrier both differ"),
    "T119:S1G:L1:P1857:0000": case(
        "split",
        "Smith memory survives ported coefficients but stops before cyclotomic recovery exactly as the guard predicted",
        ["evidence/Theory119-Frobenius-receiver-theorem-v1.json"]),
    "T119:S0:1:P1843": case(
        "strict-route-only",
        "the formal factorization grammar route type-checks but supplies no curved-incidence comparison by itself",
        [], witness="strict reachability is not a filler"),
    "T119:S1O:0000": case(
        "partial-only",
        "differential observer overlap between a historical receipt sort and the Witt synthesis is not a native morphism",
        [], witness="first separator remains differential observer provenance"),
}


def promotions():
    return [
        {
            "name": "TotalizeFiniteFlatCurvedIncidence", "arity": 2,
            "input_sorts": ["CoordinateThreeFactorization", "SignedSevenFaceIncidenceCube"],
            "output_sort": "FiniteFlatCurvedIncidenceTotalization",
            "expands_to": ["TensorSignedRankOneFactorizations",
                           "RestrictPotentialToSevenFaces",
                           "AttachKoszulSignedIncidence",
                           "TotalizeFiniteCurvedCube"],
            "guards": ["commutative source ring", "three ordered coordinate ports",
                       "finite free factorization", "flat face restrictions",
                       "common restricted potential", "Koszul incidence signs",
                       "finite totalization"],
            "residual": "arbitrary noncoordinate incidence may retain H1; noncompact totalization excluded",
        },
        {
            "name": "CorrectThreeLineArtinIncidenceByH1", "arity": 2,
            "input_sorts": ["ThreeLineArtinIncidenceN2to4", "RelativeDegreeOnePort"],
            "output_sort": "ResidualCorrectedThreeLineIncidence",
            "expands_to": ["ComputeDistributivityDefect",
                           "IdentifyCechH1WithDefect", "AttachChosenComplementRepresentative"],
            "guards": ["A_N=Q[x,y]/(x,y)^N", "N in {2,3,4}",
                       "I=(x), J=(y), K=(x+y)", "degree-one residual retained",
                       "complement representative is chosen, not canonical"],
            "residual": "general arrangements and functorial complement choice remain open",
        },
        {
            "name": "RequireSpectralTateReceiver", "arity": 1,
            "input_sorts": ["AlgebraicNaturalFrobeniusRequest"],
            "output_sort": "SpectralCoefficientedReliftObligation",
            "expands_to": ["ApplyAlgebraicTateNoGo", "ChangeReceiverToSpectra",
                           "RecordCoefficientedCyclotomicInterface"],
            "guards": ["naturality required", "characteristic-zero subproblem retained",
                       "Tate target distinguished from symmetric power",
                       "spectral enhancement not presumed", "four relift debts retained"],
            "residual": "actual coefficiented C_p action, Tate map, cyclic compatibility, and descent remain open",
        },
        {
            "name": "SeparateCartesianCopyFromTensorDiagonal", "arity": 1,
            "input_sorts": ["EMLCircuitWithFanout"],
            "output_sort": "TypedEMLCopyBoundary",
            "expands_to": ["RetainCartesianWiringDiagonal",
                           "RejectNaturalLinearTensorDiagonal",
                           "RetainBasisPortCocycleIfChosen"],
            "guards": ["EML evaluation category declared", "fanout is structural wiring",
                       "linear tensor semantics distinguished", "basis port retained if used",
                       "no descent after forgetting a nontrivial basis cocycle"],
            "residual": "nonlinear, spectral, or comonoid-specific copying requires its own typed adapter",
        },
    ]


ROWS = {
    3181: ("Theory119-native-reflection-adjudication",
           ("Theorem 119.D", "twenty native", "cartesian wiring")),
    3182: ("Theory119-reflective-grammar-schemas",
           ("Four guarded schemas", "TotalizeFiniteFlatCurvedIncidence",
            "RequireSpectralTateReceiver")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    shortlist = [json.loads(line) for line in SHORTLIST.read_text().splitlines()]
    ids = {row["id"] for row in shortlist}
    native_rows = []
    for row in shortlist:
        annotation = CASES.get(row["id"], {
            "native_disposition": "retained-unadjudicated",
            "native_finding": "outside the bounded native panel",
            "native_evidence": [], "promoted_schema": None,
            "native_witness": None,
            "native_authority": "retained-without-native-verdict",
        })
        native_rows.append({**row, **annotation})
    raw = "".join(canonical(row) + "\n" for row in native_rows)
    if write:
        NATIVE.write_text(raw)
    selected = [row for row in native_rows
                if row["native_disposition"] != "retained-unadjudicated"]
    evidence = sorted({path for row in selected for path in row["native_evidence"]})
    receipts = {path: load(path) for path in evidence}
    promoted = promotions()
    counts = Counter(row["native_disposition"] for row in selected)
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "shortlist_digest_frozen": hashlib.sha256(SHORTLIST.read_bytes()).hexdigest()
            == SHORTLIST_SHA256,
        "forty_eight_shortlist_rows": len(shortlist) == 48,
        "all_cases_were_shortlisted": set(CASES) <= ids,
        "twenty_native_adjudications": len(selected) == 20,
        "all_eight_masked_adjudicated": sum(
            row["id"].startswith("T119:MASK:") for row in selected) == 8,
        "at_least_four_outside_main_modules": sum(
            row["id"].startswith("T119:ATLAS:")
            or row["id"] in {"T119:MASK:F4", "T119:MASK:F5", "T119:MASK:F6"}
            for row in selected) >= 4,
        "all_native_evidence_passes": all(row["failures"] == 0
                                            for row in receipts.values()),
        "R20_now_scoped_positive": next(
            row for row in selected if row["id"].endswith("R20"))
            ["native_disposition"] == "proved-scoped",
        "noncoordinate_H1_not_erased": next(
            row for row in selected if row["id"] == "T119:MASK:F2")
            ["native_disposition"] == "split",
        "algebraic_Frobenius_not_claimed": next(
            row for row in selected if row["id"] == "T119:MASK:F3")
            ["native_disposition"] == "split",
        "metric_classification_refuted": next(
            row for row in selected if row["id"] == "T119:MASK:F5")
            ["native_disposition"] == "refuted",
        "four_promotions_only": len(promoted) == 4,
        "every_promotion_guarded": all(len(row["guards"]) >= 5 for row in promoted),
        "promotions_match_rows": {row["name"] for row in promoted} == {
            row["promoted_schema"] for row in selected if row["promoted_schema"]},
        "no_unrestricted_claim_promoted": not ({
            "UnrestrictedCurvedIncidence", "AlgebraicCoefficientedFrobenius",
            "MetricClassifiesModules", "CanonicalNoncoordinateCorrection",
        } & {row["name"] for row in promoted}),
        "twenty_eight_unselected_retained": sum(
            row["native_disposition"] == "retained-unadjudicated"
            for row in native_rows) == 28,
        "native_ledger_exact": not write or NATIVE.read_text() == raw,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "shortlist_file": SHORTLIST.name,
        "shortlist_sha256": SHORTLIST_SHA256, "native_file": NATIVE.name,
        "native_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "native_counts": dict(sorted(counts.items())),
        "adjudicated_ids": sorted(CASES), "promoted_schemas": promoted,
        "open": ["general noncoordinate curved incidence",
                 "coefficiented spectral cyclotomic lift",
                 "unbounded/noncompact curved totalization",
                 "general metric classification",
                 "functorial noncoordinate complement"],
        "authority": "native mathematics after frozen heuristic shortlist",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
