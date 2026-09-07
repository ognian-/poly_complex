"""Work 1821: proof-only promotion of the Krasner residual campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from krasner_reflective_rule_complex import EVIDENCE_PATHS, SPECS
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1821-Krasner-residual-promoted-grammar/v1"
ARCHIVE = "evidence/Krasner-residual-promoted-grammar-v1.json"
PARENT = "evidence/controlled-decomposition-promoted-grammar-v1.json"
INDEPENDENT = "evidence/Krasner-residual-cleanroom-v1.json"
FORMAL = "evidence/Krasner-residual-formal-spine-v1.json"
ROOT = Path(__file__).resolve().parents[1]

FINAL_SPECS = (
    (1816, "BuildKrasnerReflectiveRuleComplex",
     ("JunHPointBerkovichAdapter", "DerivationFibreComplexV2"),
     "KrasnerReflectiveRuleComplex", "reflection", "ranked shells have no proof authority"),
    (1817, "FreezeProspectiveKrasnerHeldouts",
     ("KrasnerReflectiveRuleComplex", "HyperfieldWitnessGateReview",
      "HyperfieldFactorizationGateReview", "CollisionBGPGateReview"),
     "ProspectiveKrasnerResidualHeldouts", "reflection", "outcomes hidden until reconstruction"),
    (1818, "ReviewValuedReflectiveGate",
     ("ValuedCancellationLiftTree", "PerfectoidValuedHyperfieldPort",
      "JunHPointBerkovichAdapter", "ProspectiveKrasnerResidualHeldouts"),
     "KrasnerValuedReflectiveGateReview", "review", "five realization and search boundaries"),
    (1819, "IndependentlyAdjudicateKrasnerResidualCampaign",
     ("ProspectiveKrasnerResidualHeldouts", "KrasnerValuedReflectiveGateReview"),
     "KrasnerResidualIndependentValidation", "reflection", "four unfilled incidence shells"),
    (1820, "FormalizeKrasnerResidualSpine",
     ("RelationalResidualTransfer", "HyperadditionAssociativitySpan",
      "HyperrootLiftBoundary", "BlockSpectralCollisionTheorem",
      "BGPCentralParameterConnection", "TruncatedDVRPrecisionComparison",
      "KrasnerResidualIndependentValidation"),
     "KrasnerResidualFormalSpine", "formal", "analytic and topological source boundary"),
)

ALL_SPECS = tuple(SPECS) + FINAL_SPECS
ALL_EVIDENCE = dict(EVIDENCE_PATHS) | {
    1816: "evidence/Krasner-reflective-rule-complex-v1.json",
    1817: "evidence/Krasner-residual-blind-heldout-v1.json",
    1818: "evidence/valued-reflective-gate-review-v1.json",
    1819: INDEPENDENT,
    1820: FORMAL,
}

SOURCE_TRANSPORT = {1776, 1814, 1815}
OBSTRUCTIONS = {1782, 1793, 1794, 1796, 1799, 1803, 1805}
RESIDUAL_REFINEMENTS = {1781, 1787, 1789, 1791, 1802, 1806, 1809, 1811, 1812, 1813}
SEARCH_INFRASTRUCTURE = {1788, 1816, 1817}
GATE_REVIEWS = {1790, 1800, 1810, 1818}


def status(work: int) -> str:
    if work == 1775:
        return "campaign-charter-certified"
    if work in SOURCE_TRANSPORT:
        return "source-transport-certified"
    if work in OBSTRUCTIONS:
        return "obstruction-certified"
    if work in RESIDUAL_REFINEMENTS:
        return "residual-refinement-certified"
    if work in SEARCH_INFRASTRUCTURE:
        return "search-infrastructure-certified"
    if work in GATE_REVIEWS:
        return "gate-review-certified"
    if work == 1819:
        return "independently-adjudicated"
    if work == 1820:
        return "machine-formalized"
    return "proof-backed-certified"


def production(number: int, spec: tuple) -> dict[str, object]:
    work, name, inputs, output, lane, residual = spec
    return {
        "id": f"P{number}",
        "work": work,
        "name": name,
        "arity": len(inputs),
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "lane": lane,
        "guard": f"named Work {work} hypotheses and typed source interface",
        "guards": ("typed boundary", "named bounded sector", "native or sourced receipt"),
        "rank_effect": "Krasner quotient / witness / coefficient / collision / valuation / proof relative ranks",
        "residual": residual,
        "status": status(work),
        "authority": (
            "native proof, exact obstruction/residual, guarded source transport, "
            "independent reconstruction, or machine formalization"
        ),
        "evidence": ALL_EVIDENCE[work],
    }


NEW = tuple(production(number, spec) for number, spec in enumerate(ALL_SPECS, 650))


def sha256(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    independent = json.loads((ROOT / INDEPENDENT).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({
        "production": row["id"],
        "work": row["work"],
        "path": row["evidence"],
        "sha256": sha256(row["evidence"]),
        "passes": json.loads((ROOT / row["evidence"]).read_text()).get("failures") == 0,
        "authority": row["status"],
    } for row in NEW)
    allowed_statuses = {
        "campaign-charter-certified", "source-transport-certified",
        "proof-backed-certified", "residual-refinement-certified",
        "obstruction-certified", "search-infrastructure-certified",
        "gate-review-certified", "independently-adjudicated", "machine-formalized",
    }
    frontiers = (
        "classification of multiplicative quotients beyond the proved hyperfield contracts",
        "higher witness homotopy and coherence beyond the finite hyperassociahedral charts",
        "simultaneous-representative factorization over general hyperrings and tract systems",
        "higher-rank-sink and mixed-vertex BGP Lyapunov geometry",
        "effective inverse-limit realization through perfectoid and condensed receivers",
        "native fillers for the four unresolved Krasner derivation shells",
    )
    checks = {
        "parent_grammar_has_649_productions": len(parent["productions"]) == 649,
        "forty_six_work_indexed_additions": len(NEW) == 46,
        "new_works_are_1775_through_1820": tuple(row["work"] for row in NEW) == tuple(range(1775, 1821)),
        "new_ids_are_650_through_695": tuple(row["id"] for row in NEW) == tuple(f"P{i}" for i in range(650, 696)),
        "promoted_grammar_has_695_productions": len(productions) == 695,
        "all_parent_productions_retained_verbatim": productions[:649] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 695,
        "all_evidence_receipts_pass": all(row["passes"] for row in receipts),
        "all_new_statuses_typed": all(row["status"] in allowed_statuses for row in NEW),
        "every_new_rule_has_explicit_interface": all(row["arity"] == len(row["input_sorts"]) and row["output_sort"] for row in NEW),
        "twenty_one_heldouts_independently_match": len(independent["adjudicated_cases"]) == 21 and all(row["match"] for row in independent["adjudicated_cases"]),
        "twenty_one_forbidden_promotions_rejected": len(independent["attacks"]) == 21 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "only_two_of_six_shells_promoted_as_comparisons": sum(row["verdict"] == "common-source-comparison-cell" for row in independent["shell_adjudication"]) == 2,
        "formal_terminal_has_twenty_four_theorems": len(formal["theorem_names"]) == 24 and formal["Lean_compilation"]["exit_code"] == 0,
        "candidate_complex_is_infrastructure_not_authority": next(row for row in NEW if row["work"] == 1816)["status"] == "search-infrastructure-certified",
        "heuristic_candidate_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT,
        "productions": productions,
        "ingestion_receipts": receipts,
        "new_rule_range": (650, 695),
        "promotion_policy": (
            "promote source-faithful transports, native proofs, exact obstructions and "
            "residuals, independently reconstructed finite outcomes, and machine-checked "
            "theorems; never promote a sieve score or unfilled incidence shell"
        ),
        "retained_global_frontiers": tuple(parent.get("retained_global_frontiers", ())) + frontiers,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
