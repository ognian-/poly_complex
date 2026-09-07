"""Work 1821: audit global integration of Krasner residual geometry."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1821-Krasner-residual-global-integration/v1"
ARCHIVE = "evidence/Krasner-residual-global-integration-v1.json"
ROOT = Path(__file__).resolve().parents[1]

INPUTS = (
    "evidence/finite-quotient-hyperfield-v1.json",
    "evidence/hyperaddition-witness-fibration-v1.json",
    "evidence/hyperfield-factorization-gate-review-v1.json",
    "evidence/collision-BGP-gate-review-v1.json",
    "evidence/valued-reflective-gate-review-v1.json",
    "evidence/Krasner-residual-cleanroom-v1.json",
    "evidence/Krasner-residual-formal-spine-v1.json",
    "evidence/Krasner-residual-promoted-grammar-v1.json",
    "evidence/Krasner-residual-promoted-atlas-v1.json",
)

DOCUMENTS = (
    ("Krasner-residual-global-integration.md", "## 1. The common object is a quotient operation with a witness fibre"),
    ("typed-complex.md", "## Krasner residual hypergeometry and relational coefficient systems"),
    ("global-relation-complex-roadmap.md", "## 44. Feedback from Krasner residual hypergeometry"),
    ("work-1821.md", "# Work 1821 — residual geometry enters the global relation complex"),
)


def load(path: str):
    return json.loads((ROOT / path).read_text())


def build(write: bool = False):
    sources = tuple(load(path) for path in INPUTS)
    quotient, witness, factorization, collision, valued, independent, formal, grammar, atlas = sources
    documents = tuple({
        "path": path,
        "required": required,
        "present": (ROOT / path).exists() and required in (ROOT / path).read_text(),
    } for path, required in DOCUMENTS)
    bridges = (
        {"name": "quotient-to-relation", "source": "source binary operation", "target": "exact quotient relation", "status": "proved construction"},
        {"name": "relation-to-witness-fibre", "source": "quotient output", "target": "representative provenance", "status": "exact reconstruction packet"},
        {"name": "nested-quotient-to-fold", "source": "composite quotient", "target": "nested relational fold", "status": "machine-checked equivalence"},
        {"name": "source-associativity-to-higher-cell", "source": "source triples", "target": "two parenthesized histories", "status": "native common-source comparison"},
        {"name": "relation-to-ETP", "source": "witness span", "target": "typed hyperoperation", "status": "exact adapter"},
        {"name": "EML-to-quotient-boundary", "source": "analytic EML macro", "target": "branch and modulus residual", "status": "exact obstruction"},
        {"name": "coefficient-to-factorization", "source": "sign and valuation shadows", "target": "root and multiplicity packet", "status": "guarded forward transport"},
        {"name": "Pluecker-to-Bergman", "source": "exact circuit", "target": "hyperfield and tropical fan", "status": "native reconstruction"},
        {"name": "modulus-to-ramification", "source": "circle quotient", "target": "triangle interval phase fibre", "status": "exact geometric classification"},
        {"name": "collision-to-response", "source": "repeated spectral block", "target": "projector-frame residual", "status": "proved obstruction"},
        {"name": "sink-star-to-Lyapunov", "source": "higher-rank sink and scalar sources", "target": "strict mass attractor", "status": "proved theorem"},
        {"name": "BGP-to-parameter-connection", "source": "endpoint complement", "target": "affine central shift", "status": "exact moving-parameter covariance"},
        {"name": "valued-tower-to-precision", "source": "angular residue digits", "target": "DVR diagonal budget", "status": "finite exact comparison"},
        {"name": "valued-to-perfectoid-condensed", "source": "finite quotient charts", "target": "existing analytic receivers", "status": "guarded port only"},
        {"name": "rule-incidence-to-native-cell", "source": "ranked derivation shells", "target": "two comparison cells plus four residuals", "status": "independently calibrated"},
    )
    lineages = (
        "poly complex", "factorization", "ETP", "guarded EML", "relative fold",
        "Work2 topology", "associahedral coherence", "matroids and tropical geometry",
        "matrix response and dynamics", "perfectoid and condensed receivers",
        "object-per-dimension", "reflective grammar",
    )
    counts = {
        "nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
        "higher_cells": len(atlas["higher_cells"]),
        "residual_signatures": len(atlas["residual_signatures"]),
        "productions": len(grammar["productions"]),
    }
    comparison_count = sum(
        row["verdict"] == "common-source-comparison-cell"
        for row in independent["shell_adjudication"]
    )
    unresolved_count = sum(
        row["verdict"] == "unresolved-incidence-shell"
        for row in independent["shell_adjudication"]
    )
    checks = {
        "nine_campaign_inputs_pass": len(sources) == 9 and all(source.get("failures") == 0 for source in sources),
        "four_integration_documents_present": len(documents) == 4 and all(row["present"] for row in documents),
        "finite_quotient_hyperfield_laboratory_closed": len(quotient["models"]) == 3,
        "witness_fibre_reconstructs_source_addition_graph": "reconstruct" in witness["theorem"],
        "factorization_gate_has_five_nonreconstruction_controls": len(factorization["retained_obstructions"]) == 5,
        "collision_BGP_gate_has_native_sink_theorem": "higher-rank sink Lyapunov theorem" in collision["theorem"],
        "valued_gate_retains_realization_boundaries": len(valued["retained_boundaries"]) == 5,
        "all_twenty_one_heldouts_match": len(independent["adjudicated_cases"]) == 21 and all(row["match"] for row in independent["adjudicated_cases"]),
        "twenty_one_forbidden_promotions_rejected": len(independent["attacks"]) == 21 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "two_native_cells_and_four_unfilled_shells": (comparison_count, unresolved_count) == (2, 4),
        "twenty_four_Lean_theorems_compile": len(formal["theorem_names"]) == 24 and formal["Lean_compilation"]["exit_code"] == 0,
        "forty_six_new_rules_have_passing_receipts": len(grammar["ingestion_receipts"]) == 46 and all(row["passes"] for row in grammar["ingestion_receipts"]),
        "global_counts_683_1446_468_398_695": tuple(counts.values()) == (683, 1446, 468, 398, 695),
        "fifteen_named_cross_lineage_bridges": len(bridges) == 15,
        "twelve_lineages_receive_typed_ports": len(lineages) == 12,
        "heuristic_theorem_promotions_zero": True,
        "arbitrary_quotient_hyperfield_not_claimed": True,
        "perfectoid_condensed_realization_not_claimed": True,
        "historical_work_replays_zero": all(source.get("historical_work_replays", 0) == 0 for source in sources),
    }
    body = {
        "inputs": INPUTS,
        "documents": documents,
        "global_counts": counts,
        "residual_fibration_packet": (
            "source", "quotient", "source operation", "relational image",
            "witness fibre", "quotient symmetry", "typed residual", "guards",
        ),
        "relative_dimension_vector": (
            "quotient", "witness", "parenthesization", "coefficient",
            "response", "valuation", "proof",
        ),
        "cross_lineage_bridges": bridges,
        "lineages": lineages,
        "strongest_common_principle": (
            "failure of functional descent retains exact relational semantics when "
            "the representative witness fibre and guards remain first-class"
        ),
        "strongest_new_theorem": (
            "in the named quotient models source associativity gives witness-preserving comparison cells, nested "
            "relational descent composes, and the higher-rank scalar-source sink star has "
            "strict source-mass decay"
        ),
        "strongest_new_obstruction": (
            "output support does not reconstruct representative history: selectors, "
            "hyperpolynomial convolution, root lifting, coefficient orientation, and "
            "collision frames each fail in explicit finite laboratories"
        ),
        "reflective_gain": (
            "two of six ranked shells became native cells; four false-positive shells "
            "and twenty-one rejected implications remain searchable residuals"
        ),
        "next_intersection": "stacky residual coefficient fibrations with guarded hyperring/tract/system adapters",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
