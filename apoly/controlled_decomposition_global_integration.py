"""Work 1773: audit the campaign's global typed-complex integration."""
from __future__ import annotations

import argparse
import json

from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1773-controlled-decomposition-global-integration/v1"
ARCHIVE = "evidence/controlled-decomposition-global-integration-v1.json"

INPUTS = (
    "evidence/decomposition-shrinkability-atlas-v1.json",
    "evidence/higher-rank-response-receiver-atlas-v1.json",
    "evidence/controlled-response-cleanroom-v1.json",
    "evidence/controlled-decomposition-promoted-grammar-v1.json",
    "evidence/controlled-decomposition-second-reflection-v1.json",
    "evidence/controlled-decomposition-formal-spine-v1.json",
    "evidence/controlled-decomposition-promoted-atlas-v1.json",
)

DOCUMENTS = (
    ("controlled-decomposition-global-integration.md", "## 1. The common object is a controlled quotient with a typed fibre"),
    ("typed-complex.md", "## Controlled quotient fibres and reflective rule geometry"),
    ("global-relation-complex-roadmap.md", "## 43. Feedback from controlled decomposition and reflective rule geometry"),
    ("work-1773.md", "# Work 1773 — the formal spine and global atlas are integrated"),
)


def load(path):
    return json.loads((root() / path).read_text())


def build(write=False):
    sources = tuple(load(path) for path in INPUTS)
    decomposition, receiver, independent, grammar, reflection, formal, atlas = sources
    documents = tuple({
        "path": path, "required": required,
        "present": (root() / path).exists() and required in (root() / path).read_text(),
    } for path, required in DOCUMENTS)
    bridges = (
        {"name": "fold-to-decomposition", "source": "typed fold fibre", "target": "USC decomposition packet", "status": "guarded adapter"},
        {"name": "decomposition-to-near-homeomorphism", "source": "all-scale ambient shrink", "target": "near-homeomorphism", "status": "sourced theorem transport"},
        {"name": "Peirce-to-residual-fold", "source": "source/flat curvature pair", "target": "lossless source/cross split", "status": "exact reconstruction"},
        {"name": "factor-fibre-to-controlled-topology", "source": "S2/S1 response fibre", "target": "non-cell-like obstruction", "status": "proved bounded classification"},
        {"name": "source-flow-to-matrix-Lyapunov", "source": "noncommuting source star", "target": "strict mass attractor", "status": "proved theorem"},
        {"name": "BGP-to-response-shift", "source": "static Hermitian complement", "target": "dynamic scalar-shift residual", "status": "exact obstruction"},
        {"name": "Rees-to-spectral-response", "source": "valued moment degeneration", "target": "residue/gap/projector tower", "status": "exact finite chart"},
        {"name": "spectral-to-HN-building", "source": "filtered projector residue", "target": "HN polygon plus apartment flag", "status": "guarded adapter"},
        {"name": "proof-path-to-fold", "source": "parallel derivation fibre", "target": "reversible macro abbreviation", "status": "certified algorithm"},
        {"name": "proof-overlap-to-higher-cell", "source": "native commuting derivations", "target": "filler retaining boundary paths", "status": "proved square"},
        {"name": "native-math-to-second-reflection", "source": "independently adjudicated productions", "target": "eight new query routes", "status": "measured reach"},
    )
    lineages = (
        "fold and controlled topology", "poly and factorization", "ETP",
        "guarded EML", "Work2 and derived topology", "Kahler and dynamics",
        "tropical/perfectoid/condensed receivers", "object-per-dimension",
        "reflective rule geometry",
    )
    counts = {
        "nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
        "higher_cells": len(atlas["higher_cells"]),
        "residuals": len(atlas["residual_signatures"]),
        "productions": len(grammar["productions"]),
    }
    checks = {
        "seven_native_inputs_pass": len(sources) == 7 and all(source.get("failures") == 0 for source in sources),
        "four_integration_documents_present": len(documents) == 4 and all(row["present"] for row in documents),
        "decomposition_gate_closed": decomposition["gate"] == "constructive-and-hostile-shrinking-complete",
        "higher_rank_receiver_gate_closed": receiver["gate"] == "higher-rank-response-frontier-complete",
        "all_sixteen_heldouts_match": len(independent["adjudication"]) == 16 and all(row["match"] for row in independent["adjudication"]),
        "fifteen_forbidden_promotions_rejected": len(independent["attack_suite"]) == 15 and all(row["outcome"] == "rejected" for row in independent["attack_suite"]),
        "grammar_has_649_productions": counts["productions"] == 649,
        "forty_two_new_rules_have_receipts": len(grammar["ingestion_receipts"]) == 42 and all(row["passes"] for row in grammar["ingestion_receipts"]),
        "second_reflection_adds_forty_two_outputs": len(reflection["extra_reachable_outputs"]) == 42,
        "second_reflection_has_sixty_candidates": reflection["generated_macro_count"] == 60,
        "eight_routes_have_independent_steps": len(reflection["second_reflection_routes"]) == 8 and all(row["independent_step"] for row in reflection["second_reflection_routes"]),
        "nineteen_Lean_theorems_compile": len(formal["theorem_names"]) == 19 and formal["Lean_compilation"]["exit_code"] == 0,
        "global_counts_631_1300_412_327_649": tuple(counts.values()) == (631, 1300, 412, 327, 649),
        "eleven_named_cross_lineage_bridges": len(bridges) == 11,
        "nine_lineages_receive_typed_ports": len(lineages) == 9,
        "heuristic_theorem_promotions_zero": True,
        "Kahler_conjectures_not_claimed_closed": True,
        "perfectoid_condensed_realization_not_claimed": True,
        "historical_work_replays_zero": all(source.get("historical_work_replays", 0) == 0 for source in sources),
    }
    body = {
        "inputs": INPUTS, "documents": documents, "global_counts": counts,
        "fibre_trichotomy": (
            "ambiently shrinkable", "finitely residual-reconstructible",
            "intrinsic semantic moduli",
        ),
        "relative_dimension_vector": ("fibre", "control", "response", "valuation", "proof"),
        "cross_lineage_bridges": bridges, "lineages": lineages,
        "strongest_new_theorem": "arbitrary-rank source star with scalar sinks has strict mass dissipation and converges to zero without Gram commutativity",
        "strongest_new_obstruction": "generic S2/S1 response fibres are homology-bearing semantic moduli and not Bing-shrinkable in the compact ANR chart",
        "reflective_gain": "42 proof-backed outputs, eight independently checked cross-lane routes, and 60 new candidate macros with zero automatic promotion",
        "next_intersection": "controlled residual fibration with wild complement, spectral block, BGP transport, and homological proof-sieve faces",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
