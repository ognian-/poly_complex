#!/usr/bin/env python3
"""Work 2116: audit and seal the Natural Correspondence Frontier."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2116-natural-correspondence-frontier-capstone/v1"
ARCHIVE = "evidence/Natural-correspondence-frontier-capstone-v1.json"
THEORY = "theory-99.md"
THEORY_SHA = "f723cf3c7b4fd4330c449dafe30f5471f0a8af08a5db76cf621e9ee07327ce3f"
PINS = {
    "evidence/Natural-correspondence-frontier-charter-v1.json": "5170f632543750df2d5df97b98e7c15ed58855be2a2d6edea2dd1c44d9176162",
    "evidence/Natural-correspondence-source-freeze-v1.json": "8fd1d356a9edb72a7b47cb06714df48d75866b3cecb8b9a7c85ab0622d3c42ec",
    "evidence/Residual-local-system-naturality-v1.json": "cf3be8fb1a56fedc36dddfc3f1183076c5022bff6ee6ea16203809eb6c43efa0",
    "evidence/Residual-triangle-cocycle-v1.json": "d6cea9369add1883d05e08a977b260f966464ecbb3e221d7fd6738b9144337a8",
    "evidence/Dependent-residual-totalization-v1.json": "d6418155794a02f0b18c7cbbda32c82d0d7e86ae869315cede86e172433d0446",
    "evidence/Residual-holonomy-normal-form-v1.json": "3b1c0f05e5dc04fc2bf0a1eb96fe55fbde8e8048515758c4a58146d614d29038",
    "evidence/Finite-pull-push-Beck-Chevalley-v1.json": "0af3bd26b64455aaf88a1a091c77ebbde6926a3703916310dfe7e71a3594bf2d",
    "evidence/Finite-trace-Fubini-projection-jets-v1.json": "c01bf8e2a6e4b341adc308b6db89ff958e01d0c65e090b90b1680fb499556be2",
    "evidence/Finite-correspondence-witness-composition-v1.json": "8278b4158508cc342f677fbaff406f450dca5a4326a1c1fde83f68bca1c51913",
    "evidence/Equivariant-relational-trace-duality-v1.json": "52d28d1ba6a07af132083c5d7cc16406447709ac11e0cfdc32c456c7a5553d1e",
    "evidence/Trace-schema-carrier-gate-v1.json": "526860abc9ef951668f9ecb87860b059bc4b5466527aaa77e0646202864f38a4",
    "evidence/Derived-A2-reflection-laboratory-v1.json": "9598b6365eb5e367f4d88e535a9dce0886db7a939b190e7a612252dcd70d6e4f",
    "evidence/Derived-A2-central-shift-carrier-v1.json": "4d03fc1b5c2197dc153a594f1fba4e5659a3151ee7ef2ee0d410196adf414f66",
    "evidence/Derived-A2-shifted-braid-naturality-v1.json": "d8ff3979ffb7a0b6d5dcdb2c38145b2d7c9048a1f870def7190a54e364e2e735",
    "evidence/Parabolic-A2-braid-embedding-v1.json": "fe119eab55ee72eab9e1fa8c2b5909bf4f43c3dfb58ca688529489df0d0ef151",
    "evidence/EML-BGP-shifted-branch-connection-v1.json": "970b969cf5d1cec2b6eff1c518a3c3eb4f8e8fc008971d760856aec11f4c7002",
    "evidence/Typed-correspondence-envelope-v1.json": "eddd41332be60ba745712c8df07874bcfecd0c135dea63251db7b4661a36990f",
    "evidence/Transport-trace-interchanger-v1.json": "4d4bdf3d9347325606b15268f125055f7b8976c3d4453cde22564acbc385610f",
    "evidence/Natural-correspondence-prospective-query-suite-v1.json": "592ef85459eeedebfd7ceec800379c2e086cf1a71e823d39cc23bb6cb38dfda5",
    "evidence/Natural-correspondence-answer-blind-search-v1.json": "ed1076e6c099ccb843f0513c12d5d98e907be866f8d0894cfc9a3e782b7a18f0",
    "evidence/Natural-correspondence-independent-reconstruction-v1.json": "68b3ae6bab19b104bd8a6327e71e5cc3959a2b2bc51e849e1dda812d4ee83752",
    "evidence/Natural-correspondence-formal-gate-v1.json": "2bd17edb639aafd5c91331f8c0e2bdd239ca3a0c023bc4a406a7cee3aaceeb02",
    "evidence/Natural-correspondence-promoted-grammar-v1.json": "b67927d8bd6114f2c52c3525013daec1cba0ad97725160a40648613d5b095205",
    "evidence/Natural-correspondence-promoted-atlas-v1.json": "6431f8dc972b17edf9b9790306957f692f6971855a0b707dbe6c443810263f9a",
}


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    residual = receipts["evidence/Residual-triangle-cocycle-v1.json"]
    beck = receipts["evidence/Finite-pull-push-Beck-Chevalley-v1.json"]
    fubini = receipts["evidence/Finite-trace-Fubini-projection-jets-v1.json"]
    correspondence = receipts["evidence/Finite-correspondence-witness-composition-v1.json"]
    relational = receipts["evidence/Equivariant-relational-trace-duality-v1.json"]
    bgp = receipts["evidence/Derived-A2-shifted-braid-naturality-v1.json"]
    parabolic = receipts["evidence/Parabolic-A2-braid-embedding-v1.json"]
    eml = receipts["evidence/EML-BGP-shifted-branch-connection-v1.json"]
    envelope = receipts["evidence/Typed-correspondence-envelope-v1.json"]
    interchanger = receipts["evidence/Transport-trace-interchanger-v1.json"]
    query = receipts["evidence/Natural-correspondence-prospective-query-suite-v1.json"]
    search = receipts["evidence/Natural-correspondence-answer-blind-search-v1.json"]
    review = receipts["evidence/Natural-correspondence-independent-reconstruction-v1.json"]
    formal = receipts["evidence/Natural-correspondence-formal-gate-v1.json"]
    grammar = receipts["evidence/Natural-correspondence-promoted-grammar-v1.json"]
    atlas = receipts["evidence/Natural-correspondence-promoted-atlas-v1.json"]
    theory = (ROOT / THEORY).read_text()
    work_documents = tuple(ROOT / f"work-{work}.md" for work in range(2093, 2117))
    subjects = subprocess.run(
        ("git", "log", "--format=%s"), cwd=ROOT, text=True,
        capture_output=True, check=True,
    ).stdout.splitlines()
    commit_counts = {work: subjects.count(f"Work {work}") for work in range(2093, 2116)}
    dispositions = {row["id"]: row["disposition"] for row in review["adjudications"]}
    checks = {
        "twenty_four_inputs_pinned": len(PINS) == 24 and all(
            receipts[path]["archive_digest"] == digest and receipts[path]["failures"] == 0
            for path, digest in PINS.items()
        ),
        "theory_99_digest_exact": sha(THEORY) == THEORY_SHA,
        "all_twenty_four_work_documents_complete": len(work_documents) == 24 and all(
            path.exists() and "Status: complete" in path.read_text() for path in work_documents
        ),
        "prepublication_works_have_distinct_commits": all(count == 1 for count in commit_counts.values()),
        "residual_gauge_and_Bianchi_exact": residual["checks"]["triangle_defect_is_gauge_covariant"]
            and residual["checks"]["nonabelian_bianchi_has_no_failure"],
        "Beck_Chevalley_is_witness_level": beck["checks"]["all_pullback_witness_maps_are_bijections"]
            and beck["checks"]["hostile_square_is_not_pullback"],
        "Fubini_projection_and_jets_exact": fubini["checks"]["all_Fubini_witness_bijections_exact"]
            and fubini["checks"]["projection_formula_has_no_failure"]
            and fubini["checks"]["jets_checked_through_order_four"],
        "correspondence_composition_and_HDag_adapter_exact": correspondence["checks"]["span_linearization_composes_by_matrix_multiplication"]
            and correspondence["checks"]["HDAG_joint_witness_shape_is_fibre_product"],
        "relational_descent_and_duality_guarded": relational["checks"]["quotient_relation_functional_iff_orbit_constant"]
            and relational["checks"]["dual_is_span_reversal_not_inverse_function"],
        "derived_A2_comparison_natural_and_shifted": bgp["checks"]["quasi_isomorphism_zigzag_localizes_to_natural_isomorphism"]
            and bgp["checks"]["unshifted_derived_braid_rejected"],
        "parabolic_cell_and_ambient_obstruction_both_retained": parabolic["checks"]["supported_image_is_Serre"]
            and parabolic["checks"]["ambient_BGP_promotion_rejected"],
        "EML_metric_connection_is_flat_and_guarded": eml["checks"]["branch_connection_is_flat"]
            and eml["checks"]["metric_and_coordinate_dependence_retained_as_guard"]
            and eml["checks"]["second_jet_germs_not_identified"],
        "typed_envelope_has_four_relative_ranks": envelope["checks"]["four_relative_cell_ranks"]
            and envelope["checks"]["relative_rank_not_absolute_operation_dimension"],
        "trace_interchanger_and_kernel_exact": interchanger["checks"]["operator_interchange_iff_map_equivariance"]
            and interchanger["checks"]["vertical_trace_isotropy_has_product_factorial_order"]
            and interchanger["checks"]["hostile_scalar_trace_cannot_see_vertical_curvature"],
        "sixteen_queries_were_frozen_without_answers": len(query["queries"]) == 16
            and query["checks"]["no_adjudication_fields_exposed"],
        "all_946_blind_routes_retained_without_authority": search["total_retained_routes"] == 946
            and search["promotion_power"] == "none",
        "four_validations_six_promotions_two_criteria_four_open": review["summary"] == {
            "confirmed_old_guarded_instances": 4,
            "remaining_open_old_instances": 4,
            "new_general_or_guarded_promotions": 6,
            "new_sharp_criteria_or_interface_principles": 2,
        },
        "R03_and_R11_remain_open": all(
            dispositions[key] == "open-with-exact-obstruction"
            for key in ("O-R03-FOLD", "O-R03-DESCENT", "O-R11-FOLD", "O-R11-DESCENT")
        ),
        "eighteen_formal_theorems_warning_free": len(formal["theorem_names"]) == 18
            and formal["Lean_compilation"]["exit_code"] == 0
            and formal["Lean_compilation"]["stdout"] == formal["Lean_compilation"]["stderr"] == "",
        "grammar_count_995": len(grammar["productions"]) == 995,
        "atlas_counts_exact": atlas["global_counts"] == {
            "nodes": 1064, "edges": 2190, "higher_cells": 2395,
            "residual_signatures": 1321, "proof_routes": 22733,
        },
        "atlas_retains_all_new_search_review_and_formal_routes": atlas["route_counts"]["blind-route"] == 946
            and atlas["route_counts"]["independent-review"] == 16
            and atlas["route_counts"]["formal-theorem"] == 18,
        "theory_states_scope_boundary_and_successor": all(token in theory for token in (
            "Natural Correspondence theorem", "totalizer-kernel principle",
            "Exact boundary", "Observer-Isotropy", "Relative Kan",
            "Freeze evidence, not ontology",
        )),
        "campaign_document_closed": "Status: complete at Work 2116" in (
            ROOT / "natural-correspondence-frontier.md"
        ).read_text(),
        "historical_work_replays_zero": all(
            receipt.get("historical_work_replays") == 0 for receipt in receipts.values()
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "audited campaign capstone with theorem, guarded instance, obstruction, and search authority separated",
        "works": (2093, 2116),
        "work_count": 24,
        "theory": THEORY,
        "source_pins": tuple({"path": path, "archive_digest": receipts[path]["archive_digest"]} for path in PINS),
        "outcome": {
            "natural_residual_calculus": "gauge-covariant curvature, Bianchi law, dependent totalization, holonomy normal form",
            "finite_trace_calculus": "Beck-Chevalley, Fubini, projection, jets, relations, duality, correspondence composition, interchanger",
            "derived_A2": "natural L121 ~= R212[2], root-orbit shadow, parabolic support, outside-incidence obstruction",
            "EML": "flat Hermitian-frame first-jet connection carrying the shifted BGP cell",
            "unification": "typed correspondence envelope and observer/totalizer kernels",
            "reflection": "sixteen frozen queries, 946 routes, score-free adjudication, eighteen Lean theorems",
        },
        "persistent_counts": atlas["global_counts"],
        "remaining_frontiers": (
            "R03 analytic orbit factorization", "R11 principal p-adic coordinate",
            "source-native Work2 fillers", "ambient BGP outside-incidence base change",
            "intrinsic higher-jet EML connection", "nonfinite correspondence trace",
        ),
        "recommended_successor": "Observer-Isotropy and Relative Kan Frontier",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
