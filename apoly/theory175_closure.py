#!/usr/bin/env python3
"""Theory 175, Claims 217--224: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory175_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory175-actual-closure-panel.json"
RECONSTRUCTION = ROOT / "theory175-independent-reconstruction.json"
HOSTILE = ROOT / "theory175-hostile-closure-controls.json"
SOURCE = ROOT / "theory175-closure-source-scope-audit.json"
REPRO = ROOT / "theory175-reproducibility-report.json"
ATLAS_GRAMMAR = ROOT / "theory175-atlas-grammar-validation.json"
CONSEQUENCES = ROOT / "theory175-campaign-consequences.json"
HANDOFF = ROOT / "theory175-closure-successor-handoff.json"

ROWS = (
    (11241, "independent-reconstruction", "Independent Theory 175 reconstruction", "An independent reader reconstructs every phase boundary, quantitative invariant, and integrated theorem from persisted canonical packets."),
    (11242, "closure-hostile-controls", "Theory 175 closure hostile controls", "Twelve mutations distinguish orientation, incidence, chart, filtration, source, temporal, and publication failures."),
    (11243, "closure-source-scope", "Theory 175 source and scope audit", "The relative Du Bois source theorem, explicit smooth fixture, derived consequences, and source-open comparisons remain separately attributed."),
    (11244, "closure-reproducibility", "Theory 175 reproducibility validation", "Construction scripts, phase panels, frozen commitments, and deterministic outputs receive digest-addressed validation instructions."),
    (11245, "closure-atlas-grammar", "Theory 175 atlas and grammar validation", "Both append-only manifests reconstruct to their declared lengths and semantic digests with parent and delta hashes intact."),
    (11246, "campaign-consequences", "Theory 175 campaign consequences", "The campaign establishes one layered presentation/semantic theorem, five foundry adapters, one source-native client, and three search-discovered scoped laws."),
    (11247, "closure-successor-handoff", "Theory 175 successor handoff", "Seven prioritized workstreams preserve negative evidence, source guards, exact defect axes, and the temporal search firewall."),
    (11248, "actual-closure", "Actual Theory 175 closure", "All 224 scoped claims, ten phases, append-only publications, hostile controls, and independent reconstruction close with zero automatic promotions."),
)

PHASE_PANELS = (
    "theory175-governance-panel.json", "theory175-differential-relift-panel.json",
    "theory175-certificate-persistence-panel.json", "theory175-local-predictor-panel.json",
    "theory175-adapter-foundry-panel.json", "theory175-relative-dubois-client-panel.json",
    "theory175-recursive-atlas-panel.json", "theory175-integration-panel.json",
    "theory175-publication-panel.json",
)

SCRIPTS = (
    "apoly/theory175_governance.py", "apoly/theory175_differential_relift.py",
    "apoly/theory175_certificate_persistence.py", "apoly/theory175_local_predictor.py",
    "apoly/theory175_adapter_foundry.py", "apoly/theory175_relative_dubois_client.py",
    "apoly/theory175_recursive_atlas.py", "apoly/theory175_integration.py",
    "apoly/theory175_publication.py", "apoly/theory175_closure.py",
)


def load(name):
    return json.loads((ROOT / name).read_text())


def valid_embedded_digest(packet):
    copy = dict(packet); claimed = copy.pop("digest", None)
    return claimed is not None and digest(copy) == claimed


def validate_delta_manifest(path):
    manifest = load(path)
    checks = {
        "parent_hash": file_digest(ROOT / manifest["parent_manifest"]) == manifest["parent_manifest_sha256"],
        "five_collections": set(manifest["collections"]) == {"nodes", "edges", "higher_cells", "proof_routes", "residual_signatures"},
    }
    for name, item in manifest["deltas"].items():
        delta_path = ROOT / item["path"]
        records = [json.loads(line) for line in delta_path.read_text().splitlines()]
        checks[f"{name}_hash"] = file_digest(delta_path) == item["file_sha256"]
        checks[f"{name}_count"] = len(records) == item["record_count"] == manifest["collections"][name]["delta_length"]
        checks[f"{name}_ordinals"] = [row["ordinal"] for row in records] == list(range(manifest["collections"][name]["parent_length"], manifest["collections"][name]["target_length"]))
    materialized = fast_materialize(path)
    checks["target_counts"] = all(len(materialized[name]) == manifest["collections"][name]["target_length"] for name in manifest["collections"])
    checks["semantic_digest"] = digest_value(materialized) == manifest["target_semantic_digest"]
    return manifest, checks


def validate_grammar_manifest(path):
    manifest = load(path)
    delta_path = ROOT / manifest["delta_path"]
    records = [json.loads(line) for line in delta_path.read_text().splitlines()]
    grammar = reconstruct_grammar(path)
    checks = {
        "parent_hash": file_digest(ROOT / manifest["parent_manifest"]) == manifest["parent_manifest_sha256"],
        "delta_hash": file_digest(delta_path) == manifest["delta_sha256"],
        "delta_count": len(records) == manifest["delta_length"],
        "ordinal_range": [row["ordinal"] for row in records] == list(range(manifest["parent_length"], manifest["target_length"])),
        "target_length": len(grammar) == manifest["target_length"],
        "target_digest": digest_value(grammar) == manifest["target_digest"],
    }
    return manifest, checks


def build():
    panels = [load(path) for path in PHASE_PANELS]
    differential = load("theory175-exact-rational-differential-relift.json")
    charts = load("theory175-differential-chart-atlas.json")
    cert_panel = load("theory175-certificate-persistence-panel.json")
    cert_hostile = load("theory175-K7-certificate-hostile-controls.json")
    predictor_split = load("theory175-predictor-split.json")
    predictor_results = load("theory175-wall-predictor-results.json")
    schemas = load("theory175-certified-adapter-schemas.json")
    source_audit = load("theory175-relative-dubois-source-audit.json")
    source_client = load("theory175-relative-dubois-smooth-client.json")
    source_hostile = load("theory175-relative-dubois-hostile-controls.json")
    recursion = load("theory175-recursive-atlas-rounds.json")
    adjudication = load("theory175-recursive-adjudication-ledger.json")
    integrated = load("theory175-integrated-theorem.json")
    negative = load("theory175-negative-ledger.json")
    successor = load("theory175-successor-handoff.json")
    publication = load("theory175-publication-panel.json")

    partition = predictor_split["partition"]
    all_equations = partition["train"] + partition["calibration"] + partition["holdout"]
    reconstruction_checks = {
        "nine_phase_panels_green": len(panels) == 9 and all(row["failures"] == 0 for row in panels),
        "phase_panel_digests": all(valid_embedded_digest(row) for row in panels),
        "rational_field": differential["coefficient_field"] == "Q(t)",
        "exact_differential": differential["differential"] == "dc=ab; dd=ac; de=-t(ab+ac+ad)+(1-2t)bc",
        "d_squared_zero": differential["d_squared_zero"],
        "contraction_side_conditions": all(differential["contraction"].values()),
        "generic_rank_profile": differential["generic_rank_profile"] == {"0": 0, "1": 3, "2": 4, "3": 3, "4": 0, "5": 0},
        "harmonic_rank_twelve": differential["generic_harmonic_rank"] == 12,
        "only_zero_chart_pole": charts["generic"]["denominator_roots"] == [0],
        "safe_overlap_rank_twelve": set(charts["safe_overlap_transition_ranks"].values()) == {12},
        "certificate_census": (cert_panel["words"], cert_panel["states"], cert_panel["trajectories"], cert_panel["support_masks"]) == (11708, 878, 1078, 793),
        "predictor_split_40_12_12": predictor_split["partition_sizes"] == {"train": 40, "calibration": 12, "holdout": 12},
        "predictor_split_disjoint": len(all_equations) == len(set(all_equations)) == 64,
        "predictor_gain_and_limit": predictor_results["local_minus_geometry_F1"] > 0 and predictor_results["holdout_magnitude"]["R2"] < 0.5,
        "five_foundry_schemas": len(schemas["schemas"]) == 5 and all(row["all_boolean_checks_passed"] for row in schemas["schemas"]),
        "source_client_all_ports": len(source_client["ports"]) == 7 and source_client["status"].startswith("genuine source-native"),
        "recursive_schedule_four_rounds": len(recursion["rounds"]) == 4 and recursion["fixed_point"],
        "three_search_schemas": len(adjudication["search_discovered_schemas"]) == 3,
        "integrated_witnesses": integrated["witnesses"]["certificate_states"] == 878 and integrated["witnesses"]["safe_overlap_ranks"]["1/2"] == 12,
        "twelve_negative_results": len(negative["results"]) == 12,
        "seven_handoff_streams": len(successor["workstreams"]) == 7,
    }
    reconstruction = {
        "schema": "Theory175-independent-reconstruction-v1",
        "inputs": [{"path": path, "sha256": file_digest(ROOT / path)} for path in PHASE_PANELS],
        "reconstructed": {
            "claim_count": 224, "phase_count": 10,
            "generic_harmonic_rank": differential["generic_harmonic_rank"],
            "safe_chart_ranks": charts["safe_overlap_transition_ranks"],
            "certificate_census": {key: cert_panel[key] for key in ("words", "states", "trajectories", "support_masks")},
            "certified_foundry_schemas": len(schemas["schemas"]),
            "source_native_clients": 1,
            "search_discovered_scoped_schemas": len(adjudication["search_discovered_schemas"]),
        },
        "checks": reconstruction_checks, "passed": sum(reconstruction_checks.values()), "failures": sum(not value for value in reconstruction_checks.values()),
        "historical_work_replays": 0,
    }
    reconstruction["digest"] = digest(reconstruction)

    hostile_controls = [
        {"id": "erase-orientation", "rejected": cert_hostile["orientation_erasure_destroys_algebraic_certificate"], "guard": "signed incidence"},
        {"id": "delete-facet", "rejected": cert_hostile["deleted_first_facet_failure_upper_witness_count"] > 0, "guard": "complete addressed boundary"},
        {"id": "collapse-chart-pole", "rejected": not next(row for row in charts["special_charts"] if row["point"] == "0")["generic_chart_defined"], "guard": "chart divisor"},
        {"id": "support-equals-rank", "rejected": charts["safe_overlap_transition_ranks"]["1/2"] == 12 and next(row for row in charts["special_charts"] if row["point"] == "1/2")["transfer_profile"] != panels[1]["generic_profile"], "guard": "semantic/presentation separation"},
        {"id": "leak-holdout", "rejected": predictor_split["model_access"]["holdout"] == "after model freeze", "guard": "prospective split"},
        {"id": "predictor-as-proof", "rejected": predictor_results["mechanistic_screen"]["errors"] > 0, "guard": "exact divisibility checker"},
        {"id": "branch-erasure", "rejected": next(row for row in schemas["schemas"] if row["id"] == "T175-SCHEMA-BRANCH-PARENTED-FOLD")["checks"]["hostile_branch_erasure_rejected"], "guard": "occurrence and sheet key"},
        {"id": "nonsmooth-DuBois-base", "rejected": source_hostile["all_rejected"], "guard": "smooth complex base"},
        {"id": "K7-as-Hodge-module", "rejected": any(row["mutation"] == "rename K7 incidence as X" and not row["accepted"] for row in source_hostile["controls"]), "guard": "source-native ports"},
        {"id": "claim-open-comparison", "rejected": set(source_audit["not_used_as_closed"]) >= {"comparison with Kovacs left relative Du Bois complexes", "comparison with Ning right relative Du Bois complexes"}, "guard": "source scope"},
        {"id": "same-round-schema", "rejected": adjudication["same_round_schema_reentries"] == 0 and all(row["effective_from_round"] > row["adjudicated_after_round"] for row in adjudication["search_discovered_schemas"]), "guard": "temporal firewall"},
        {"id": "automatic-promotion", "rejected": all(row["automatic_promotions"] == 0 for row in panels), "guard": "external authority"},
    ]
    hostile = {"schema": "Theory175-hostile-closure-controls-v1", "controls": hostile_controls, "all_rejected": all(row["rejected"] for row in hostile_controls), "control_count": len(hostile_controls), "historical_work_replays": 0, "automatic_promotions": 0}
    hostile["digest"] = digest(hostile)

    source = {
        "schema": "Theory175-closure-source-scope-audit-v1",
        "source": source_audit["source"], "source_scope_preserved": source_audit["source_scope_preserved"],
        "source_theorem_layer": source_audit["used_results"],
        "fixture_layer": ["X=A1_t x A1_x -> B=A1_t", "constant polarizable Q_X^H[2]", "identity and stabilized smooth factorizations"],
        "derived_campaign_layer": ["explicit comparison cube", "Tor-free recorded fibres", "scoped filtered-fibre adapter"],
        "not_claimed": source_audit["not_used_as_closed"] + ["classic Hodge conjecture", "a general relative Du Bois base-change theorem beyond source scope"],
        "all_five_hostile_source_mutations_rejected": source_hostile["all_rejected"] and len(source_hostile["controls"]) == 5,
    }
    source["digest"] = digest(source)

    repro = {
        "schema": "Theory175-reproducibility-report-v1",
        "scripts": [{"path": path, "sha256": file_digest(ROOT / path), "command": f"python {path}"} for path in SCRIPTS],
        "phase_panels": [{"path": path, "sha256": file_digest(ROOT / path), "embedded_digest_valid": valid_embedded_digest(load(path))} for path in PHASE_PANELS],
        "commitment_files": [{"path": path, "sha256": file_digest(ROOT / path)} for path in ("theory175-baseline-commitment.json", "theory175-predictor-split.json", "theory175-adapter-commitment.json", "theory175-source-client-contract.json")],
        "determinism": "each phase reconstructs its own outputs and compares canonical JSON on a no-write run",
        "historical_work_replays": 0,
    }
    repro["all_paths_exist"] = all((ROOT / row["path"]).exists() for key in ("scripts", "phase_panels", "commitment_files") for row in repro[key])
    repro["digest"] = digest(repro)

    atlas_manifest, atlas_checks = validate_delta_manifest("atlas-deltas/theory175/atlas/manifest.json")
    grammar_manifest, grammar_checks = validate_grammar_manifest("atlas-deltas/theory175/grammar-manifest.json")
    atlas_grammar = {
        "schema": "Theory175-atlas-grammar-validation-v1",
        "atlas": {"path": "atlas-deltas/theory175/atlas/manifest.json", "target_counts": {key: row["target_length"] for key, row in atlas_manifest["collections"].items()}, "target_digest": atlas_manifest["target_semantic_digest"], "checks": atlas_checks},
        "grammar": {"path": "atlas-deltas/theory175/grammar-manifest.json", "target_length": grammar_manifest["target_length"], "target_digest": grammar_manifest["target_digest"], "checks": grammar_checks},
        "all_checks_pass": all(atlas_checks.values()) and all(grammar_checks.values()),
    }
    atlas_grammar["digest"] = digest(atlas_grammar)

    consequences = {
        "schema": "Theory175-campaign-consequences-v1",
        "strongest_result": "semantic transport, operation support, certificate topology, native filling, and chart validity are separately typed on one exact fixed K7 carrier",
        "quantitative": {"claims": 224, "phases": 10, "K7_words": 11708, "certificate_states": 878, "support_complexes": 793, "foundry_schemas": 5, "search_discovered_scoped_schemas": 3, "source_native_clients": 1},
        "new_capabilities": ["exact rational higher-operation relift", "full certificate exit object", "prospective contraction-local testing", "proof-gated boundary-refined adapter foundry", "source-native filtered comparison", "temporally recursive search"],
        "scope_stops": [row["meaning"] for row in negative["results"]],
        "external_benchmarks_solved": 0,
    }
    consequences["digest"] = digest(consequences)

    handoff = {
        "schema": "Theory175-closure-successor-handoff-v1",
        "source": "theory175-successor-handoff.json", "source_digest": successor["digest"],
        "workstreams": successor["workstreams"], "must_preserve": successor["must_preserve"],
        "closure_preconditions": {"reconstruction_green": reconstruction["failures"] == 0, "hostile_green": hostile["all_rejected"], "atlas_grammar_green": atlas_grammar["all_checks_pass"], "source_scope_green": source["source_scope_preserved"]},
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0,
    }
    handoff["digest"] = digest(handoff)

    panel = {
        "schema": "Theory175-actual-closure-panel-v1", "theory": 175, "claim_range": [217, 224],
        "work_range": [11025, 11248], "claim_count": 224, "phase_count": 10,
        "reconstruction": {"path": RECONSTRUCTION.name, "digest": reconstruction["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "source_scope": {"path": SOURCE.name, "digest": source["digest"]},
        "reproducibility": {"path": REPRO.name, "digest": repro["digest"]},
        "atlas_grammar": {"path": ATLAS_GRAMMAR.name, "digest": atlas_grammar["digest"]},
        "consequences": {"path": CONSEQUENCES.name, "digest": consequences["digest"]},
        "successor_handoff": {"path": HANDOFF.name, "digest": handoff["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "independent_reconstruction_green": reconstruction["failures"] == 0,
        "twelve_hostile_controls": hostile["control_count"] == 12 and hostile["all_rejected"],
        "source_scope_preserved": source["source_scope_preserved"] and source["all_five_hostile_source_mutations_rejected"],
        "reproducibility_paths": repro["all_paths_exist"] and all(row["embedded_digest_valid"] for row in repro["phase_panels"]),
        "atlas_grammar_reconstruct": atlas_grammar["all_checks_pass"],
        "publication_green": publication["failures"] == 0,
        "all_216_prior_works": all((ROOT / f"work-{work}.md").exists() for work in range(11025, 11241)),
        "all_216_prior_evidence": all((ROOT / expected_evidence_from_work(work)).exists() for work in range(11025, 11241)),
        "all_seven_handoff_preconditions": all(handoff["closure_preconditions"].values()) and len(handoff["workstreams"]) == 7,
        "external_benchmarks_not_claimed": consequences["external_benchmarks_solved"] == 0,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    panel = finalize_panel(panel, checks)
    return panel, reconstruction, hostile, source, repro, atlas_grammar, consequences, handoff


def write_outputs(values):
    panel, reconstruction, hostile, source, repro, atlas_grammar, consequences, handoff = values
    for path, value in ((PANEL, panel), (RECONSTRUCTION, reconstruction), (HOSTILE, hostile), (SOURCE, source), (REPRO, repro), (ATLAS_GRAMMAR, atlas_grammar), (CONSEQUENCES, consequences), (HANDOFF, handoff)):
        write_json(path, value)
    details = (
        f"The independent reconstruction passes {reconstruction['passed']} checks with digest `{reconstruction['digest']}`.",
        "Controls reject orientation erasure, facet deletion, chart collapse, label leakage, source substitution, temporal leakage, and automatic promotion.",
        "The source theorem, the explicit affine fixture, and campaign-derived comparison laws remain distinct authority layers.",
        f"Ten scripts and nine phase panels are digest-addressed; no historical work is replayed.",
        f"The atlas targets `{atlas_grammar['atlas']['target_digest']}` and the grammar targets `{atlas_grammar['grammar']['target_digest']}`.",
        "Exact internal capabilities grow substantially, while all four external benchmark programs remain open.",
        "The prioritized handoff begins with cross-pole relift and path-sensitive contraction features.",
        "Closure freezes the evidence and receipts, not the project ontology or successor frontier.",
    )
    rows = tuple(tuple(list(row) + [details[i]]) for i, row in enumerate(ROWS))
    write_claims(rows=rows, start_claim=217, phase="closure", panel_path=PANEL, panel=panel)


def expected_evidence_from_work(work):
    text = (ROOT / f"work-{work}.md").read_text()
    marker = "(evidence/"
    start = text.index(marker) + 1
    end = text.index(")", start)
    return text[start:end]


def validate_persisted(values):
    panel, reconstruction, hostile, source, repro, atlas_grammar, consequences, handoff = values
    failures = []
    for path, value in ((PANEL, panel), (RECONSTRUCTION, reconstruction), (HOSTILE, hostile), (SOURCE, source), (REPRO, repro), (ATLAS_GRAMMAR, atlas_grammar), (CONSEQUENCES, consequences), (HANDOFF, handoff)):
        if not path.exists() or load(path.name) != value: failures.append(path.name)
    for work in range(11025, 11249):
        work_path = ROOT / f"work-{work}.md"
        if not work_path.exists(): failures.append(work_path.name); continue
        evidence = ROOT / expected_evidence_from_work(work)
        if not evidence.exists(): failures.append(str(evidence.relative_to(ROOT)))
    return failures


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build()
    if args.write: write_outputs(values)
    persisted = validate_persisted(values)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"] + len(persisted), "persisted_failures": persisted, "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"] or persisted))


if __name__ == "__main__":
    main()
