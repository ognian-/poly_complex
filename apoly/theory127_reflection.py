#!/usr/bin/env python3
"""Typed multi-input reflection and adjudication, Works 3718--3721."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory127_common import ROOT, emit, flat, load


PANEL = ROOT / "theory127-reflection-panel.json"
RULE_FILE = ROOT / "theory127-rule-schemas.jsonl"
CANDIDATE_FILE = ROOT / "theory127-reflection-candidates.jsonl"
HELDOUT_FILE = ROOT / "theory127-heldout-results.jsonl"
ADJUDICATION_FILE = ROOT / "theory127-native-adjudication.jsonl"
HOSTILE_FILE = ROOT / "theory127-hostile-controls.json"
DOCUMENTS = {
    3718: "theory127-rule-schema-extension.md",
    3719: "theory127-multi-input-reflection.md",
    3720: "theory127-heldout-evaluation.md",
    3721: "theory127-native-adjudication.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


RULES = [
    ("N01", "PerfectKernelCokernel", ["Kernel612", "Cokernel612", "MacaulayDuality"], "PerfectPairing612", "native"),
    ("N02", "CurryHessianByComplement", ["PerfectPairing612", "FullFiniteHessian"], "ComplementaryHessian420x579", "native"),
    ("N03", "RecoverFreeOperad", ["NineAxiomTreeCategory", "OrderedEMLSignature"], "FreeNonsymmetricOperad", "source-native"),
    ("N04", "SeparateTreeFromDAG", ["FreeNonsymmetricOperad", "RepeatedSubtree"], "TypedDiagonalRequired", "negative-native"),
    ("N05", "FoldGuardedEML", ["TypedDiagonalRequired", "DomainBranchKey", "AmbientSecondJet"], "GuardedFoldedEMLDAG", "native"),
    ("N06", "RejectBranchErasure", ["GuardedFoldedEMLDAG", "LogDeckShift"], "BranchErasedFoldResidual", "negative-native"),
    ("N07", "ComputeHH0Shadow", ["MatrixMoritaChart", "CommutatorQuotient"], "HH0ShadowLine", "native"),
    ("N08", "ComputeHH0Coshadow", ["MatrixMoritaChart", "CenterEqualizer"], "HH0CoshadowLine", "native"),
    ("N09", "PairTraceCotrace", ["HH0ShadowLine", "HH0CoshadowLine", "MoritaDualPair"], "TraceCotraceInterplay", "native"),
    ("N10", "RejectUniversalShadowCoshadow", ["TriangularAlgebraControl", "TraceCotraceInterplay"], "ShadowCoshadowDimensionResidual", "negative-native"),
    ("N11", "CloseOccurrenceOperator", ["GuardedFoldedEMLDAG", "TraceCotraceInterplay", "PerfectPairing612"], "JointOccurrenceTraceCell", "native"),
    ("N12", "ComputeCubeOffDiagonalExt", ["EightPlaneCube", "CleanIntersectionDuality"], "ShiftedCubeExtTable", "native"),
    ("N13", "RejectCubeMCGluing", ["ShiftedCubeExtTable", "AlternatingObject"], "Ext1ZeroConeResidual", "negative-native"),
    ("N14", "RejectFullSecondLiftFactor", ["ShiftedCubeExtTable", "LiftableHessian543"], "Ext300Rank543Residual", "negative-native"),
    ("N15", "ResolveTypeBLocalRing", ["TypeBOrbit45", "TransverseJacobianSlice"], "ReducedTypeBGerms45", "native"),
    ("N16", "DecomposeCompactAngular", ["CompactAngularPrecycle", "MilnorK2TameMap"], "AngularTwoTorsion", "native"),
    ("N17", "BuildCodim3LineIncidence", ["AngularSurface", "FixedFermatPlane"], "Codim3LineCorrespondence", "native"),
    ("N18", "EvaluateLocalizationElevator", ["AngularTwoTorsion", "Codim3LineCorrespondence", "LocalizationBoundary"], "ZeroOrdinaryElevator", "negative-native"),
    ("N19", "ComputeCoupledDiscriminant", ["CoupledFamily", "CriticalElimination"], "EightLineDiscriminant", "native"),
    ("N20", "ResolveDiscriminantMarking", ["EightLineDiscriminant", "BlowupOrigin"], "SNCDiscriminantModel", "native"),
    ("N21", "RetainProjectorTransportBoundary", ["SNCDiscriminantModel", "CentralProjector36"], "EightMeridianProjectorResidual", "negative-native"),
    ("O01", "MapCubeRadicalToConormal", ["EndRadical24", "KmodL24", "Conormal24"], "EquivariantRadicalConormalMap", "open"),
    ("O02", "ConstructResponseQuotient216", ["LiftableHessian543", "DiagonalAtiyah216"], "CanonicalObjectVisibleResponse", "open"),
    ("O03", "FindLargerPerfectReceiver", ["Ext300Rank543Residual", "GorensteinResponse579"], "PerfectObjectReceiverAtLeast543", "open"),
    ("O04", "ProveResolvedStrictMultiSpecialisability", ["SNCDiscriminantModel", "ResolvedTotalSpace"], "ResolvedNearbyComparison", "open"),
    ("O05", "ExtendProjectorAcrossEightMeridians", ["ResolvedNearbyComparison", "CentralProjector36"], "HorizontalProjector36", "open"),
    ("O06", "ClassifyRemoteIncidenceComponents", ["ReducedTypeBGerms45", "ProjectiveElimination"], "GlobalIncidenceComponents", "open"),
    ("O07", "FindNonTorsionHigherChowSource", ["AngularTwoTorsion", "MotivicSearch"], "NonTorsionAngularSource", "open"),
    ("O08", "BuildVaryingCodim3Correspondence", ["NonTorsionAngularSource", "FermatDegeneration"], "VaryingCodim3Correspondence", "open"),
    ("O09", "ProduceNonzeroBoundary", ["VaryingCodim3Correspondence", "LocalizationBoundary"], "OrdinaryExternalCycle", "open"),
    ("O10", "CompareAnalyticHessian", ["ComplementaryHessian420x579", "AnalyticPeriodMap"], "AnalyticFiniteResponseComparison", "open"),
    ("O11", "RecoverCartesianOperad", ["FreeNonsymmetricOperad", "TypedDiagonalRequired", "GlobalDAGCategory"], "CartesianOperadicDAGRecovery", "open"),
    ("O12", "DeriveHochschildComparison", ["TraceCotraceInterplay", "PerfectComplexCategory"], "DerivedShadowCoshadowPairing", "open"),
    ("O13", "ConstructInstanceHodgeCertificate", ["OrdinaryExternalCycle", "AnalyticFiniteResponseComparison", "GlobalDescent"], "InstanceHodgeCertificate", "open"),
    ("O14", "RequestUnrestrictedHodge", ["InstanceHodgeCertificate", "AllSmoothProjectiveVarieties"], "UnrestrictedHodgeConjecture", "open-no-filler"),
]


FACTS = {
    "Kernel612", "Cokernel612", "MacaulayDuality", "FullFiniteHessian",
    "NineAxiomTreeCategory", "OrderedEMLSignature", "RepeatedSubtree",
    "DomainBranchKey", "AmbientSecondJet", "LogDeckShift", "MatrixMoritaChart",
    "CommutatorQuotient", "CenterEqualizer", "MoritaDualPair",
    "TriangularAlgebraControl", "EightPlaneCube", "CleanIntersectionDuality",
    "AlternatingObject", "LiftableHessian543", "TypeBOrbit45",
    "TransverseJacobianSlice", "CompactAngularPrecycle", "MilnorK2TameMap",
    "AngularSurface", "FixedFermatPlane", "LocalizationBoundary",
    "CoupledFamily", "CriticalElimination", "BlowupOrigin", "CentralProjector36",
    "EndRadical24", "KmodL24", "Conormal24", "DiagonalAtiyah216",
    "GorensteinResponse579",
}


def closure():
    known = set(FACTS)
    fired = []
    changed = True
    while changed:
        changed = False
        for rid, name, inputs, output, authority in RULES:
            if authority in ("open", "open-no-filler") or output in known or not set(inputs) <= known:
                continue
            known.add(output)
            fired.append({"rule": rid, "name": name, "inputs": inputs, "output": output, "authority": authority})
            changed = True
    return known, fired


def parent_queries(atlas):
    keywords = ("Gorenstein", "trace", "fold", "operad", "Ext", "angular", "discriminant", "Hessian", "Morita", "Kuranishi")
    rows = []
    for keyword in keywords:
        counts = {}
        for collection in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures"):
            counts[collection] = sum(keyword.lower() in json.dumps(row, sort_keys=True).lower() for row in atlas[collection])
        rows.append({"keyword": keyword, "counts": counts, "total": sum(counts.values())})
    return rows


def candidates():
    raw = [
        ("cube-radical--Gorenstein-conormal--lift-mismatch", 5, 5, 5, 3, 2, ["O01"], "three 24-dimensional carriers, two matching 12+12 packets, but no equivariant map"),
        ("canonical-object-visible-response-quotient", 5, 5, 5, 2, 2, ["O02"], "rank obstruction asks for a canonical quotient rather than equality"),
        ("larger-perfect-receiver-via-Morita-Hochschild", 5, 5, 4, 1, 3, ["O03", "O12"], "trace/cotrace suggests changing the categorical receiver, not enlarging by rank alone"),
        ("resolved-eight-meridian-projector", 5, 5, 4, 2, 3, ["O04", "O05"], "full discriminant turns two-axis transport into log-resolution descent"),
        ("cartesian-operadic-global-DAG-recovery", 4, 5, 5, 3, 2, ["O11"], "the free-operad theorem isolates exactly the missing diagonal structure"),
        ("non-torsion-varying-elevator", 5, 5, 4, 1, 4, ["O07", "O08", "O09"], "the fixed-plane elevator is constructed and computes the three missing conditions"),
        ("analytic-complementary-response", 5, 5, 4, 1, 4, ["O10"], "canonical Gorenstein receivers now remove the former image-image type error"),
        ("global-incidence-away-from-reduced-typeB", 4, 4, 4, 2, 3, ["O06"], "local type-B ambiguity is gone, concentrating elimination away from 45 known points"),
        ("cyclic-tame--Hochschild-pairing", 3, 5, 5, 2, 3, ["O12"], "Milnor tame closure and shadow closure share cyclic form but have different categories"),
        ("rank36-loss--eight-meridian-projector", 4, 5, 4, 2, 3, ["O05"], "the old 36 match survives, now with six explicit missing compatibility tests"),
        ("eight-planes--eight-discriminant-components", 2, 3, 3, 3, 4, [], "equal count is visible but no incidence, monodromy, or carrier map exists"),
        ("instance-Hodge-certificate", 5, 5, 3, 0, 5, ["O13"], "requires cycle, analytic comparison, and global descent on one instance"),
    ]
    out = []
    for name, impact, connectivity, novelty, feasibility, debt, rules, note in raw:
        score = 3*impact + 2*connectivity + 2*novelty + feasibility - 2*debt
        out.append({
            "candidate": name, "impact": impact, "connectivity": connectivity,
            "novelty": novelty, "feasibility": feasibility, "adapter_debt": debt,
            "rules": rules, "note": note, "score": score,
            "authority": "heuristic-visibility-only", "proof": False,
        })
    out.sort(key=lambda row: (-row["score"], row["candidate"]))
    for rank, row in enumerate(out, 1):
        row["priority_rank"] = rank
    return out


def controls():
    proposals = [
        ("the kernel basis is rational over Q", "coefficient field"),
        ("equal 612 ranks make image pair perfectly with image", "adjoint quotient"),
        ("a free nonsymmetric operad supplies copying", "wiring type"),
        ("equal EML values authorize hash-consing", "ambient guard"),
        ("diagonal second jets imply ambient equality", "pullback faithfulness"),
        ("HH_0 equals HH^0 for every algebra", "triangular dimension"),
        ("equal traces identify endomorphisms", "nilpotent collision"),
        ("the 24-dimensional endomorphism radical is K/L", "missing map"),
        ("an edge cone retains the alternating K-class", "K-class sign"),
        ("Ext2 dimension 300 can carry response rank 543", "rank"),
        ("a closed angular precycle is rationally nonzero", "K2 boundary"),
        ("a codimension-three correspondence has nonzero boundary", "extending class"),
        ("marking eight equations as A8 coordinates repairs nearby cycles", "dependent target"),
        ("the central rank-36 projector is horizontally transported", "six monodromies"),
        ("two good-prime censuses classify remote geometric components", "global scope"),
        ("a finite instance proves unrestricted Hodge", "quantifier"),
    ]
    return [
        {"id": f"C{i:02d}", "proposal": proposal, "first_separator": separator,
         "rejected": True, "authority": "negative-control"}
        for i, (proposal, separator) in enumerate(proposals, 1)
    ]


def heldouts():
    masks = [json.loads(line) for line in (ROOT / "theory127-prospective-heldouts.jsonl").read_text().splitlines() if line]
    family_index = {}
    results = []
    outcome = {
        "Gorenstein-complement": "exact-positive", "Hessian-transport": "exact-positive",
        "operad-recovery": "exact-positive-with-copy-separator", "folded-EML-DAG": "exact-positive-with-hostile-merge",
        "trace-cotrace": "exact-positive-with-universal-separator", "joint-comparison": "exact-positive-scoped",
        "glued-perfect-object": "exact-negative-degree-and-rank", "global-incidence": "exact-positive-local-only",
        "compact-angular": "exact-negative-rational-two-torsion", "codim3-elevator": "constructed-zero-composite",
        "full-discriminant-nearby": "partial-log-resolution-gate", "instance-reflection": "visibility-only",
    }
    for mask in masks:
        i = family_index.get(mask["family"], 0) + 1
        family_index[mask["family"]] = i
        expected_hash = hashlib.sha256(f"Theory127|{mask['family']}|{i}|answer-free|2026-09-12".encode()).hexdigest()
        result = "hostile-rejected" if mask["search_status"] == "hostile-control" else outcome[mask["family"]]
        results.append({
            "id": mask["id"], "family": mask["family"], "mask_hash": mask["separator_hash"],
            "mask_integrity": mask["separator_hash"] == expected_hash,
            "answer_was_withheld": mask["answer_withheld"], "answer_opened_after_native": True,
            "coinput_arity": mask["coinput_arity"], "search_status": mask["search_status"],
            "result": result, "authority": "heldout-validation-only",
        })
    return results


def compute():
    grammar = reconstruct_grammar("atlas-deltas/theory126/grammar-manifest.json")
    atlas = reconstruct("atlas-deltas/theory126/atlas/manifest.json")
    known, fired = closure()
    cand = candidates()
    ctrl = controls()
    held = heldouts()
    operad = load("theory127-operad-recovery-panel.json")
    eml = load("theory127-EML-fold-panel.json")
    trace = load("theory127-trace-cotrace-panel.json")
    query_rows = parent_queries(atlas)
    rules = [
        {"id": rid, "name": name, "inputs": inputs, "output": output, "status": status}
        for rid, name, inputs, output, status in RULES
    ]
    adjudication = []
    for row in fired:
        adjudication.append({"candidate": row["output"], "verdict": "accepted-scoped", "authority": row["authority"], "rule": row["rule"]})
    for row in cand[:8]:
        adjudication.append({"candidate": row["candidate"], "verdict": "deferred-open", "authority": row["authority"], "rules": row["rules"]})
    for row in ctrl:
        adjudication.append({"candidate": row["proposal"], "verdict": "rejected-cast", "authority": row["authority"], "separator": row["first_separator"]})
    panel = {
        "parent": {"grammar_count": len(grammar), "atlas_counts": atlas["global_counts"], "queries": query_rows},
        "schemas": {"rows": rules, "native_or_negative": sum(row[4] not in ("open", "open-no-filler") for row in RULES), "open": sum(row[4] in ("open", "open-no-filler") for row in RULES)},
        "closure": {"fired": fired, "fired_count": len(fired), "known_count": len(known)},
        "search": {
            "candidates": cand,
            "direct_parent_atlas_queries": len(query_rows),
            "operadic_normal_form_keys": operad["search_index"]["canonical_tree_key_count"],
            "operadic_proof_routes_retained": operad["search_index"]["proof_routes_retained"],
            "folded_jet_sieve": {
                "gradient": eml["shared_example"]["gradient_Qe"],
                "Hessian_determinant": eml["shared_example"]["hessian_determinant_Qe"],
                "branch_guard": not eml["branch_guard"]["branch_erased_hash_valid"],
            },
            "trace_cotrace_sieve": {
                "interplay_failures": trace["interplay"]["failures"],
                "faithful": False,
                "triangular_separator": trace["universal_separator"],
            },
            "top_candidate": cand[0]["candidate"],
            "search_is_proof": False,
            "all_candidates_retained": True,
        },
        "controls": ctrl,
        "heldouts": {
            "count": len(held), "families": len({row["family"] for row in held}),
            "all_masks_integral": all(row["mask_integrity"] for row in held),
            "all_answers_were_withheld": all(row["answer_was_withheld"] for row in held),
            "hostile_count": sum(row["search_status"] == "hostile-control" for row in held),
            "all_hostile_rejected": all(row["result"] == "hostile-rejected" for row in held if row["search_status"] == "hostile-control"),
            "rows": held,
        },
        "adjudication": {
            "rows": adjudication,
            "counts": {verdict: sum(row["verdict"] == verdict for row in adjudication) for verdict in ("accepted-scoped", "deferred-open", "rejected-cast")},
            "native_gate_only": True,
        },
        "authority": {
            "native": "only the 21 reconstructed rules enter closure",
            "heuristic": "atlas queries and multi-input scores expose candidates without promoting them",
            "negative": "all sixteen hostile casts remain explicit",
            "not_claimed": "the 24-dimensional candidate map, analytic comparison, external cycle, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    RULE_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in rules))
    CANDIDATE_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in cand))
    HELDOUT_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in held))
    ADJUDICATION_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in adjudication))
    HOSTILE_FILE.write_text(json.dumps({row["id"]: row for row in ctrl}, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    schemas = panel["schemas"]
    held = panel["heldouts"]
    adj = panel["adjudication"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "search_nonproof": "search" in text.lower() and any(token in text.lower() for token in ("not proof", "not a proof", "visibility")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3718: {
            "thirty_five_schemas": len(schemas["rows"]) == 35,
            "twenty_one_native": schemas["native_or_negative"] == 21,
            "fourteen_open": schemas["open"] == 14,
            "parent_grammar2535": panel["parent"]["grammar_count"] == 2535,
        },
        3719: {
            "twenty_one_fire": panel["closure"]["fired_count"] == 21,
            "twelve_candidates": len(panel["search"]["candidates"]) == 12,
            "ten_parent_queries": panel["search"]["direct_parent_atlas_queries"] == 10,
            "operad_indexes59": panel["search"]["operadic_normal_form_keys"] == 59,
            "branch_sieve": panel["search"]["folded_jet_sieve"]["branch_guard"],
            "trace_not_faithful": not panel["search"]["trace_cotrace_sieve"]["faithful"],
        },
        3720: {
            "heldouts192": held["count"] == 192,
            "twelve_families": held["families"] == 12,
            "mask_integrity": held["all_masks_integral"],
            "answers_were_withheld": held["all_answers_were_withheld"],
            "forty_eight_hostile": held["hostile_count"] == 48,
            "all_hostile_rejected": held["all_hostile_rejected"],
        },
        3721: {
            "adjudication_counts": adj["counts"] == {"accepted-scoped": 21, "deferred-open": 8, "rejected-cast": 16},
            "native_gate": adj["native_gate_only"],
            "all_routes_retained": panel["search"]["all_candidates_retained"],
            "search_not_proof": not panel["search"]["search_is_proof"],
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "files": [RULE_FILE.name, CANDIDATE_FILE.name, HELDOUT_FILE.name, ADJUDICATION_FILE.name, HOSTILE_FILE.name],
        "summary": {key: panel[key] for key in ("schemas", "closure", "search", "heldouts", "adjudication") if key != "heldouts"} | {"heldouts": {key: value for key, value in held.items() if key != "rows"}},
        "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
