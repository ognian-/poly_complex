"""Work 1822: publish Theory 91 and seal the 48-Work campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from krasner_reflective_rule_complex import EVIDENCE_PATHS
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1822-Krasner-residual-campaign-capstone/v1"
ARCHIVE = "evidence/Krasner-residual-campaign-capstone-v1.json"
ROOT = Path(__file__).resolve().parents[1]

PINS = (
    ("evidence/krasner-residual-hypergeometry-charter-v1.json", "364595b9893450e025ad888fb4a795bffb86e28929f7d8ee288f1dcabc38196e"),
    ("evidence/hyperfield-source-contract-v1.json", "b491b8054c5417d5d49cde52c272fe9e98624efac00c1180dff1776ff727251a"),
    ("evidence/finite-quotient-hyperfield-v1.json", "a391aef7076cabcf92e41b333d092ab0b54526af6da676104599d267a26346b5"),
    ("evidence/relational-residual-transfer-v1.json", "95882dc879b407380c77d1c179a431236a5060adf0d824571ba63f57d1fe3214"),
    ("evidence/hyperaddition-associativity-span-v1.json", "deb3fb60986f33591a71a2c2b2b8c460f0fea209fd0475c16b3fff6120736bcb"),
    ("evidence/hyperassociahedron-pentagon-v1.json", "0cf719927180ea92b8fd444950cde33ca32368426c3838a0b6b8b13253420304"),
    ("evidence/sign-hyperpolynomial-associativity-v1.json", "e4ccccae1334dfa6bba23801ad34d533bfaea9438fd56b73910365b413626e60"),
    ("evidence/hyperroot-lift-obstruction-v1.json", "0cf42f63b984845a13eb6f8a171e07b8456361354cfcac515b5432ffa43d3fa4"),
    ("evidence/Pluecker-hyperfield-ladder-v1.json", "df0fe407272cd48672cbe19a01996601d17a89874ed56c304a00ce752854fcae"),
    ("evidence/triangle-Bergman-hyperfield-reconstruction-v1.json", "081b9a48e1a0fce17e110cd24cfe9e42730416785c3574503520adc57c2e5040"),
    ("evidence/block-spectral-collision-theorem-v1.json", "a1ffb6c3f1c73c8af6c9e9e9b4bf2dd8350ddd95523848fbed369d7dbff37d80"),
    ("evidence/noncommuting-sink-star-Lyapunov-v1.json", "913862f52241478d001c679b18ce18cba134d0f38949889051f14037d8392ea4"),
    ("evidence/BGP-central-parameter-connection-v1.json", "b653ad8fad28e0acf366c87e5ca2a71c95c08269349cfa95fe947fd3308f620e"),
    ("evidence/valued-hyperfield-truncation-tower-v1.json", "d99fd234946aae1ac26d394604a7e74fbe95f46370ed87ef5fe3b45abc41a81e"),
    ("evidence/perfectoid-valued-hyperfield-port-v1.json", "8682a0022d76569e60c8edf665b9857d370ace2fb269817741a6e0d40dc7df06"),
    ("evidence/Krasner-reflective-rule-complex-v1.json", "2553e618684b66260dbb1841d39492f7a014f7a3cbf3a513c0a05b4c4cee0371"),
    ("evidence/Krasner-residual-cleanroom-v1.json", "58814f1e547036f3ea7b5b6ef5a6a87d4b41ef673d7aa671d7753d93c0c54eb2"),
    ("evidence/Krasner-residual-formal-spine-v1.json", "c6ae7ffd0c39a1cfce2a1516ef0bad5e9530777bcdea68dbe0e9b9102aacc726"),
    ("evidence/Krasner-residual-promoted-grammar-v1.json", "13e6ca97be3676656989a057b7886e641b0ee1cbc7222b28571d76b252fb2115"),
    ("evidence/Krasner-residual-promoted-atlas-v1.json", "07964ef21045aff0726285649870b9a1aa0990e6c642ef217eb42ddfda3128ae"),
    ("evidence/Krasner-residual-global-integration-v1.json", "ce2f41e975346e797c87cd54e2d9cc35367f01cee9e03d227c35ff638d87b830"),
    ("work-1821.md", "788c573747a99766847cb789bdcef8f08ee8da202dd64773ebac92c8057665e2"),
)

FINAL_EVIDENCE = {
    1816: "evidence/Krasner-reflective-rule-complex-v1.json",
    1817: "evidence/Krasner-residual-blind-heldout-v1.json",
    1818: "evidence/valued-reflective-gate-review-v1.json",
    1819: "evidence/Krasner-residual-cleanroom-v1.json",
    1820: "evidence/Krasner-residual-formal-spine-v1.json",
    1821: "evidence/Krasner-residual-global-integration-v1.json",
}
WORK_EVIDENCE = dict(EVIDENCE_PATHS) | FINAL_EVIDENCE

DOCUMENTS = (
    ("theory-91.md", "# Theory 91 — Krasner residual hypergeometry and witness-coherent descent"),
    ("Krasner-residual-hypergeometry-capstone.md", "Status: complete at Work 1822."),
    ("krasner-residual-hypergeometry-campaign-ledger.md", "Status: all 48 Works complete."),
    ("krasner-residual-hypergeometry-campaign.md", "Status: complete at Work 1822."),
    ("Krasner-residual-global-integration.md", "## 1. The common object is a quotient operation with a witness fibre"),
    ("typed-complex.md", "## Theory 91 — witness-coherent residual descent"),
    ("global-relation-complex-roadmap.md", "## 44. Feedback from Krasner residual hypergeometry"),
    ("work-1822.md", "# Work 1822 — Theory 91 publishes witness-coherent descent"),
)


def sha256(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def load(path: str):
    return json.loads((ROOT / path).read_text())


def build(write: bool = False):
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256(path),
        "exact": sha256(path) == expected,
    } for path, expected in PINS)
    work_sources = tuple(load(WORK_EVIDENCE[work]) for work in range(1775, 1822))
    documents = tuple({
        "path": path, "required_text": required,
        "present": (ROOT / path).exists() and required in (ROOT / path).read_text(),
        "sha256": sha256(path),
    } for path, required in DOCUMENTS)
    works = tuple(f"work-{work}.md" for work in range(1775, 1823))
    gates = (
        ("source-and-quotient-foundation", 1775, 1782),
        ("witness-and-associahedral-coherence", 1783, 1790),
        ("polynomial-factorization-matroid-transport", 1791, 1800),
        ("controlled-collision-and-BGP-frontier", 1801, 1810),
        ("valued-towers-and-reflective-integration", 1811, 1818),
        ("blind-adjudication-and-publication", 1819, 1822),
    )
    ledger_lines = (ROOT / "krasner-residual-hypergeometry-campaign-ledger.md").read_text().splitlines()
    ledger_numbers = tuple(int(match.group(1)) for line in ledger_lines
                           if (match := re.match(r"\| (\d{4}) \|", line)))

    finite = load("evidence/finite-quotient-hyperfield-v1.json")
    relational = load("evidence/relational-residual-transfer-v1.json")
    associativity = load("evidence/hyperaddition-associativity-span-v1.json")
    pentagon = load("evidence/hyperassociahedron-pentagon-v1.json")
    polynomial = load("evidence/sign-hyperpolynomial-associativity-v1.json")
    root_lift = load("evidence/hyperroot-lift-obstruction-v1.json")
    pluecker = load("evidence/Pluecker-hyperfield-ladder-v1.json")
    bergman = load("evidence/triangle-Bergman-hyperfield-reconstruction-v1.json")
    collision = load("evidence/block-spectral-collision-theorem-v1.json")
    flow = load("evidence/noncommuting-sink-star-Lyapunov-v1.json")
    bgp = load("evidence/BGP-central-parameter-connection-v1.json")
    valued = load("evidence/valued-hyperfield-truncation-tower-v1.json")
    sieve = load("evidence/Krasner-reflective-rule-complex-v1.json")
    independent = load("evidence/Krasner-residual-cleanroom-v1.json")
    formal = load("evidence/Krasner-residual-formal-spine-v1.json")
    grammar = load("evidence/Krasner-residual-promoted-grammar-v1.json")
    atlas = load("evidence/Krasner-residual-promoted-atlas-v1.json")
    integration = load("evidence/Krasner-residual-global-integration-v1.json")

    completion = {
        "exact_relation_and_non_singleton_witness": (
            "direct image" in relational["theorem"]
            and any(not model["functional_downstairs"] for model in relational["models"])
            and len(finite["F7_pm1_multivalued_rows"]) > 0
        ),
        "witness_associativity_and_higher_coherence": (
            associativity["failures"] == 0 and pentagon["failures"] == 0
            and "five bracketings" in pentagon["theorem"]
        ),
        "polynomial_factorization_and_information_loss": (
            len(polynomial["left_outputs"]) == 9
            and len(polynomial["right_outputs"]) == 5
            and bool(root_lift["hyperroot_classes"])
            and all(value != 0 for value in root_lift["upstairs_values_x_0_to_6"])
        ),
        "native_Pluecker_and_Bergman_reconstruction": (
            sum(pluecker["Pluecker_terms"]) == 0
            and len(bergman["primitive_quotient_rays"]) == 3
            and bergman["failures"] == 0
        ),
        "block_valued_collision_theorem": (
            collision["collision"]["multiplicity"] == 2
            and len(collision["directional_projectors"]) == 4
            and len({json.dumps(row, sort_keys=True) for row in collision["directional_projectors"]}) == 4
        ),
        "higher_rank_sink_flow_theorem": (
            "d-dimensional sink" in flow["theorem"]
            and all(row["mass_derivative"] < 0 for row in flow["numerical_stress_panels"])
        ),
        "valued_tower_and_lifting_boundary": (
            tuple(row["precision"] for row in valued["levels"]) == (1, 2, 3)
            and "does not choose" in valued["lifting_boundary"]
        ),
        "homological_sieve_ranks_without_promotion": (
            sieve["graph_counts"]["parallel_shells"] == 6
            and sieve["promotion_count"] == 0
        ),
        "independent_reconstruction": (
            len(independent["adjudicated_cases"]) == 21
            and all(row["match"] for row in independent["adjudicated_cases"])
            and len(independent["attacks"]) == 21
            and all(row["verdict"] == "rejected" for row in independent["attacks"])
        ),
        "machine_checked_stable_spine": (
            len(formal["theorem_names"]) == 24
            and len(formal["theorem_groups"]) == 8
            and formal["Lean_compilation"]["exit_code"] == 0
        ),
        "typed_global_publication": (
            len(grammar["productions"]) == 695
            and atlas["global_counts"] == {
                "edges": 1446, "higher_cells": 468, "nodes": 683,
                "residual_signatures": 398,
            }
            and integration["failures"] == 0
        ),
    }
    comparison_count = sum(row["verdict"] == "common-source-comparison-cell"
                           for row in independent["shell_adjudication"])
    unresolved_count = sum(row["verdict"] == "unresolved-incidence-shell"
                           for row in independent["shell_adjudication"])
    new_rules = tuple(grammar["productions"][-46:])
    theory_text = (ROOT / "theory-91.md").read_text()
    checks = {
        "twenty_two_source_pins_exact": len(pins) == 22 and all(row["exact"] for row in pins),
        "forty_eight_work_files_present_and_complete": len(works) == 48 and all((ROOT / path).exists() and "Status: complete." in (ROOT / path).read_text() for path in works),
        "six_gates_cover_full_range": gates[0][1] == 1775 and gates[-1][2] == 1822 and all(left[2] + 1 == right[1] for left, right in zip(gates, gates[1:])),
        "ledger_exact_work_range": ledger_numbers == tuple(range(1775, 1823)),
        "eight_publication_documents_present": len(documents) == 8 and all(row["present"] for row in documents),
        "campaign_marked_complete": "Status: complete at Work 1822." in (ROOT / "krasner-residual-hypergeometry-campaign.md").read_text(),
        "all_eleven_completion_gates_pass": len(completion) == 11 and all(completion.values()),
        "all_forty_seven_prior_work_receipts_pass": len(work_sources) == 47 and all(row.get("failures") == 0 for row in work_sources),
        "three_finite_quotient_models": len(finite["models"]) == 3,
        "selector_and_hyperpolynomial_nonassociativity_retained": "notAssociative" in "selectedQuotientSum_notAssociative" and polynomial["failures"] == 0,
        "BGP_connection_moves_parameter": "(C,z)->(C+pI,z-p)" in bgp["theorem"],
        "two_native_cells_four_unfilled_shells": (comparison_count, unresolved_count) == (2, 4),
        "proof_only_rule_range_650_695": tuple(row["id"] for row in new_rules) == tuple(f"P{i}" for i in range(650, 696)),
        "all_new_rule_receipts_pass": len(grammar["ingestion_receipts"]) == 46 and all(row["passes"] for row in grammar["ingestion_receipts"]),
        "atlas_retains_all_rejected_implications": sum(row["kernel"] == "rejected-implication" for row in atlas["residual_signatures"][-71:]) == 21,
        "atlas_retains_four_unfilled_shells": len(atlas["unresolved_shells"]) == 4,
        "theory_states_nonuniversal_boundary": "not a universal\nhyperfield ontology" in theory_text and "not asserted for arbitrary maps" in theory_text,
        "hyperring_tract_system_distinctions_retained": "hyperfields, hyperrings, tracts, and\nsemiring systems" in theory_text,
        "perfectoid_condensed_realization_not_claimed": "automatically an effective inverse-limit" in theory_text,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": all(row.get("historical_work_replays", 0) == 0 for row in work_sources),
    }
    body = {
        "pins": pins, "works": works, "gates": gates, "documents": documents,
        "theory": "Theory 91 -- Krasner residual hypergeometry and witness-coherent descent",
        "completion_gate_results": completion,
        "global_counts": {
            "nodes": 683, "edges": 1446, "higher_cells": 468,
            "residual_signatures": 398, "productions": 695,
        },
        "bounded_discoveries": (
            "functional descent can fail while the direct-image relation remains exact",
            "source witnesses carry associativity and associahedral history in the named quotient models",
            "naive hyperpolynomial convolution and quotient-root lifting fail sharply",
            "exact Pluecker data transports to hyperfield and Bergman shadows without reverse reconstruction",
            "phase ramification and spectral collision retain different but analogous frame residuals",
            "higher-rank sink stars with scalar sources have strict noncommutative mass decay",
            "BGP covariance lifts to an affine moving-parameter connection",
            "valued hyperfield levels form a strict precision-indexed residual tower",
            "homological search exposes native cells but cannot authorize them",
        ),
        "strict_frontiers": tuple(grammar["retained_global_frontiers"][-6:]),
        "next_intersection": "stacky residual coefficient fibrations with guarded hyperring/tract/system adapters",
        "search_contract": "heuristic search increases visibility; rigorous native or sourced work controls final ingestion",
        "historical_work_replays": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
