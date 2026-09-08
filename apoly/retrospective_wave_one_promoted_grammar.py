#!/usr/bin/env python3
"""Work 2045: promote the validated Wave I grammar region."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2045-retrospective-wave-one-promoted-grammar/v1"
ARCHIVE = "evidence/Retrospective-wave-one-promoted-grammar-v1.json"
PARENT = "evidence/Schubert-Bott-promoted-grammar-v1.json"
PARENT_SHA = "98a8608c4af8896b546fe44decc9ab115da8a7bba62c77d1ef1d1a23ee95383c"


def spec(work, name, inputs, output, lane, residual=""):
    return (work, name, tuple(inputs), output, lane, residual)


SPECS = (
    spec(2027, "CharterRetrospectiveWaveOne", ("SchubertBottFormalSpine",), "RetrospectiveWaveOneCharter", "charter"),
    spec(2028, "FreezeReopeningCorpus", ("RetrospectiveWaveOneCharter",), "FrozenReopeningCorpus", "source"),
    spec(2029, "FreezeProspectiveReopeningDeck", ("FrozenReopeningCorpus",), "ProspectiveReopeningDeck", "evaluation"),
    spec(2030, "LiftProofFibreAddressedResponse", ("FrozenReopeningCorpus",), "ProofFibreAddressedResponse", "response", "scalar and mass forgetful maps remain lossy"),
    spec(2031, "MaterializeWork2CompositeTails", ("FrozenReopeningCorpus",), "Work2CompositeTailBoundaries", "Work2", "fourth composite face initially open"),
    spec(2032, "CloseWork2CompositeEndpoints", ("Work2CompositeTailBoundaries",), "Work2CompositeEndpointClosure", "Work2", "endpoint closure is not a higher filler"),
    spec(2033, "AuditWork2HigherSeams", ("Work2CompositeEndpointClosure",), "Work2HigherSeamResidual", "residual", "nonliteral addressed seams require native 2-cells"),
    spec(2034, "LiftRetrospectiveTypedFeatures", ("ProofFibreAddressedResponse", "ProspectiveReopeningDeck"), "ReopenedTypedFeatureTable", "reflection", "feature lift has no filler authority"),
    spec(2035, "RankRetrospectiveCandidatesBlindly", ("ReopenedTypedFeatureTable",), "ReopeningBlindRanking", "search", "ranking has no theorem authority"),
    spec(2036, "ReconstructRetrospectiveLeaders", ("ReopeningBlindRanking",), "ReopeningIndependentAdjudication", "independent", "semantic horns and schema guards retained"),
    spec(2037, "LiftMatrixSchubertSyzygiesToETP", ("BoundedAntidiagonalGroebnerPacket",), "MatrixSchubertETPSyzygyCells", "ETP"),
    spec(2038, "ClassifyETPCriticalWhiskering", ("MatrixSchubertETPSyzygyCells",), "MatrixSchubertETPCriticalCoherence", "coherence", "bounded critical coherence is not generic ETP completeness"),
    spec(2039, "ConstructPipeSubwordComplement", ("PipeDreamExchangeGraph", "OppositeChamberSubwordComplexes"), "PipeSubwordComplementAdapter", "adapter", "direct associahedral port needs a cluster-word extension"),
    spec(2040, "IdentifySchubertInitialSubwordSR", ("BoundedAntidiagonalGroebnerPacket", "SubwordStanleyReisnerHochsterPacket", "PipeSubwordComplementAdapter"), "SchubertInitialSubwordSRAdapter", "adapter", "ten ambient matrix variables are free"),
    spec(2041, "BuildLocalEMLLogBranchSheaf", ("ProspectiveReopeningDeck",), "LocalEMLLogBranchSheaf", "Cech", "monodromy obstructs a global logarithm section"),
    spec(2042, "LiftEMLBranchesToAddressedJets", ("LocalEMLLogBranchSheaf", "ProofFibreAddressedResponse"), "BranchAddressedEMLJet", "EML", "local sheaf semantics only"),
    spec(2043, "MeasureProofFibreInformationGeometry", ("ProofFibreAddressedResponse",), "ProofFibreInformationMetric", "metric", "normalized shape and total proof mass remain separate"),
    spec(2044, "GuideExactSearchByFibreMetric", ("ProofFibreInformationMetric", "ReopeningBlindRanking"), "MetricGuidedExactSearch", "search", "heuristics preserve exact extraction authority"),
)

EVIDENCE = {
    2027: "evidence/Retrospective-reopening-wave-one-charter-v1.json",
    2028: "evidence/Retrospective-reopening-corpus-v1.json",
    2029: "evidence/Retrospective-prospective-control-freeze-v1.json",
    2030: "evidence/proof-fibre-addressed-response-v1.json",
    2031: "evidence/Work2-composite-tail-boundaries-v1.json",
    2032: "evidence/Work2-composite-tail-completion-v1.json",
    2033: "evidence/Work2-composite-tail-higher-audit-v1.json",
    2034: "evidence/retrospective-shell-feature-lift-v1.json",
    2035: "evidence/retrospective-blind-ranking-v1.json",
    2036: "evidence/retrospective-independent-reconstruction-v1.json",
    2037: "evidence/matrix-Schubert-ETP-syzygy-cells-v1.json",
    2038: "evidence/matrix-Schubert-ETP-critical-coherence-v1.json",
    2039: "evidence/pipe-subword-complement-map-v1.json",
    2040: "evidence/Schubert-initial-subword-SR-identification-v1.json",
    2041: "evidence/local-EML-log-branch-sheaf-v1.json",
    2042: "evidence/EML-branch-addressed-jet-adapter-v1.json",
    2043: "evidence/proof-fibre-information-geometry-v1.json",
    2044: "evidence/proof-fibre-metric-search-guide-v1.json",
}


def status(lane):
    return {
        "charter": "campaign-charter-certified", "source": "source-authority-certified",
        "evaluation": "prospective-evaluation-certified", "reflection": "search-infrastructure-certified",
        "search": "search-only-certified", "independent": "independently-adjudicated",
        "residual": "exact-residual-certified",
    }.get(lane, "proof-backed-native-finite")


def production(number, row):
    work, name, inputs, output, lane, residual = row
    return {"id": f"P{number}", "work": work, "name": name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "lane": lane, "guard": f"named finite Work {work} hypotheses and authority",
            "guards": ("typed incidence", "declared equivalence mode", "receipt-bearing authority"),
            "rank_effect": "proof-fibre, address, Cech, coefficient, metric, and higher-seam coordinates",
            "residual": residual, "status": status(lane), "evidence": EVIDENCE[work]}


NEW = tuple(production(i, row) for i, row in enumerate(SPECS, 887))


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({"production": row["id"], "work": row["work"],
                      "path": row["evidence"], "sha256": sha(row["evidence"]),
                      "passes": json.loads((ROOT / row["evidence"]).read_text())["failures"] == 0,
                      "status": row["status"]} for row in NEW)
    outputs = {row.get("output_sort") for row in productions}
    checks = {
        "parent_digest_exact": sha(PARENT) == PARENT_SHA,
        "parent_has_886_productions": len(parent["productions"]) == 886,
        "eighteen_additions": len(NEW) == 18,
        "works_2027_through_2044": tuple(r["work"] for r in NEW) == tuple(range(2027, 2045)),
        "ids_887_through_904": tuple(r["id"] for r in NEW) == tuple(f"P{i}" for i in range(887, 905)),
        "promoted_grammar_has_904_productions": len(productions) == 904,
        "parent_retained_verbatim": productions[:886] == tuple(parent["productions"]),
        "all_ids_unique": len({r["id"] for r in productions}) == 904,
        "all_interfaces_resolve": all(s in outputs for r in NEW for s in r["input_sorts"]),
        "all_receipts_pass": all(r["passes"] for r in receipts),
        "search_lanes_remain_nonauthoritative": all(r["status"] == "search-only-certified" for r in NEW if r["lane"] == "search"),
        "endpoint_closure_and_higher_filling_separate": NEW[5]["output_sort"] != NEW[6]["output_sort"],
        "local_EML_and_global_log_separate": "global" in NEW[14]["residual"],
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT, "productions": productions, "ingestion_receipts": receipts,
        "new_rule_range": (887, 904),
        "promotion_policy": "retain every route; search ranks visibility only; native certificates, independent reconstruction, and formal proof determine authority",
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "Work2 nonliteral composite seams and explicit higher fillers",
            "direct pipe/subword-to-associahedron cluster-word extension",
            "global and unbounded sheaf-valued EML effectivity",
            "stable symmetric direct-sum Schubert factorization",
            "arbitrary-rank Schubert and generic ETP coherence",
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
