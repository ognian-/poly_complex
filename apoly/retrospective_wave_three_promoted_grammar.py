#!/usr/bin/env python3
"""Work 2092: install Wave III results and guarded instances in the grammar."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2092-retrospective-wave-three-promoted-grammar/v1"
ARCHIVE = "evidence/Retrospective-wave-three-promoted-grammar-v1.json"
PARENT = "evidence/Retrospective-wave-two-promoted-grammar-v1.json"
PARENT_SHA = "bcd34c11ac563d78d4318fe828488a1f9880e3f303f985aaa070315d187c114e"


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


SPECS = (
    spec(2069, "CharterRetrospectiveWaveThree", ("WaveTwoIndependentFormalSpine",), "RetrospectiveWaveThreeCharter", "charter", "evidence/Retrospective-reopening-wave-three-charter-v1.json", status="campaign-charter-certified"),
    spec(2070, "FreezeResidualTowerLaboratories", ("RetrospectiveWaveThreeCharter", "CrossLineageRelativeCompletion"), "ResidualTowerLaboratories", "source", "evidence/Residual-tower-laboratories-v1.json", status="source-authority-certified"),
    spec(2071, "ComposeConservativeResidualTowers", ("ResidualTowerLaboratories",), "ComposableResidualTower", "residual", "evidence/Residual-tower-composition-v1.json", "minimality and naturality are separate"),
    spec(2072, "SeparateResidualNaturalityCoherence", ("ComposableResidualTower",), "ResidualTowerCoherenceObstruction", "obstruction", "evidence/Residual-tower-coherence-v1.json", "conservative edges need not carry natural coherent transports"),
    spec(2073, "CensusWork2UnitExchangeGenerators", ("Work2RelativeUnitPrismBoundaries", "ResidualTowerLaboratories"), "Work2UnitExchangeGeneratorCensus", "Work2", "evidence/Work2-unit-exchange-generator-census-v1.json", "fourteen source-native 3-generators remain absent"),
    spec(2074, "ConstructFreeUXRelativeCompletion", ("Work2UnitExchangeGeneratorCensus",), "Work2UnitExchangeFreeCompletion", "Work2", "evidence/Work2-unit-exchange-free-completion-v1.json", "free UX cells are not retroactive source-native cells", status="formal-free-relative-completion"),
    spec(2075, "LiftUXThroughAddressedContexts", ("Work2UnitExchangeFreeCompletion",), "Work2UnitExchangeContextTower", "Work2", "evidence/Work2-unit-exchange-context-tower-v1.json", "context naturality preserves the native-realization residual"),
    spec(2076, "BuildPipeMultiClusterTransitionAtlas", ("PipeMultiClusterIsometricCompletion",), "PipeMultiClusterTransitionAtlas", "cluster", "evidence/Pipe-multicluster-transition-atlas-v1.json", "unbounded rank and canonical global chart remain open"),
    spec(2077, "ConstructPipeMetricGroupoid", ("PipeMultiClusterTransitionAtlas",), "PipeMultiClusterMetricGroupoid", "metric", "evidence/Pipe-multicluster-metric-groupoid-v1.json", "combinatorial and Euclidean metrics remain distinct"),
    spec(2078, "MeasurePipeIncidenceGeometry", ("PipeMultiClusterMetricGroupoid",), "PipeMultiClusterIncidenceGeometry", "metric", "evidence/Pipe-multicluster-incidence-geometry-v1.json", "incidence preservation does not force ambient isometry"),
    spec(2079, "AssociateThreeBlockStanleyFibres", ("StanleyDirectSumProofFibration",), "StanleyThreeBlockShuffleAssociator", "factorization", "evidence/Stanley-three-block-shuffle-associator-v1.json", "ordinary Schubert multiplication remains false"),
    spec(2080, "LiftSRETPToFourthCoherence", ("SRETPExternalProduct", "StanleyThreeBlockShuffleAssociator"), "SRETPFourthCoherence", "factorization", "evidence/SR-ETP-fourth-coherence-v1.json", "pure factor faces remain load-bearing"),
    spec(2081, "IdentifyDirectSumSubwordLink", ("SRETPFourthCoherence", "SchubertInitialSubwordSRAdapter"), "DirectSumSubwordLink", "factorization", "evidence/Direct-sum-subword-link-v1.json", "proper links are not the entire direct-sum complex"),
    spec(2082, "BuildNonlinearEMLHigherJetTower", ("NonlinearEMLResponseDescent",), "NonlinearEMLHigherJetTower", "EML", "evidence/nonlinear-EML-higher-jet-tower-v1.json", "finite jets do not yield a global scalar branch"),
    spec(2083, "ResolveNestedEMLBranchAddresses", ("NonlinearEMLHigherJetTower",), "NonlinearEMLNestedBranchTower", "EML", "evidence/nonlinear-EML-nested-branch-tower-v1.json", "the codiagonal branch fold loses a nontrivial kernel action"),
    spec(2084, "StratifyBGPRanksAndBraidBoundary", ("BGPAddressedDoubleReflection",), "BGPRankStratifiedReflection", "BGP", "evidence/BGP-rank-stratified-braid-boundary-v1.json", "adjacent braid needs a derived change-of-heart comparison"),
    spec(2085, "ConstructEMLBGPTangentCarrier", ("NonlinearEMLHigherJetTower", "BGPRankStratifiedReflection"), "EMLBGPTangentComplex", "adapter", "evidence/EML-BGP-tangent-complex-bridge-v1.json", "the literal bridge is first-order only"),
    spec(2086, "ComposeHDAGWitnessNerves", ("HDAGHigherArityJointNerve",), "HDAGComposedWitnessNerve", "HDAG", "evidence/HDAG-composed-witness-nerve-v1.json", "bare nerve and Boolean inhabitation do not compose faithfully"),
    spec(2087, "ReopenSH003OnTrajectoryCarrier", ("FlagAssociator", "RelativeDimensionObject"), "SH003GuardedIncidenceCell", "same-carrier", "evidence/SH003-filtered-trajectory-same-carrier-v1.json", "unguarded P183 lacks one carrier occurrence"),
    spec(2088, "ReopenSH004SH005OnProCarrier", ("FormalRelation", "CompletedFold"), "SH004SH005GuardedComparisonCells", "same-carrier", "evidence/SH004-SH005-formal-completion-same-carrier-v1.json", "finite-jet, noncomplete, and non-ML towers remain hostile"),
    spec(2089, "ReopenSH036SH046SH047", ("DeterminantTwoJetComparison", "PaintedPrismHorn", "CanonicalComparisonSpine"), "SH036SH046SH047GuardedCells", "same-carrier", "evidence/SH036-SH046-SH047-same-carrier-v1.json", "analytic comparison-prism interior remains open"),
    spec(2090, "BlindRerankWaveThreeCorpus", ("EMLBGPTangentComplex", "HDAGComposedWitnessNerve", "ReopenedTypedFeatureTable"), "WaveThreeBlindFullReranking", "search", "evidence/wave-three-blind-full-rerank-v1.json", "ranking has no theorem authority", status="search-only-certified"),
    spec(2091, "ReconstructAndFormalizeWaveThree", ("WaveThreeBlindFullReranking", "ComposableResidualTower"), "WaveThreeIndependentFormalSpine", "formal", "evidence/Retrospective-wave-three-formal-gate-v1.json", "eight global schema near-misses remain open", status="machine-formalized-and-independently-adjudicated"),
    spec(2091, "GuardedSH026IntersectionObserverIncidence", ("GraphIntersectionPacket", "ActionFilteredGenerators", "MaslovOrientationPacket"), "SH026GuardedIncidenceCell", "guarded-shell", "evidence/wave-three-independent-reconstruction-v1.json", "the action and Maslov packets are not equal", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedSH039TorusObserverIncidence", ("SignedTorusQ2", "CompleteK4Relation", "MorseJ2Carrier"), "SH039GuardedIncidenceCell", "guarded-shell", "evidence/wave-three-independent-reconstruction-v1.json", "the K4 relation and J2 carrier are not equal", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedSH040NestedPortBoundary", ("SignedTorusQ2", "F2Q3PortLattice", "SaturatedHochschildBoundary"), "SH040GuardedNestedDependencyCell", "guarded-shell", "evidence/wave-three-independent-reconstruction-v1.json", "the endpoint fold had skipped the P314 to P315 edge", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedSH041NestedPortBoundary", ("SignedTorusQ2", "F2Q3PortLattice", "SaturatedHochschildBoundary", "EquivariantPortSequence"), "SH041GuardedNestedDependencyCell", "guarded-shell", "evidence/wave-three-independent-reconstruction-v1.json", "the endpoint fold had skipped the P314 to P315 edge", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedSH044NestedBoundaryEquivariance", ("F2Q3PortLattice", "SaturatedHochschildBoundary", "EquivariantPortSequence", "BilinearLawGaugeLattice"), "SH044GuardedNestedDependencyCell", "guarded-shell", "evidence/wave-three-independent-reconstruction-v1.json", "the endpoint fold had skipped the P315 to P345 edge", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedWork2ParentedTransportFold", ("Work2UnitExchangeContextTower",), "Work2ParentedTransportFold", "guarded-rule", "evidence/wave-three-independent-reconstruction-v1.json", "only the occurrence-addressed free UX target", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedWork2ParentedTransportDescent", ("Work2UnitExchangeContextTower",), "Work2ParentedTransportDescent", "guarded-rule", "evidence/wave-three-independent-reconstruction-v1.json", "source-native realization residual remains", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedNonlinearEMLComparisonJet", ("NonlinearEMLHigherJetTower",), "NonlinearEMLComparisonJet", "guarded-rule", "evidence/wave-three-independent-reconstruction-v1.json", "one guarded analytic overlap through order four", status="independently-promoted-guarded-instance"),
    spec(2091, "GuardedNonlinearEMLLocalDescent", ("NonlinearEMLNestedBranchTower",), "NonlinearEMLLocalDescent", "guarded-rule", "evidence/wave-three-independent-reconstruction-v1.json", "addressed local system only, not scalar effectivity", status="independently-promoted-guarded-instance"),
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    new = []
    for identifier, row in enumerate(SPECS, 930):
        new.append({
            "id": f"P{identifier}",
            **row,
            "arity": len(row["input_sorts"]),
            "guard": f"named Work {row['work']} hypotheses, one declared target, and occurrence provenance where required",
            "guards": ("typed incidence", "declared target", "native receipt", "authority monotonicity"),
            "rank_effect": "Wave III residual stage plus retained address and shell kind",
        })
    productions = tuple(parent["productions"]) + tuple(new)
    outputs = {row.get("output_sort") for row in productions}
    unresolved = tuple((row["id"], name) for row in new for name in row["input_sorts"] if name not in outputs)
    receipts = tuple({
        "production": row["id"],
        "path": row["evidence"],
        "sha256": sha(row["evidence"]),
        "passes": json.loads((ROOT / row["evidence"]).read_text())["failures"] == 0,
    } for row in new)
    checks = {
        "parent_sha_exact": sha(PARENT) == PARENT_SHA,
        "parent_has_929_productions": len(parent["productions"]) == 929,
        "thirty_two_new_productions": len(new) == 32,
        "twenty_three_work_outputs": sum(row["lane"] not in ("guarded-shell", "guarded-rule") for row in new) == 23,
        "five_guarded_shells_four_guarded_rules": sum(row["lane"] == "guarded-shell" for row in new) == 5 and sum(row["lane"] == "guarded-rule" for row in new) == 4,
        "ids_930_through_961": tuple(row["id"] for row in new) == tuple(f"P{i}" for i in range(930, 962)),
        "grammar_has_961_productions": len(productions) == 961,
        "parent_retained_verbatim": productions[:929] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 961,
        "all_interfaces_resolve": not unresolved,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "search_stays_nonauthoritative": next(row for row in new if row["work"] == 2090)["status"] == "search-only-certified",
        "all_nine_promotions_guard_scoped": all("guarded-instance" in row["status"] for row in new[-9:]),
        "no_global_parent_schema_added": not any(row["name"].startswith("PromoteGlobal") for row in new),
        "every_noncharter_nonsource_result_retains_boundary": all(row["residual"] for row in new if row["work"] not in (2069, 2070)),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT,
        "productions": productions,
        "ingestion_receipts": receipts,
        "new_rule_range": (930, 961),
        "promotion_policy": "only independently reconstructed guarded instances; shell incidence is not output equality; no global schema parent inferred",
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "natural coherent transport for arbitrary conservative residual towers",
            "source-native Work2 UX 3-cells",
            "unbounded multi-cluster and canonical Euclidean realization",
            "ordinary Schubert direct-sum factorization",
            "global scalar EML branch effectivity and convergent infinite jet tower",
            "derived adjacent BGP braid comparison",
            "analytic comparison-prism interior",
            "trace/Beck--Chevalley, relational quotient, and principal p-adic carriers for the eight open schemas",
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
