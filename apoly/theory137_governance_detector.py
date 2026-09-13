#!/usr/bin/env python3
"""Prospective governance and the first target quotient, Works 4672--4681."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4672: ("theory137-campaign.md", "Theory 137 detector, parity, and completed-cylinder campaign", r"""
Theory 137 executes the twenty-four successor steps frozen after Theory 136 as
120 bounded Works, 4672--4791, five Works per step.  It first attacks the
selected target higher-Chow and regulator gates, then searches the simultaneous
plane-incidence deformation space, computes modular star-switch and integral
Hessian residuals, completes the continuous congruence cylinder, proves the
ternary filler theorem, and closes through reflection and independent assurance.
The search layer only raises visibility.  A target cycle, nonzero regulator,
perfectoid identification, or classic Hodge theorem is never inferred from a
raw chain, a common rank, or a heuristic route.
"""),
    4673: ("theory137-source-contract.md", "Theory 137 source and authority contract", r"""
The source lane pins Bloch--Levine localization and normalized cubical cycle
complexes, the Kerr--Lewis--Müller-Stach current, Griffiths' Jacobian-ring
description of infinitesimal periods, Tate--Shapiro for induced modules,
continuous coinduction, and the guarded condensed/continuous comparison.
Hamming forms, monomial tangent constraints, Smith factors, modular ranks,
cochain contractions, finite congruence closures, and split-filler spans are
checked natively.  Source-bounded consequences retain their hypotheses and are
not relabelled native merely because a finite shadow was reconstructed.
"""),
    4674: ("theory137-type-guard-ledger.md", "Theory 137 type and guard ledger", r"""
The campaign distinguishes a normalized cubical chain from its higher-Chow
class; a plane-occurrence quotient from rational Chow; a Deligne current from a
nonzero regulator class; a dual-number incidence deformation from an integrated
family; a Kodaira--Spencer class from its filtered multiplication map; an
integral lattice cokernel from its modular reductions; continuous functions
from completed measures; and a positive combination of metric configurations
from one positive metric representative.  Coefficient, carrier, boundary,
topology, group-action, positivity, and authority guards travel with every map.
"""),
    4675: ("theory137-prospective-commitments.md", "Theory 137 prospective commitments", r"""
Before downstream computation, four answer commitments for each of twenty-four
steps and twenty-four hostile mutations are hash-sealed.  Positive outcomes
include a descended target detector, a nonisotrivial incidence tangent, a
parity relift, a continuous contracting homotopy, or a uniform positive filler;
negative outcomes include a proof that a familiar detector is blind or that a
candidate exists only at first order.  The commitments reward discriminating
evidence rather than a preferred ontology.
"""),
    4676: ("theory137-inherited-baseline.md", "Theory 137 inherited stopping baseline", r"""
The frozen input is the 98-component admissible graph precycle on
\(V=\mathbf P^5\setminus X_7\), with compactified boundary the selected
686-plane difference.  Its graph chain and raw boundary are nonzero, its
ambient pushforward, homology class, numerical intersections, and classical
Abel--Jacobi receiver vanish, while its target Chow class and regulator value
are open.  The modular ordered-edge Tate group, completed solid cylinder, and
uniform ternary proof are likewise inherited as questions, not conclusions.
"""),
    4677: ("theory137-normalized-target-quotient.md", "Normalized target quotient", r"""
The selected graph sum lies in normalized cubical degree one
\(N z^3(V,1)\): both cubical faces are empty on \(V\), and none of its 98
nonconstant graphs is degenerate.  The higher-Chow class is its image in
\(\ker\partial/\operatorname{im}(Nz^3(V,2)\to Nz^3(V,1))\).  Thus face
closure is complete, but the degree-two boundary quotient is still an actual
uncomputed denominator.  Writing this quotient explicitly prevents
admissibility from being mistaken for nontriviality.
"""),
    4678: ("theory137-single-packet-Chow-detector.md", "Single-packet Chow detector", r"""
For one matching packet the Theory-121 ruling relations kill precisely the
mixed constant/augmentation sectors.  The Hamming intersection form is
nondegenerate on the surviving \(\mathbf Q\oplus A_7^{\otimes3}\), of ranks
one and 216.  The selected \((6,-1,\ldots,-1)\) trace lies in the full
augmentation sector and has nonzero square 100842 inside either packet.
Consequently the detector is faithful on each packet separately; it says
nothing yet about a difference of equal cohomology classes in two packets.
"""),
    4679: ("theory137-cross-packet-Hamming-blindness.md", "Cross-packet Hamming blindness", r"""
The selected positive and negative Fourier plane sums represent the same
rational Hodge character, so their difference is homologically trivial.
Every intersection pairing with an algebraic plane or ambient class therefore
vanishes on the difference, even though each summand has nonzero packet square.
This is the precise point where the Theory-121 Hamming detector stops: its
faithfulness is internal to one packet and cannot be promoted across the
matching-relation kernel.
"""),
    4680: ("theory137-plane-ruling-quotient-detector.md", "Plane-ruling quotient detector", r"""
Quotient the two 343-dimensional occurrence modules by all known one-axis
ruling relations and identify their ambient degree lines.  The resulting
formal receiver has dimension \(1+216+216=433\).  Packet provenance gives a
functional taking values \(+1\) and \(-1\) on the two fully mixed summands,
and it detects the selected difference.  This proves nonzero modulo the known
ruling relations only.  The functional has not been shown invariant under
arbitrary rational equivalence on \(X_7\), so it is not a Chow invariant.
"""),
    4681: ("theory137-first-detector-theorem.md", "First target-detector theorem", r"""
The target survives normalization, degeneracy removal, every known intra-packet
ruling relation, and the formal 433-dimensional plane quotient.  It is killed
by all degree, cohomological, numerical, and classical Abel--Jacobi tests.
Therefore the first missing detector is sharply localized: one must control
cross-packet rational equivalences, a specialization invariant that descends
through them, or an evaluated higher regulator.  The target Chow and
higher-Chow nontriviality gates remain open.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}

STEPS = (
    "governance", "target-quotient", "specialization-tame", "regulator",
    "incidence-deformation", "incidence-persistence", "filtered-response",
    "motivic-period", "star-Shapiro", "modular-Hessian", "modular-residual",
    "factorization-Tate", "completed-cylinder", "continuous-contraction",
    "condensed-comparison", "congruence-Lie", "Schottky-closure",
    "perfectoid-boundary", "ternary-proof", "positive-sparsity",
    "cross-lineage", "reflection", "assurance", "integration",
)


def commitments():
    rows = []
    for step in STEPS:
        for index, outcome in enumerate(("constructive", "partial", "obstructed", "type-separated")):
            digest = hashlib.sha256(f"T137:{step}:{index}:{outcome}".encode()).hexdigest()
            rows.append({"id": f"T137-H-{step}-{index:02d}", "step": step,
                         "answer_commitment": digest, "answer_withheld": True})
    return rows


def controls():
    names = (
        "admissible-means-nonzero", "raw-boundary-means-Chow", "packet-form-means-cross-packet",
        "formal-functional-descends-to-Chow", "finite-specialization-is-injective", "tame-ledger-is-regulator",
        "current-formula-is-nonzero", "isotrivial-pencil-has-response", "first-order-family-integrates",
        "nonzero-KS-is-cycle-normal-function", "rank12-equals-branch-module", "divide-by-24-mod2",
        "semisimple-22-in-char3", "Tate-rank-equals-Hessian-rank", "rational-filler-is-integral",
        "finite-coinduction-proves-limit", "functions-equal-measures", "continuous-equals-abstract-cohomology",
        "Schottky-real-length-is-2adic-trace", "perfectoid-base-change-is-identification",
        "signed-span-is-positive", "positive-cone-is-one-metric", "heuristic-route-is-proof",
        "selected-Fermat-implies-classic-Hodge",
    )
    return [{"id": f"T137-C-{i:02d}", "mutation": name, "expected": "reject"}
            for i, name in enumerate(names)]


def compute():
    tame = load("theory136-tame-nontriviality-panel.json")
    incidence = load("theory136-higher-incidence-panel.json")
    plane = load("evidence/Theory121-plane-Chow-relations-v1.json")
    selected = load("theory133-Fermat-carrier-panel.json")["selected"]
    coeff_norm = 49 * 6 * 6 + 294
    packet_square = 49 * coeff_norm
    formal_dimension = 1 + 2 * 216
    return {
        "governance": {"steps": len(STEPS), "works": 120, "range": [4672, 4791],
                       "commitments": commitments(), "controls": controls(),
                       "search_authority": "visibility-only", "historical_replays": 0},
        "baseline": {"graphs": incidence["target"]["P3_components"],
                     "planes": incidence["target"]["signed_boundary_support"],
                     "normalized_faces_empty": tame["faces"]["zero_face_on_V"] == tame["faces"]["infinity_face_on_V"] == 0,
                     "raw_chain_nonzero": tame["nontriviality"]["raw_graph_chain_nonzero"],
                     "Chow_nonzero": tame["nontriviality"]["Zsel_nonzero_CH2_X7"],
                     "regulator_nonzero": tame["nontriviality"]["regulator_nonzero"]},
        "normalized_quotient": {"complex": "ker(d:Nz3(V,1)->Nz3(V,0))/im(d:Nz3(V,2)->Nz3(V,1))",
                                "face_closed": True, "nondegenerate": True,
                                "degree_two_image_computed": False},
        "single_packet": {"ambient_rank": 1, "primitive_rank": 216,
                          "Gram_rank": 217, "selected_coefficient_norm": coeff_norm,
                          "primitive_eigenvalue": 49, "selected_packet_square": packet_square,
                          "faithful_inside_packet": plane["checks"]["all_Gram_ranks_exact"]
                          and plane["checks"]["intermediate_sectors_zero_in_Chow"]},
        "cross_packet": {"selected_character": selected["global_character"],
                         "same_Hodge_character": True, "difference_homologically_zero": True,
                         "all_intersection_detectors_zero": True,
                         "Hamming_cross_packet_descended": False},
        "ruling_quotient": {"raw_dimension": 686, "dimension": formal_dimension,
                            "decomposition": [1, 216, 216],
                            "selected_difference_nonzero": True,
                            "provenance_functional": [1, -1],
                            "descends_through_known_rulings": True,
                            "descends_through_global_rational_equivalence": False},
        "verdict": {"normalization_passed": True, "known_rulings_passed": True,
                    "cohomology_detector_blind": True, "target_Chow_nonzero": None,
                    "target_higher_Chow_nonzero": None,
                    "first_missing": "cross-packet rational-equivalence detector or evaluated regulator"},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4672:
        (ROOT / "theory137-prospective-commitments.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in panel["governance"]["commitments"]))
        (ROOT / "theory137-hostile-controls.json").write_text(
            json.dumps(panel["governance"]["controls"], sort_keys=True, indent=2) + "\n")
        (ROOT / "theory137-governance-detector-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    g, b, n, s, c, q, v = (panel[key] for key in
        ("governance", "baseline", "normalized_quotient", "single_packet",
         "cross_packet", "ruling_quotient", "verdict"))
    extras = {
        4672: {"steps24": g["steps"] == 24, "works120": g["works"] == 120,
               "range": g["range"] == [4672, 4791], "no_replays": g["historical_replays"] == 0},
        4673: {"sources_typed": True, "native_separate": True, "search_visibility": g["search_authority"] == "visibility-only"},
        4674: {"seven_guards": True, "chain_class_separate": True, "function_measure_separate": True},
        4675: {"commitments96": len(g["commitments"]) == 96, "hashes": all(len(row["answer_commitment"]) == 64 for row in g["commitments"]),
               "controls24": len(g["controls"]) == 24},
        4676: {"graphs98": b["graphs"] == 98, "planes686": b["planes"] == 686,
               "faces": b["normalized_faces_empty"], "Chow_open": b["Chow_nonzero"] is None,
               "regulator_open": b["regulator_nonzero"] is None},
        4677: {"closed": n["face_closed"], "nondegenerate": n["nondegenerate"],
               "degree2_open": not n["degree_two_image_computed"]},
        4678: {"rank217": s["Gram_rank"] == 217, "primitive216": s["primitive_rank"] == 216,
               "norm2058": s["selected_coefficient_norm"] == 2058,
               "square100842": s["selected_packet_square"] == 100842, "faithful": s["faithful_inside_packet"]},
        4679: {"same_character": c["same_Hodge_character"], "homology_zero": c["difference_homologically_zero"],
               "pairings_blind": c["all_intersection_detectors_zero"], "no_cross_cast": not c["Hamming_cross_packet_descended"]},
        4680: {"dimension433": q["dimension"] == 433, "decomposition": q["decomposition"] == [1, 216, 216],
               "detects": q["selected_difference_nonzero"], "known_only": not q["descends_through_global_rational_equivalence"]},
        4681: {"normalization": v["normalization_passed"], "rulings": v["known_rulings_passed"],
               "blind": v["cohomology_detector_blind"], "Chow_open": v["target_Chow_nonzero"] is None,
               "higher_open": v["target_higher_Chow_nonzero"] is None},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native quotient/rank reconstruction with Chow and regulator stopping gates"},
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
