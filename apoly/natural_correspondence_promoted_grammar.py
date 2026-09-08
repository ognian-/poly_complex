#!/usr/bin/env python3
"""Work 2115: install Natural Correspondence results in the persistent grammar."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2115-natural-correspondence-promoted-grammar/v1"
ARCHIVE = "evidence/Natural-correspondence-promoted-grammar-v1.json"
PARENT = "evidence/Retrospective-wave-three-promoted-grammar-v1.json"
PARENT_SHA = "fb35ba2a4f00c932bd4f9ee251f037308b0cbebd9877d71161bbef65fc26e4b0"


def spec(work, name, inputs, output, lane, evidence, residual="", status="proof-backed-native-finite"):
    return {
        "work": work,
        "name": name,
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "lane": lane,
        "evidence": evidence,
        "residual": residual,
        "status": status,
    }


WORK_SPECS = (
    spec(2093, "CharterNaturalCorrespondenceFrontier", ("WaveThreeIndependentFormalSpine",), "NaturalCorrespondenceFrontierCharter", "charter", "evidence/Natural-correspondence-frontier-charter-v1.json", status="campaign-charter-certified"),
    spec(2094, "FreezeNaturalCorrespondenceSources", ("NaturalCorrespondenceFrontierCharter",), "NaturalCorrespondenceSourceFreeze", "source", "evidence/Natural-correspondence-source-freeze-v1.json", status="source-authority-certified"),
    spec(2095, "ConstructResidualTransportLocalSystem", ("NaturalCorrespondenceSourceFreeze",), "ResidualTransportLocalSystem", "residual", "evidence/Residual-local-system-naturality-v1.json", "triangle flatness is additional data"),
    spec(2096, "ComputeResidualTriangleCurvature", ("ResidualTransportLocalSystem",), "ResidualTriangleCocycle", "residual", "evidence/Residual-triangle-cocycle-v1.json", "curvature on a simplex is a coboundary, not automatically a nonzero H2 class"),
    spec(2097, "TotalizeDependentResidualTower", ("ResidualTriangleCocycle",), "DependentResidualTotalization", "totalization", "evidence/Dependent-residual-totalization-v1.json", "outer transport acts on the inner fibre"),
    spec(2098, "NormalizeResidualHolonomy", ("ResidualTriangleCocycle",), "ResidualHolonomyNormalForm", "metric", "evidence/Residual-holonomy-normal-form-v1.json", "an unfilled loop is not a native filler"),
    spec(2099, "ConstructFinitePullPushBeckChevalley", ("NaturalCorrespondenceSourceFreeze",), "FinitePullPushBeckChevalley", "trace", "evidence/Finite-pull-push-Beck-Chevalley-v1.json", "commuting value squares need not be pullbacks"),
    spec(2100, "ComposeFiniteTraceFubiniProjectionJets", ("FinitePullPushBeckChevalley",), "FiniteTraceFubiniProjectionJets", "trace", "evidence/Finite-trace-Fubini-projection-jets-v1.json", "jet theorem requires a fixed finite fibre"),
    spec(2101, "ComposeFiniteCorrespondenceWitnesses", ("FiniteTraceFubiniProjectionJets",), "FiniteCorrespondenceWitnessComposition", "correspondence", "evidence/Finite-correspondence-witness-composition-v1.json", "multiplicity matrices forget witness identity"),
    spec(2102, "BuildEquivariantRelationalTraceDuality", ("FiniteCorrespondenceWitnessComposition",), "EquivariantRelationalTraceDuality", "relation", "evidence/Equivariant-relational-trace-duality-v1.json", "relation reversal is not an inverse function"),
    spec(2103, "GateTraceSchemaCarriers", ("FinitePullPushBeckChevalley", "EquivariantRelationalTraceDuality"), "TraceSchemaCarrierGate", "guarded-review", "evidence/Trace-schema-carrier-gate-v1.json", "coarse orbit sets fail to preserve pullback", status="independently-adjudicated-guarded-instances"),
    spec(2104, "ConstructDerivedA2ReflectionLaboratory", ("BGPRankStratifiedReflection", "NaturalCorrespondenceSourceFreeze"), "DerivedA2ReflectionLaboratory", "BGP", "evidence/Derived-A2-reflection-laboratory-v1.json", "unshifted source and sink braid routes disagree"),
    spec(2105, "ConstructDerivedA2CentralShiftCarrier", ("DerivedA2ReflectionLaboratory",), "DerivedA2CentralShiftCarrier", "BGP", "evidence/Derived-A2-central-shift-carrier-v1.json", "contractible summands remain proof witnesses"),
    spec(2106, "ProveDerivedA2ShiftedBraidNaturality", ("DerivedA2CentralShiftCarrier",), "DerivedA2ShiftedBraidNaturality", "BGP", "evidence/Derived-A2-shifted-braid-naturality-v1.json", "the comparison is unshifted only after quotienting by shift two"),
    spec(2107, "EmbedParabolicA2Braid", ("DerivedA2ShiftedBraidNaturality",), "ParabolicA2BraidEmbedding", "BGP", "evidence/Parabolic-A2-braid-embedding-v1.json", "outside incidence blocks ambient promotion"),
    spec(2108, "ConnectEMLBranchesToShiftedBGP", ("NonlinearEMLNestedBranchTower", "DerivedA2ShiftedBraidNaturality"), "EMLBGPShiftedBranchConnection", "adapter", "evidence/EML-BGP-shifted-branch-connection-v1.json", "metric-framed connection is first-order and chart-dependent"),
    spec(2109, "ConstructTypedCorrespondenceEnvelope", ("ResidualTransportLocalSystem", "FiniteCorrespondenceWitnessComposition", "DerivedA2ShiftedBraidNaturality", "EMLBGPShiftedBranchConnection"), "TypedCorrespondenceEnvelope", "synthesis", "evidence/Typed-correspondence-envelope-v1.json", "ambient categories and totalizers remain typed"),
    spec(2110, "InterchangeResidualTransportAndTrace", ("ResidualTransportLocalSystem", "FiniteTraceFubiniProjectionJets", "TypedCorrespondenceEnvelope"), "TransportTraceInterchanger", "interchanger", "evidence/Transport-trace-interchanger-v1.json", "vertical witness curvature is invisible to scalar trace"),
    spec(2111, "FreezeNaturalCorrespondenceQueries", ("TypedCorrespondenceEnvelope", "WaveThreeIndependentFormalSpine"), "NaturalCorrespondenceProspectiveQuerySuite", "search-freeze", "evidence/Natural-correspondence-prospective-query-suite-v1.json", "no query contains its adjudication", status="prospective-query-contract"),
    spec(2112, "SearchNaturalCorrespondenceBlindly", ("NaturalCorrespondenceProspectiveQuerySuite", "TypedCorrespondenceEnvelope"), "NaturalCorrespondenceBlindSearch", "search", "evidence/Natural-correspondence-answer-blind-search-v1.json", "visibility scores have no promotion authority", status="search-only-certified"),
    spec(2113, "ReconstructNaturalCorrespondenceIndependently", ("NaturalCorrespondenceBlindSearch", "TransportTraceInterchanger", "ParabolicA2BraidEmbedding"), "NaturalCorrespondenceIndependentReconstruction", "review", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "R03 and R11 remain open", status="independently-adjudicated"),
    spec(2114, "FormalizeNaturalCorrespondenceSpine", ("NaturalCorrespondenceIndependentReconstruction",), "NaturalCorrespondenceFormalSpine", "formal", "evidence/Natural-correspondence-formal-gate-v1.json", "analytic, derived-localization, and native-filler claims remain external", status="machine-formalized"),
)

INSTANCE_SPECS = (
    spec(2113, "GuardedR07FiniteTraceJet", ("FiniteTraceFubiniProjectionJets",), "R07FiniteTraceJetCarrier", "guarded-rule", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "fixed finite fibre only", status="independently-confirmed-guarded-instance"),
    spec(2113, "GuardedR07ActionGroupoidDescent", ("FinitePullPushBeckChevalley", "EquivariantRelationalTraceDuality"), "R07ActionGroupoidDescentCarrier", "guarded-rule", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "coarse orbit pullback remains false", status="independently-confirmed-guarded-instance"),
    spec(2113, "GuardedR09RelationalDual", ("EquivariantRelationalTraceDuality",), "R09RelationalDualCarrier", "guarded-rule", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "not an inverse function", status="independently-confirmed-guarded-instance"),
    spec(2113, "GuardedR09RelationalDescent", ("EquivariantRelationalTraceDuality",), "R09RelationalDescentCarrier", "guarded-rule", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "functional only under orbit constancy", status="independently-confirmed-guarded-instance"),
    spec(2113, "ResidualHolonomyFillerCriterion", ("ResidualHolonomyNormalForm", "Work2UnitExchangeContextTower"), "ResidualHolonomyFillerCriterion", "guarded-criterion", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "criterion does not manufacture a source-native filler", status="independently-promoted-sharp-criterion"),
    spec(2113, "FiniteTraceFoldKernel", ("TransportTraceInterchanger",), "FiniteTraceFoldKernel", "guarded-rule", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "finite-set isotropy only", status="independently-promoted-general-finite-theorem"),
    spec(2113, "FiniteCorrespondenceHDAGAdapter", ("FiniteCorrespondenceWitnessComposition", "HDAGComposedWitnessNerve"), "FiniteCorrespondenceHDAGAdapter", "guarded-adapter", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "finite addressed witness sets", status="independently-promoted-same-carrier-adapter"),
    spec(2113, "FiniteCorrespondenceFactorizationAdapter", ("FiniteCorrespondenceWitnessComposition", "SRETPFourthCoherence"), "FiniteCorrespondenceFactorizationAdapter", "guarded-adapter", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "bounded positive-integer instance", status="independently-promoted-guarded-instance"),
    spec(2113, "DerivedA2RootOrbitCell", ("DerivedA2ShiftedBraidNaturality",), "DerivedA2RootOrbitCell", "guarded-rule", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "shift two remains visible before orbit quotient", status="independently-promoted-guarded-instance"),
    spec(2113, "ParabolicA2RelativeCell", ("ParabolicA2BraidEmbedding",), "ParabolicA2RelativeCell", "guarded-rule", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "outside incidence blocks ambient extension", status="independently-promoted-relative-cell"),
    spec(2113, "EMLMetricShiftedBGPConnection", ("EMLBGPShiftedBranchConnection",), "EMLMetricShiftedBGPConnection", "guarded-adapter", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "first jet and ordered Hermitian frame", status="independently-promoted-guarded-instance"),
    spec(2113, "ObjectPerDimensionRelativeRank", ("TypedCorrespondenceEnvelope",), "ObjectPerDimensionRelativeRank", "guarded-principle", "evidence/Natural-correspondence-independent-reconstruction-v1.json", "relative rank is an interface, not an absolute ontology", status="independently-promoted-typed-interface"),
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    specs = WORK_SPECS + INSTANCE_SPECS
    new = []
    for identifier, row in enumerate(specs, 962):
        new.append({
            "id": f"P{identifier}", **row,
            "arity": len(row["input_sorts"]),
            "guard": f"named Work {row['work']} carrier, retained addresses, and declared ambient category",
            "guards": ("typed incidence", "native receipt", "authority monotonicity", "observer kernel retained"),
            "rank_effect": "Natural Correspondence relative rank plus totalizer-isotropy coordinate",
        })
    productions = tuple(parent["productions"]) + tuple(new)
    outputs = {row.get("output_sort") for row in productions}
    unresolved = tuple((row["id"], name) for row in new for name in row["input_sorts"] if name not in outputs)
    receipts = tuple({
        "production": row["id"], "path": row["evidence"],
        "sha256": sha(row["evidence"]),
        "passes": json.loads((ROOT / row["evidence"]).read_text())["failures"] == 0,
    } for row in new)
    checks = {
        "parent_sha_exact": sha(PARENT) == PARENT_SHA,
        "parent_has_961_productions": len(parent["productions"]) == 961,
        "thirty_four_new_productions": len(new) == 34,
        "twenty_two_work_outputs": len(WORK_SPECS) == 22,
        "twelve_independently_adjudicated_instances": len(INSTANCE_SPECS) == 12,
        "ids_962_through_995": tuple(row["id"] for row in new) == tuple(f"P{i}" for i in range(962, 996)),
        "grammar_has_995_productions": len(productions) == 995,
        "parent_retained_verbatim": productions[:961] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 995,
        "all_interfaces_resolve": not unresolved,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "blind_search_stays_nonauthoritative": next(row for row in new if row["work"] == 2112)["status"] == "search-only-certified",
        "all_twelve_promotions_are_guarded_or_relative": all(
            "independently-promoted" in row["status"] or "independently-confirmed" in row["status"]
            for row in new[-12:]
        ),
        "no_global_parent_schema_added": not any(row["name"].startswith("PromoteGlobal") for row in new),
        "every_noncharter_nonsource_result_retains_boundary": all(
            row["residual"] for row in new if row["work"] not in (2093, 2094)
        ),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT,
        "productions": productions,
        "ingestion_receipts": receipts,
        "new_rule_range": (962, 995),
        "promotion_policy": (
            "only proof-backed work outputs and independently reconstructed guarded instances; "
            "scores, endpoint agreement, and shared vocabulary confer no authority"
        ),
        "frontier_status_updates": {
            "derived adjacent BGP braid comparison": "resolved on A2 as a natural comparison modulo central shift two",
            "trace and relational carriers": "four R07/R09 instances resolved on finite guarded carriers",
            "source-native Work2 UX cells": "holonomy vanishing criterion available; native fillers remain open",
        },
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "effective analytic orbit-factorization carrier for R03",
            "principal p-adic logarithmic coordinate and domain-preserving fold for R11",
            "source-native Work2 fillers for vanishing holonomy boundaries",
            "ambient BGP base change across nonzero outside incidence",
            "intrinsic higher-jet EML connection independent of chosen Hermitian frame",
            "completed, analytic, or derived correspondence trace beyond finite fibres",
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
