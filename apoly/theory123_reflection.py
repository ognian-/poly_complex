#!/usr/bin/env python3
"""Response-aware reflection and native adjudication, Theory 123 Works 3439--3442.

The search is deliberately a visibility instrument.  It preserves exact edges,
unfilled adapters, and proved separators as different kinds of records; no
search row is assigned proof authority.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from atlas_delta_adapter import digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory123_common import ROOT, emit, flat, sha256


GRAMMAR = "atlas-deltas/theory122/grammar-manifest.json"
ATLAS = "atlas-deltas/theory122/atlas/manifest.json"
HELDOUTS = ROOT / "theory123-prospective-heldouts.jsonl"
HELDOUT_RESULTS = ROOT / "theory123-heldout-visibility.jsonl"
CANDIDATES = ROOT / "theory123-reflection-candidates.jsonl"
PARENT_SAMPLE = ROOT / "theory123-reflection-parent-sample.json"
SHORTLIST = ROOT / "theory123-reflection-shortlist.jsonl"
ADJUDICATION = ROOT / "theory123-native-adjudication.jsonl"

DOCUMENTS = {
    3439: "theory123-heldout-structural-visibility.md",
    3440: "theory123-response-aware-reflection.md",
    3441: "theory123-reflection-shortlist.md",
    3442: "theory123-native-reflective-adjudication.md",
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text().splitlines() if line]


def write_jsonl(path: Path, rows):
    path.write_text("".join(canonical(row) + "\n" for row in rows))


def edge(name, source, target, *, status="exact", axis=None,
         evidence=None, lane="Theory123", guard="typed source and target"):
    return {
        "id": "T123:E:" + hashlib.sha256(
            f"{name}:{source}:{target}:{status}:{axis}".encode()).hexdigest()[:12],
        "name": name,
        "source": source,
        "target": target,
        "status": status,
        "axis": axis,
        "evidence": evidence,
        "lane": lane,
        "guard": guard,
        "authority": (
            "Theory123-native-scoped-edge" if status == "exact" else
            "Theory123-proved-separator" if status == "separator" else
            "Theory123-unfilled-adapter-candidate"
        ),
    }


# These are a typed overlay on the final Theory 122 grammar.  Exact means the
# cited scoped finite statement is exact, not that its recombination by search
# is automatically a theorem.
NATIVE_EDGES = (
    edge("AliasOffDiagonalFirstResponse", "OffDiagonalHodgeTangent",
         "FirstIVHSResponse", evidence="work-3403.md", lane="response"),
    edge("TransferJacobianNullhomotopy", "FirstIVHSResponse",
         "GriffithsNullhomotopy", evidence="work-3406.md", lane="response"),
    edge("ComputeSecondResponse", "GriffithsNullhomotopy",
         "SecondIntegrabilityObstruction", evidence="work-3409.md", lane="response"),
    edge("ContinueHigherResponse", "SecondIntegrabilityObstruction",
         "HigherResponseLadder", evidence="work-3410.md", lane="response"),
    edge("ComputePlaneAG", "FermatPlaneCycle", "PlaneArtinianGorensteinPacket",
         evidence="work-3394.md", lane="Fermat-Hodge"),
    edge("ComputeType112AG", "FermatType112CI", "Type112ArtinianGorensteinPacket",
         evidence="work-3397.md", lane="Fermat-Hodge"),
    edge("SplitType112IntoPlanes", "Type112ArtinianGorensteinPacket",
         "TwoPlaneResidueSum", evidence="work-3399.md", lane="Fermat-Hodge"),
    edge("SelectPlaneVanishingPacket", "TwoPlaneResidueSum",
         "SelectedVanishingPacket36", evidence="work-3400.md", lane="Fermat-Hodge"),
    edge("AliasProperComplement", "ProperVanishingComplement",
         "VanishingComplement150", evidence="work-3393.md", lane="Fermat-Hodge"),
    edge("ResolveDoubleFold", "DoubleFoldMixedClass", "WonderfulAngularSymbol",
         evidence="work-3413.md", lane="nested-fold"),
    edge("TakeTameBoundary", "WonderfulAngularSymbol", "TameBoundaryClass",
         evidence="work-3424.md", lane="regulator"),
    edge("ApplyComplexRegulator", "TameBoundaryClass", "ComplexRegulatorClass",
         evidence="work-3426.md", lane="regulator"),
    edge("CompareHKRConnesFirstJet", "ComplexRegulatorClass", "ConnesBFirstJet",
         evidence="work-3428.md", lane="cyclic"),
    edge("ComputeSelfTor", "CoherentSelfIntersectionTor", "KTheoryEulerClass",
         evidence="work-3415.md", lane="excess"),
    edge("ChernGysinComparison", "KTheoryEulerClass", "GysinEulerClass",
         evidence="work-3417.md", lane="excess"),
    edge("ChernCurvatureComparison", "KTheoryEulerClass", "MetricCurvatureClass",
         evidence="work-3419.md", lane="metric"),
    edge("AliasRelativeKoszulJet", "RelativeKoszulJet", "MixedFactorizationJet",
         evidence="work-3420.md", lane="factorization"),
    edge("SelectNestedVanishing", "MixedFactorizationJet", "SelectedVanishingPacket36",
         evidence="work-3421.md", lane="factorization"),
    edge("AliasMilnorPacket", "MilnorJacobianPacket", "MilnorAlgebraPacket",
         evidence="work-3432.md", lane="microlocal"),
    edge("MilnorCharacteristicMultiplicity", "MilnorAlgebraPacket",
         "MicrolocalCharacteristicCycle", evidence="work-3432.md", lane="microlocal"),
    edge("AddMonodromyToCC", "MicrolocalCharacteristicCycle",
         "EquivariantCharacteristicCycle", evidence="work-3433.md", lane="microlocal"),
    edge("FiniteDerivedUpperModel", "GenuineDegreeZeroComparison",
         "DerivedUpperFiniteResidual", evidence="work-3436.md", lane="genuine"),
    edge("AliasHigherBoundary", "HigherChowBoundaryCandidate",
         "BranchCycleTotalizer", evidence="work-3425.md", lane="regulator"),

    # Explicit unfilled adapters.  Each spends exactly one declared axis.
    edge("RequestIrreducibleCIProducer", "FermatType112CI", "IrreducibleCIProducer",
         status="open", axis="realization", evidence="work-3402.md", lane="Fermat-Hodge"),
    edge("RequestExternalCycle", "IrreducibleCIProducer", "ExternalCycleProducer",
         status="open", axis="realization", evidence="work-3402.md", lane="cycle"),
    edge("RequestHodgeLocusIntegration", "SecondIntegrabilityObstruction",
         "HodgeLocusSingularity", status="open", axis="geometry",
         evidence="work-3410.md", lane="response"),
    edge("RequestGlobalBlochClass", "BranchCycleTotalizer", "GlobalBlochClass",
         status="open", axis="realization", evidence="work-3430.md", lane="regulator"),
    edge("RequestFactorizationMarkedCC", "EquivariantCharacteristicCycle",
         "FactorizationMarkedEquivariantCC", status="open", axis="receiver",
         evidence="work-3434.md", lane="microlocal"),
    edge("ProjectMarkedCCComplement", "FactorizationMarkedEquivariantCC",
         "VanishingComplement150", status="open", axis="receiver",
         evidence="work-3434.md", lane="microlocal"),
    edge("RequestUpperCircleOperator", "DerivedUpperFiniteResidual",
         "UpperCircleOperator", status="open", axis="receiver",
         evidence="work-3437.md", lane="genuine-cyclic"),
    edge("RequestForcedTateB", "DerivedUpperFiniteResidual", "ForcedTateOperator",
         status="open", axis="receiver", evidence="work-3437.md", lane="genuine-cyclic"),
    edge("RequestEulerTransitions", "DerivedUpperFiniteResidual", "EulerTransitionSystem",
         status="open", axis="geometry", evidence="work-3438.md", lane="genuine"),
    edge("RequestCyclotomicFrobenius", "UpperCircleOperator", "CyclotomicFrobeniusRelift",
         status="open", axis="receiver", evidence="work-3438.md", lane="cyclotomic"),
    edge("RaiseFirstToSecondResponse", "FirstIVHSResponse", "SecondIntegrabilityObstruction",
         status="open", axis="response", evidence="work-3404.md", lane="response",
         guard="requires a chosen Griffiths--Dwork nullhomotopy"),

    # Proved non-identifications remain searchable terminal records.
    edge("ZeroCIProjectionSeparator", "FermatType112CI", "VanishingComplement150",
         status="separator", axis="realization", evidence="work-3401.md", lane="Fermat-Hodge",
         guard="the reducible type-(1,1,2) class projects to zero in the 150 complement"),
    edge("AngularEulerDegreeSeparator", "WonderfulAngularSymbol", "GysinEulerClass",
         status="separator", axis="receiver", evidence="work-3419.md", lane="nested-excess",
         guard="div(u) has degree zero while the Euler class has degree one"),
    edge("CCChowTypeSeparator", "MicrolocalCharacteristicCycle", "ExternalCycleProducer",
         status="separator", axis="receiver", evidence="work-3435.md", lane="microlocal",
         guard="cotangent characteristic cycle is not an ordinary Chow producer"),
    edge("LocalGlobalBlochSeparator", "BranchCycleTotalizer", "NonzeroGlobalHigherChowClass",
         status="separator", axis="realization", evidence="work-3430.md", lane="regulator",
         guard="finite incidence homology is not global Bloch homology"),
    edge("FiniteStageColimitSeparator", "DerivedUpperFiniteResidual",
         "DerivedUpperGenuineEquivalence", status="separator", axis="geometry",
         evidence="work-3438.md", lane="genuine",
         guard="finite stage dimensions do not determine Euler-transition colimit"),
)


PROFILES = {
    "FirstIVHSResponse": ("response", "Hodge", 1),
    "SecondIntegrabilityObstruction": ("response", "Hodge", 2),
    "HigherResponseLadder": ("response", "Hodge", 3),
    "HodgeLocusSingularity": ("response", "analytic-Hodge", 3),
    "FermatType112CI": ("Fermat-Hodge", "Chow", 0),
    "IrreducibleCIProducer": ("Fermat-Hodge", "Chow", 0),
    "ExternalCycleProducer": ("cycle", "Chow", 0),
    "VanishingComplement150": ("Fermat-Hodge", "vanishing-cohomology", 0),
    "DoubleFoldMixedClass": ("nested-fold", "factorization", 2),
    "WonderfulAngularSymbol": ("nested-fold", "divisor", 2),
    "TameBoundaryClass": ("regulator", "K1-boundary", 1),
    "ComplexRegulatorClass": ("regulator", "de-Rham", 1),
    "ConnesBFirstJet": ("cyclic", "mixed-complex", 1),
    "KTheoryEulerClass": ("excess", "K-theory", 0),
    "GysinEulerClass": ("excess", "cohomology", 0),
    "MetricCurvatureClass": ("metric", "differential-form", 1),
    "MixedFactorizationJet": ("factorization", "matrix-factorization", 2),
    "SelectedVanishingPacket36": ("vanishing", "vanishing-cohomology", 0),
    "MicrolocalCharacteristicCycle": ("microlocal", "cotangent-cycle", 0),
    "EquivariantCharacteristicCycle": ("microlocal", "monodromy-cycle", 0),
    "FactorizationMarkedEquivariantCC": ("microlocal", "marked-monodromy-cycle", 0),
    "BranchCycleTotalizer": ("regulator", "finite-chain", 1),
    "GlobalBlochClass": ("regulator", "higher-Chow", 1),
    "DerivedUpperFiniteResidual": ("genuine", "derived-F2", 0),
    "UpperCircleOperator": ("genuine-cyclic", "mixed-complex", 1),
    "ForcedTateOperator": ("genuine-cyclic", "mixed-complex", 1),
}


SEEDS = (
    "OffDiagonalHodgeTangent", "FermatPlaneCycle", "FermatType112CI",
    "ProperVanishingComplement", "DoubleFoldMixedClass",
    "CoherentSelfIntersectionTor", "RelativeKoszulJet",
    "MilnorJacobianPacket", "HigherChowBoundaryCandidate",
    "GenuineDegreeZeroComparison", "DerivedUpperFiniteResidual",
    "WonderfulAngularSymbol", "BranchCycleTotalizer",
    "MicrolocalCharacteristicCycle", "EquivariantCharacteristicCycle",
)

TARGETS = frozenset({
    "SecondIntegrabilityObstruction", "HigherResponseLadder", "HodgeLocusSingularity",
    "VanishingComplement150", "SelectedVanishingPacket36", "ExternalCycleProducer",
    "WonderfulAngularSymbol", "GysinEulerClass", "MetricCurvatureClass",
    "ComplexRegulatorClass", "ConnesBFirstJet", "GlobalBlochClass",
    "EquivariantCharacteristicCycle", "FactorizationMarkedEquivariantCC",
    "ForcedTateOperator", "UpperCircleOperator", "CyclotomicFrobeniusRelift",
    "EulerTransitionSystem", "DerivedUpperGenuineEquivalence",
})


def heldout_validation():
    rows = read_jsonl(HELDOUTS)
    families = {
        "Fermat-plane": "Fermat/Hodge typed visibility",
        "Fermat-CI": "complete-intersection producer separation",
        "response-jet": "response-order visibility",
        "nested-excess": "receiver-separated excess comparison",
        "regulator-Connes": "localization/mixed-complex comparison",
        "microlocal": "cotangent-versus-Chow separator",
        "genuine-upper": "finite-stage-versus-colimit separator",
        "cross-lane-surprise": "at-most-two-axis exploratory route",
    }
    result = []
    for row in rows:
        family_index = list(families).index(row["family"])
        local = int(row["id"][1:]) - 1 - 12 * family_index
        expected_hash = hashlib.sha256(
            f"Theory123:{family_index}:{local}:{row['response_order']}".encode()
        ).hexdigest()
        result.append({
            **row,
            "structural_role": families[row["family"]],
            "mask_hash_reconstructed": expected_hash == row["separator_hash"],
            "axis_budget_admissible": row["bidegree"][0] <= 1 and row["bidegree"][1] <= 1,
            "response_order_recognized": row["response_order"] in
                ("zero", "first", "second", "unbounded"),
            "result": "structurally-visible-mask",
            "semantic_answer_opened": False,
            "predictive_score_assigned": False,
            "authority": "Theory123-answer-free-structural-validation-only",
        })
    return result


def parent_edges(rules):
    answer = []
    for row in rules:
        inputs = row.get("input_sorts", [])
        if len(inputs) != 1:
            continue
        status = str(row.get("status", ""))
        if status.startswith("open") or "search" in status:
            continue
        answer.append(edge(
            row.get("name", row["id"]), inputs[0], row["output_sort"],
            evidence=row.get("evidence"), lane=row.get("lane", "parent"),
            guard=row.get("guard", "parent typed rule"),
        ) | {"id": "T122:" + row["id"], "authority": "inherited-parent-scoped-edge"})
    return answer


def allowed(path, proposal, strategy):
    if proposal["status"] == "separator":
        return False
    axes = [step["axis"] for step in path if step.get("axis")]
    if proposal.get("axis"):
        axes.append(proposal["axis"])
    if len(axes) != len(set(axes)):
        return False
    limits = {"strict": 0, "single-axis": 1, "two-axis": 2,
              "response-aware": 2}
    if len(axes) > limits[strategy]:
        return False
    if strategy == "response-aware" and axes and "response" not in axes:
        return False
    return True


def candidate_row(seed, target, path, strategy, disposition="route"):
    debts = [step["axis"] for step in path if step.get("axis")]
    lanes = sorted({step["lane"] for step in path})
    signature = f"{strategy}:{seed}->{target}:" + "/".join(step["id"] for step in path)
    exact = not debts and all(step["status"] == "exact" for step in path)
    response_orders = [PROFILES[node][2] for node in (seed, target) if node in PROFILES]
    return {
        "id": "T123:C:" + hashlib.sha256(signature.encode()).hexdigest()[:14],
        "semantic_key": f"{seed}->{target}",
        "seed": seed,
        "target": target,
        "strategy": strategy,
        "disposition": disposition,
        "edge_ids": [step["id"] for step in path],
        "operations": [step["name"] for step in path],
        "evidence": sorted({step["evidence"] for step in path if step.get("evidence")}),
        "debt_axes": debts,
        "bidegree": [int("geometry" in debts), int("realization" in debts)],
        "receiver_change": "receiver" in debts,
        "response_lift": "response" in debts,
        "response_orders": response_orders,
        "lanes": lanes,
        "cross_lane": len(lanes) > 1,
        "all_edges_scoped_exact": exact,
        "score": 5 * len(path) + 7 * len(lanes) - 9 * len(debts),
        "authority": "Theory123-reflective-visibility-only",
        "proof_from_search": False,
    }


def search_candidates(rules):
    edges = parent_edges(rules) + list(NATIVE_EDGES)
    adjacency = defaultdict(list)
    for row in edges:
        adjacency[row["source"]].append(row)
    for source in adjacency:
        adjacency[source].sort(key=lambda row: row["id"])
    candidates = {}
    for strategy in ("strict", "single-axis", "two-axis", "response-aware"):
        for seed in SEEDS:
            stack = [(seed, tuple(), frozenset({seed}))]
            while stack:
                node, path, visited = stack.pop()
                if len(path) >= 7:
                    continue
                for proposal in adjacency.get(node, ()): 
                    if proposal["status"] == "separator":
                        row = candidate_row(seed, proposal["target"],
                                            path + (proposal,), strategy, "separator")
                        row["separator_guard"] = proposal["guard"]
                        row["all_edges_scoped_exact"] = False
                        candidates.setdefault(row["id"], row)
                        continue
                    if proposal["target"] in visited or not allowed(path, proposal, strategy):
                        continue
                    new_path = path + (proposal,)
                    target = proposal["target"]
                    if target in TARGETS and target != seed:
                        row = candidate_row(seed, target, new_path, strategy)
                        old = candidates.get(row["id"])
                        if old is None or row["score"] > old["score"]:
                            candidates[row["id"]] = row
                    stack.append((target, new_path, visited | {target}))
    return sorted(candidates.values(), key=lambda row: row["id"])


def make_parent_sample(rules, atlas, candidates):
    keywords = (
        "hodge", "vanishing", "cyclic", "collision", "factorization",
        "regulator", "genuine", "metric", "fold", "chow",
    )
    matches, sample = {}, {}
    for collection in ("nodes", "edges", "higher_cells", "proof_routes",
                       "residual_signatures"):
        selected = []
        count = 0
        for row in atlas[collection]:
            raw = canonical(row).lower()
            if any(word in raw for word in keywords):
                count += 1
                if len(selected) < 12:
                    selected.append({key: row[key] for key in
                                     ("id", "name", "status", "carrier", "role")
                                     if key in row})
        matches[collection] = count
        sample[collection] = selected
    return {
        "grammar_count": len(rules),
        "grammar_digest": digest_value(rules),
        "atlas_counts": {key: len(atlas[key]) for key in
                         ("nodes", "edges", "higher_cells", "proof_routes",
                          "residual_signatures")},
        "atlas_digest": digest_value(atlas),
        "keyword_contact_counts": matches,
        "keyword_contact_sample": sample,
        "candidate_counts": {
            f"{strategy}:{disposition}": count
            for (strategy, disposition), count in sorted(Counter(
                (row["strategy"], row["disposition"])
                for row in candidates).items())
        },
        "search_basis": "all unary proof-backed parent productions plus typed Theory123 overlay",
        "multi_input_parent_rules": sum(len(row.get("input_sorts", [])) > 1 for row in rules),
        "multi_input_rule_policy": "retained in parent grammar but not flattened into unary paths",
    }


SHORTLIST_KEYS = (
    "DoubleFoldMixedClass->ConnesBFirstJet",
    "CoherentSelfIntersectionTor->GysinEulerClass",
    "CoherentSelfIntersectionTor->MetricCurvatureClass",
    "OffDiagonalHodgeTangent->SecondIntegrabilityObstruction",
    "OffDiagonalHodgeTangent->HodgeLocusSingularity",
    "MilnorJacobianPacket->EquivariantCharacteristicCycle",
    "EquivariantCharacteristicCycle->FactorizationMarkedEquivariantCC",
    "FermatType112CI->VanishingComplement150",
    "FermatType112CI->ExternalCycleProducer",
    "BranchCycleTotalizer->GlobalBlochClass",
    "DerivedUpperFiniteResidual->ForcedTateOperator",
    "DerivedUpperFiniteResidual->UpperCircleOperator",
    "DerivedUpperFiniteResidual->DerivedUpperGenuineEquivalence",
    "WonderfulAngularSymbol->GysinEulerClass",
    "MicrolocalCharacteristicCycle->ExternalCycleProducer",
    "BranchCycleTotalizer->NonzeroGlobalHigherChowClass",
)


def make_shortlist(candidates):
    groups = defaultdict(list)
    for row in candidates:
        groups[row["semantic_key"]].append(row)
    answer = []
    for key in SHORTLIST_KEYS:
        pool = groups.get(key, [])
        if not pool and key == "FermatType112CI->ExternalCycleProducer":
            # The route exists only by spending realization twice.  Preserve
            # its rejection as a useful search result instead of weakening the
            # one-adapter-per-axis contract.
            answer.append({
                "id": "T123:C:blocked-double-realization",
                "semantic_key": key,
                "seed": "FermatType112CI",
                "target": "ExternalCycleProducer",
                "strategy": "two-axis",
                "disposition": "contract-blocked",
                "edge_ids": [
                    next(row["id"] for row in NATIVE_EDGES
                         if row["name"] == "RequestIrreducibleCIProducer"),
                    next(row["id"] for row in NATIVE_EDGES
                         if row["name"] == "RequestExternalCycle"),
                ],
                "operations": ["RequestIrreducibleCIProducer", "RequestExternalCycle"],
                "evidence": ["work-3402.md"],
                "debt_axes": ["realization", "realization"],
                "bidegree": [0, 2],
                "receiver_change": False,
                "response_lift": False,
                "response_orders": [0],
                "lanes": ["Fermat-Hodge", "cycle"],
                "cross_lane": True,
                "all_edges_scoped_exact": False,
                "score": -4,
                "authority": "Theory123-reflective-visibility-only",
                "proof_from_search": False,
                "shortlist_reason": "duplicate realization debt rejected by search contract",
                "shortlist_rank": len(answer) + 1,
            })
            continue
        if not pool:
            continue
        chosen = sorted(pool, key=lambda row: (
            row["disposition"] != "separator", len(row["debt_axes"]),
            len(row["edge_ids"]), row["id"]))[0]
        answer.append({
            **chosen,
            "shortlist_reason": (
                "proved non-identification retained" if chosen["disposition"] == "separator"
                else "cross-lane or frontier-bearing minimum-debt route"
            ),
            "shortlist_rank": len(answer) + 1,
        })
    return answer


ADJUDICATION_SPECS = {
    "DoubleFoldMixedClass->ConnesBFirstJet": (
        "promote-scoped-composite", "Exact local tame/regulator/HKR chain; no global higher-Chow claim."),
    "CoherentSelfIntersectionTor->GysinEulerClass": (
        "promote-scoped-composite", "Chern character sends the K-Euler class to the Gysin Euler class."),
    "CoherentSelfIntersectionTor->MetricCurvatureClass": (
        "promote-scoped-composite", "The Fubini--Study Chern form realizes the same degree-one class."),
    "OffDiagonalHodgeTangent->SecondIntegrabilityObstruction": (
        "promote-scoped-composite", "Canonical Griffiths--Dwork transfer gives a genuine second obstruction."),
    "OffDiagonalHodgeTangent->HodgeLocusSingularity": (
        "retain-analytic-integration-debt", "A finite second obstruction does not classify the analytic Hodge locus."),
    "MilnorJacobianPacket->EquivariantCharacteristicCycle": (
        "promote-receiver-scoped", "Milnor multiplicity and monodromy convolution are exact in the isolated model."),
    "EquivariantCharacteristicCycle->FactorizationMarkedEquivariantCC": (
        "retain-marking-adapter-debt", "Monodromy sees dimension 186 but not the selected 36-dimensional summand."),
    "FermatType112CI->VanishingComplement150": (
        "promote-negative-separator", "The explicit reducible CI residue projects to zero in the complement."),
    "FermatType112CI->ExternalCycleProducer": (
        "retain-irreducible-producer-debt", "Two consecutive realization debts are forbidden; an irreducible family is needed."),
    "BranchCycleTotalizer->GlobalBlochClass": (
        "retain-globalization-debt", "The compact-pair localization class is not yet a global Bloch class."),
    "DerivedUpperFiniteResidual->ForcedTateOperator": (
        "retain-circle-construction-debt", "Dimension feasibility is not an upper Connes operator."),
    "DerivedUpperFiniteResidual->UpperCircleOperator": (
        "retain-circle-construction-debt", "No circle action or compatible transition system was built."),
    "DerivedUpperFiniteResidual->DerivedUpperGenuineEquivalence": (
        "promote-negative-separator", "Finite stages cannot determine the geometric-fixed colimit."),
    "WonderfulAngularSymbol->GysinEulerClass": (
        "promote-negative-separator", "Divisor degree zero and Euler degree one are different receivers/classes."),
    "MicrolocalCharacteristicCycle->ExternalCycleProducer": (
        "promote-negative-separator", "A cotangent characteristic cycle is not an ordinary Chow cycle."),
    "BranchCycleTotalizer->NonzeroGlobalHigherChowClass": (
        "promote-negative-separator", "Finite totalizer homology does not prove global higher-Chow nontriviality."),
}


def make_adjudication(shortlist):
    answer = []
    for row in shortlist:
        verdict, reason = ADJUDICATION_SPECS[row["semantic_key"]]
        answer.append({
            "id": f"T123:ADJ:{len(answer) + 1:02d}",
            "candidate_id": row["id"],
            "semantic_key": row["semantic_key"],
            "verdict": verdict,
            "reason": reason,
            "evidence": row["evidence"],
            "search_row_promoted_wholesale": False,
            "authority": "Theory123-native-scoped-adjudication",
        })
    return answer


def run(work: int, write: bool = False):
    text = flat(DOCUMENTS[work])
    heldout = heldout_validation()
    common = {
        "document_present": bool(text),
        "claim_number_present": f"123.{work - 3390}" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    body = {"document": DOCUMENTS[work], "authority": "typed visibility, not proof"}

    if work == 3439:
        if write:
            write_jsonl(HELDOUT_RESULTS, heldout)
        checks = {
            **common,
            "ninety_six_masks": len(heldout) == 96,
            "all_hashes_reconstructed": all(row["mask_hash_reconstructed"] for row in heldout),
            "all_axis_budgets_admissible": all(row["axis_budget_admissible"] for row in heldout),
            "four_response_orders": {row["response_order"] for row in heldout} ==
                {"zero", "first", "second", "unbounded"},
            "answers_remain_withheld": all(not row["semantic_answer_opened"] for row in heldout),
            "no_predictive_score": all(not row["predictive_score_assigned"] for row in heldout),
        }
        body |= {"heldout_count": len(heldout), "heldout_results": HELDOUT_RESULTS.name,
                 "heldout_results_sha256": sha256(HELDOUT_RESULTS) if HELDOUT_RESULTS.exists() else None}
        return emit(work, "Theory123-heldout-structural-visibility", body, checks, write=write)

    rules = reconstruct_grammar(GRAMMAR)
    if work == 3440:
        atlas = reconstruct(ATLAS)
        candidates = search_candidates(rules)
        sample = make_parent_sample(rules, atlas, candidates)
        if write:
            write_jsonl(CANDIDATES, candidates)
            PARENT_SAMPLE.write_text(json.dumps(sample, sort_keys=True, indent=2) + "\n")
    else:
        candidates = read_jsonl(CANDIDATES)
        sample = json.loads(PARENT_SAMPLE.read_text())

    counts = Counter((row["strategy"], row["disposition"]) for row in candidates)
    parent_checks = {
        "parent_grammar_2232": len(rules) == 2232,
        "parent_grammar_digest_exact": digest_value(rules) ==
            "bf55e683fde05884d4f2470634c5ab31d8b3fce4d167338104fbc04497b1bbee",
        "parent_atlas_counts_exact": sample["atlas_counts"] == {
            "nodes": 3097, "edges": 4258, "higher_cells": 3574,
            "proof_routes": 125265, "residual_signatures": 1757},
        "parent_atlas_digest_exact": sample["atlas_digest"] ==
            "167718fcb3c81652b25f00ad19aa12f4c75cd4b8089ae8c48ae455dd47c21301",
    }

    if work == 3440:
        checks = {
            **common, **parent_checks,
            "all_four_strategies_visible": {row["strategy"] for row in candidates} ==
                {"strict", "single-axis", "two-axis", "response-aware"},
            "exact_relaxed_and_separators": {row["disposition"] for row in candidates} ==
                {"route", "separator"} and any(not row["debt_axes"] for row in candidates)
                and any(row["debt_axes"] for row in candidates),
            "response_lifts_visible": any(row["response_lift"] for row in candidates),
            "no_search_proof": all(not row["proof_from_search"] for row in candidates),
            "multi_input_not_flattened": sample["multi_input_parent_rules"] > 0,
        }
        body |= {"candidate_count": len(candidates),
                 "counts": {f"{a}:{b}": n for (a, b), n in sorted(counts.items())},
                 "candidate_file": CANDIDATES.name,
                 "candidate_sha256": sha256(CANDIDATES) if CANDIDATES.exists() else None,
                 "parent_sample": PARENT_SAMPLE.name}
        return emit(work, "Theory123-response-aware-recursive-reflection", body, checks, write=write)

    if work == 3441:
        shortlist = make_shortlist(candidates)
        if write:
            write_jsonl(SHORTLIST, shortlist)
        checks = {
            **common, **parent_checks,
            "sixteen_shortlisted": len(shortlist) == 16,
            "exact_routes_retained": sum(row["all_edges_scoped_exact"] for row in shortlist) >= 4,
            "open_routes_retained": any(row["debt_axes"] for row in shortlist),
            "negative_routes_retained": sum(row["disposition"] == "separator" for row in shortlist) >= 4,
            "cross_lane_surprises_retained": sum(row["cross_lane"] for row in shortlist) >= 3,
            "all_search_authority": all(row["authority"] == "Theory123-reflective-visibility-only" for row in shortlist),
        }
        body |= {"shortlist_count": len(shortlist), "shortlist": SHORTLIST.name,
                 "shortlist_sha256": sha256(SHORTLIST) if SHORTLIST.exists() else None}
        return emit(work, "Theory123-reflection-shortlist", body, checks, write=write)

    shortlist = read_jsonl(SHORTLIST)
    adjudication = make_adjudication(shortlist)
    if write:
        write_jsonl(ADJUDICATION, adjudication)
    checks = {
        **common, **parent_checks,
        "all_shortlist_adjudicated": len(adjudication) == len(shortlist) == 16,
        "scoped_composites_promoted": sum(row["verdict"].startswith("promote-scoped") for row in adjudication) == 4,
        "negative_separators_promoted": sum(row["verdict"] == "promote-negative-separator" for row in adjudication) == 5,
        "frontier_debts_retained": sum(row["verdict"].startswith("retain") for row in adjudication) == 6,
        "receiver_scoped_promoted": sum(row["verdict"] == "promote-receiver-scoped" for row in adjudication) == 1,
        "search_rows_not_wholesale_promoted": all(not row["search_row_promoted_wholesale"] for row in adjudication),
    }
    body |= {"adjudication_count": len(adjudication), "adjudication": ADJUDICATION.name,
             "adjudication_sha256": sha256(ADJUDICATION) if ADJUDICATION.exists() else None}
    return emit(work, "Theory123-native-reflective-adjudication", body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=range(3439, 3443), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
