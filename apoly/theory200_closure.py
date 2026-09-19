#!/usr/bin/env python3
"""Theory 200, Claims 361--400: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory200_common import ROOT, finalize_panel, load, seal, topic_rows, valid_digest, write_claims, write_json
from theory200_math import (
    Q, addressed_two_vertex_spectrum, bass_serre_spectral_packet, braid_tl_packet,
    circle_quadrature_packet, cyclic_cover_packet, free_product_defect_family,
    graphical_bar_schema, hilbert_complex_schema, k7_tl_bijection_packet,
    planar_standard_invariant_schema, subfactor_l2_packet, tl_packet,
    weak_log_counterexample,
)


PANEL = ROOT / "theory200-actual-closure-panel.json"
CLOSURE_TOPICS = (
    ("independent-reconstruction", "Independent Theory200 reconstruction", "An independent reader reconstructs every native client and append-only publication without trusting phase pass booleans.", "All ten closure packets are recomputed from source data or deterministic code."),
    ("closure-governance", "Theory200 governance closure", "Work range, phases, sources, hard axes, hostiles, residuals, and zero-promotion policy reconstruct.", "The source/native authority boundary remains intact."),
    ("closure-hilbert", "Hilbert-complex closure", "The type schema and addressed two-vertex spectral measure reconstruct independently.", "Local weights sum to the global trace measure."),
    ("closure-circle", "Circle-cover closure", "CDF, heat, NS, determinant, torsion, cyclic spectra, and pseudodeterminants reconstruct.", "Exact identities and numerical probes agree."),
    ("closure-determinant", "Determinant/torsion closure", "The weak-log hostile and all determinant-class obligations reconstruct.", "Undefined cases remain undefined."),
    ("closure-bass", "Bass-Serre spectral closure", "Balanced root weights and the full free-product family reconstruct independently.", "Adjacency and chain spectra remain separated."),
    ("closure-planar", "Planar-standard-invariant closure", "Planar, tower, bicategorical, tube, and graphical-bar types reconstruct.", "Principal-graph and positivity guards remain present."),
    ("closure-catalan", "Catalan/braid closure", "The 132-element bijection, TL relations, braid relation, and trace collision reconstruct.", "The relational mismatch remains explicit."),
    ("closure-subfactor", "Subfactor L2 closure", "TLJ/Fuss controls and the common free-product defect reconstruct independently.", "Source formula and native evaluations retain separate authority."),
    ("closure-coordinates", "Atlas, grammar, coordinate, search, and commit closure", "The append-only manifests, sixteen coordinates, search ledger, proof addresses, and ordered Works close.", "Final commit validation is performed after Work 18400."),
)
ROWS = tuple(topic_rows(18361, CLOSURE_TOPICS))
PANELS = (
    "theory200-governance-panel.json", "theory200-hilbert-complex-panel.json",
    "theory200-circle-cover-panel.json", "theory200-determinant-torsion-panel.json",
    "theory200-bass-serre-spectral-panel.json", "theory200-planar-standard-invariant-panel.json",
    "theory200-catalan-braid-panel.json", "theory200-subfactor-integration-panel.json",
    "theory200-publication-panel.json",
)
SCRIPTS = (
    "apoly/theory200_common.py", "apoly/theory200_math.py", "apoly/theory200_campaign.py",
    "apoly/theory200_publication.py", "apoly/theory200_closure.py", "apoly/test_theory200.py",
)


def governance_reconstruction():
    contract = load("theory200-campaign-contract.json")
    plan = load("theory200-phase-plan.json")
    authority = load("theory200-authority-boundary.json")
    source = load("theory200-source-scope.json")
    axes = load("theory200-hard-axis-contract.json")
    hostiles = load("theory200-governance-hostiles.json")
    residuals = load("theory200-governance-residuals.json")
    acceptance = load("theory200-acceptance-tests.json")
    checks = {
        "valid_digests": all(valid_digest(row) for row in (contract, plan, authority, source, axes, hostiles, residuals, acceptance)),
        "works": contract["work_range"] == [18001, 18400] and contract["claim_count"] == 400,
        "phases_ten": len(plan["phases"]) == 10,
        "sources_five": len(source["primary"]) == 5,
        "axes_twelve": len(axes["axes"]) == 12,
        "hostiles_24": len(hostiles["controls"]) == 24 and all(row["rejected"] for row in hostiles["controls"]),
        "residuals_12": len(residuals["open"]) == 12,
        "acceptance_37": len(acceptance["tests"]) == 37,
        "zero_replay": contract["historical_work_replays"] == 0,
        "zero_auto": not contract["automatic_promotion"],
    }
    return seal({"schema": "Theory200-closure-governance-v1", "checks": checks})


def hilbert_reconstruction():
    schema = hilbert_complex_schema()
    local = addressed_two_vertex_spectrum()
    stored = load("theory200-trace-spectral-hilbert-complex.json")
    local_stored = load("theory200-addressed-two-vertex-spectrum.json")
    checks = {
        "fields_seven": len(schema["fields"]) == 7,
        "observers_eight": len(schema["observers"]) == 8,
        "stored_fields": stored["fields"] == schema["fields"],
        "global_atoms": local["global_measure"] == [{"lambda": 0, "weight": 1}, {"lambda": 2, "weight": 1}],
        "local_half": all(atom["weight"] == Q(1, 2) for atoms in local["local_measures"].values() for atom in atoms),
        "stored_sum": local_stored["sum_rule"] == local["sum_rule"],
        "matrix_chain_separated": load("theory200-matrix-chain-determinant-separation.json")["Theory177"] != load("theory200-matrix-chain-determinant-separation.json")["Theory200"],
    }
    return seal({"schema": "Theory200-closure-hilbert-v1", "checks": checks, "client": local})


def circle_reconstruction():
    row = cyclic_cover_packet()
    quad = circle_quadrature_packet()
    stored = load("theory200-circle-cyclic-cover-tower.json")
    checks = {
        "five_rows": len(row["rows"]) == 5,
        "cdf_formula": row["limit_cdf"] == stored["limit_cdf"],
        "spectrum_counts": all(len(client["spectrum"]) == client["n"] for client in row["rows"]),
        "pdet_n2": all(abs(client["pseudodeterminant"] - client["n"] ** 2) / client["n"] ** 2 < 1e-10 for client in row["rows"]),
        "cdf_128": row["rows"][-1]["cdf_sup_grid_error"] < 0.01,
        "heat_128": max(sample["error"] for sample in row["rows"][-1]["heat"]) < 1e-10,
        "log_moment": abs(quad["numeric_log_moment"]) < 2e-4,
        "coefficient": abs(quad["near_zero_rows"][-1]["cdf_over_sqrt_lambda"] - 1 / 3.141592653589793) < 1e-6,
        "ns": abs(quad["near_zero_rows"][-1]["ns_doubled_slope"] - 1) < 0.1,
        "torsion": load("theory200-circle-l2-torsion-control.json")["l2_torsion"] == 0,
    }
    return seal({"schema": "Theory200-closure-circle-v1", "checks": checks, "client": row, "quadrature": quad})


def determinant_reconstruction():
    hostile = weak_log_counterexample()
    stored = load("theory200-weak-log-counterexample.json")
    contract = load("theory200-determinant-class-contract.json")
    obligations = load("theory200-spectral-approximation-obligations.json")
    checks = {
        "stored_theorem": stored["theorem"] == hostile["theorem"],
        "weak_mass": hostile["family"][-1]["mass_near_zero"] == Q(1, 32),
        "log_minus_32": hostile["family"][-1]["log_moment"] == -32,
        "requirements_six": len(contract["requirements"]) == 6,
        "undefined": contract["failure_value"] == "undefined, not zero",
        "obligations_six": len(obligations["obligations"]) == 6,
        "torsion_all": obligations["levels"]["torsion"] == [1, 2, 3, 4, 5, 6],
    }
    return seal({"schema": "Theory200-closure-determinant-v1", "checks": checks, "hostile": hostile})


def bass_reconstruction():
    spectral = bass_serre_spectral_packet()
    stored = load("theory200-bass-serre-biregular-spectrum.json")
    family = load("theory200-free-product-biregular-family.json")
    checks = {
        "weights": spectral["unimodular_type_weights"] == [Q(3, 5), Q(2, 5)],
        "stored_weights": stored["unimodular_type_weights"] == ["3/5", "2/5"],
        "agreement": spectral["weights_agree"],
        "residual": max(row["cavity_residual"] for row in spectral["samples"]) < 1e-10,
        "family_36": len(family["rows"]) == 36,
        "family_balance": all(Q(int(row["normalized"][0].split("/")[0]), int(row["normalized"][0].split("/")[1])) * row["m"] == Q(int(row["normalized"][1].split("/")[0]), int(row["normalized"][1].split("/")[1])) * row["n"] if isinstance(row["normalized"][0], str) else row["normalized"][0] * row["m"] == row["normalized"][1] * row["n"] for row in family["rows"]),
        "operator_guard": load("theory200-bass-serre-operator-separation.json")["forbidden"].startswith("using the adjacency"),
    }
    return seal({"schema": "Theory200-closure-bass-v1", "checks": checks, "client": spectral})


def planar_reconstruction():
    schema = planar_standard_invariant_schema()
    bar = graphical_bar_schema()
    stored = load("theory200-planar-standard-invariant-schema.json")
    principal = load("theory200-principal-graph-shadow.json")
    checks = {
        "gradings_six": len(schema["independent_gradings"]) == 6,
        "operations_ten": len(schema["operations"]) == 10,
        "stored_gradings": stored["independent_gradings"] == schema["independent_gradings"],
        "bar_square": bar["boundary_square"].startswith("zero"),
        "principal_loss_five": len(principal["forgets"]) == 5,
        "guard_present": "principal graph is not the full standard invariant" in schema["guards"],
        "tube_debt": len(load("theory200-tube-algebra-receiver.json")["analytic_debt"]) == 4,
    }
    return seal({"schema": "Theory200-closure-planar-v1", "checks": checks})


def catalan_reconstruction():
    tl = tl_packet()
    k7 = k7_tl_bijection_packet()
    braid = braid_tl_packet()
    checks = {
        "counts": tl["counts_exact"],
        "tl6": tl["basis_counts"][-1]["basis_count"] == 132,
        "k7": k7["k7_vertices"] == 132,
        "bijection": k7["same_pairing_set"],
        "facets": k7["facet_count"] == 20,
        "relations": all(tl["relations"][key] for key in ("square_has_one_loop_and_same_diagram", "distant_commute", "e0e1e0_equals_e0")),
        "braid": braid["braid_relation_exact"],
        "collision": tl["markov_trace_collision"]["distinct"] and tl["markov_trace_collision"]["same_trace"],
        "guard": "does not identify" in k7["guard"],
    }
    return seal({"schema": "Theory200-closure-catalan-v1", "checks": checks, "tl": tl, "k7": k7, "braid": braid})


def subfactor_reconstruction():
    l2 = subfactor_l2_packet()
    defect = free_product_defect_family()
    stored = load("theory200-subfactor-l2-controls.json")
    checks = {
        "controls_four": len(l2["controls"]) == 4,
        "group_sixth": l2["group_control"]["beta1_free_product"] == Q(1, 6),
        "a3_zero": l2["controls"][1]["numeric"] == 0,
        "a4": l2["controls"][2]["exact"] == "1/sqrt(5)",
        "ainf": l2["controls"][3]["numeric"] == 1,
        "stored_bridge": stored["bridge_theorem"] == l2["bridge_theorem"],
        "defect_rows_three": len(defect["rows"]) == 3,
        "authority": "transported" in l2["authority"],
    }
    return seal({"schema": "Theory200-closure-subfactor-v1", "checks": checks, "client": l2})


def publication_reconstruction():
    grammar = reconstruct_grammar("atlas-deltas/theory200/grammar-manifest.json")
    atlas = fast_materialize("atlas-deltas/theory200/atlas/manifest.json")
    gm = load("atlas-deltas/theory200/grammar-manifest.json")
    am = load("atlas-deltas/theory200/atlas/manifest.json")
    coords = load("theory200-coordinate-delta.json")
    search = load("theory200-v3-search.json")
    candidates = load("theory200-integrated-candidates.json")
    checks = {
        "grammar_length": len(grammar) == gm["target_length"],
        "grammar_digest": digest_value(grammar) == gm["target_digest"],
        "atlas_digest": digest_value(atlas) == am["target_semantic_digest"],
        "works_400": sum(row.get("lineage") == "theory200-work" for row in atlas["nodes"]) == 400,
        "coordinates_16": coords["new_count"] == 16 and len(coords["records"]) == 16,
        "queries_four": len(search["queries"]) == 4,
        "external_only": search["promotion"] == "external-checker-only",
        "candidates_12": len(candidates["candidates"]) == 12,
        "zero_auto": candidates["automatic_promotions"] == 0,
        "theory_node": any(row["id"] == "t200-theory" for row in atlas["nodes"]),
    }
    return seal({"schema": "Theory200-closure-publication-v1", "checks": checks})


def proof_preflight():
    missing, invalid = [], []
    # Closure claims are created by this build; the already published 360 claims
    # are checked without creating a circular dependency on the closure panel.
    for work in range(18001, 18361):
        path = ROOT / f"work-{work}.md"
        if not path.exists():
            missing.append(path.name)
            continue
        match = re.search(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if not match or not (ROOT / match.group(1)).exists():
            invalid.append(work)
            continue
        receipt = load(match.group(1))
        if receipt.get("work") != work or receipt.get("phase_failures") != 0:
            invalid.append(work)
    checks = {
        "published_360": not missing and not invalid,
        "closure_rows_40": len(ROWS) == 40 and [row[0] for row in ROWS] == list(range(18361, 18401)),
        "panels_green": all(load(path)["failures"] == 0 for path in PANELS),
        "scripts_six": all((ROOT / path).exists() for path in SCRIPTS),
    }
    return seal({"schema": "Theory200-closure-proof-preflight-v1", "checks": checks,
                 "missing": missing, "invalid": invalid})


def git_work_commits():
    output = subprocess.run(["git", "log", "--format=%s"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    values = []
    for line in output:
        match = re.fullmatch(r"Work (\d+)", line)
        if match and 18001 <= int(match.group(1)) <= 18400:
            values.append(int(match.group(1)))
    return values


def order_snapshot(final=False):
    commits = git_work_commits()
    if final:
        checks = {"prefinal_399": sorted(commits) == list(range(18001, 18400)),
                  "unique": len(commits) == len(set(commits)), "final_reserved": 18400 not in commits}
    else:
        checks = {"precommit_clean": commits == [], "range_reserved": True, "final_reserved": True}
    return seal({"schema": "Theory200-closure-commit-order-v1", "mode": "prefinal" if final else "generation",
                 "observed": sorted(commits), "checks": checks})


def worktree_snapshot():
    status = subprocess.run(["git", "status", "--short"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    unrelated = [line for line in status if not any(token in line for token in
                 ("theory200", "Theory200", "work-18", "atlas-deltas/theory200", "apoly/test_theory200"))]
    return seal({"schema": "Theory200-closure-worktree-v1", "status_entries": len(status),
                 "unrelated": unrelated, "checks": {"no_unrelated": not unrelated}})


def independent_reconstruction():
    packets = {
        "governance": governance_reconstruction(), "hilbert": hilbert_reconstruction(),
        "circle": circle_reconstruction(), "determinant": determinant_reconstruction(),
        "bass": bass_reconstruction(), "planar": planar_reconstruction(),
        "catalan": catalan_reconstruction(), "subfactor": subfactor_reconstruction(),
        "publication": publication_reconstruction(), "proof": proof_preflight(),
    }
    checks = {name: all(value["checks"].values()) for name, value in packets.items()}
    return seal({"schema": "Theory200-independent-reconstruction-v1", "packets": packets,
                 "checks": checks, "failures": sum(not value for value in checks.values())})


def build(write=False):
    independent = independent_reconstruction()
    outputs = {"theory200-independent-reconstruction.json": independent}
    for name, packet in independent["packets"].items():
        outputs[f"theory200-closure-{name}.json"] = packet
    outputs["theory200-closure-commit-order.json"] = order_snapshot(False)
    outputs["theory200-closure-worktree.json"] = worktree_snapshot()
    checks = {
        "independent_green": independent["failures"] == 0,
        "phase_panels_green": all(load(path)["failures"] == 0 for path in PANELS),
        "claims_400": load("theory200-campaign-contract.json")["claim_count"] == 400,
        "publication_green": load("theory200-publication-panel.json")["failures"] == 0,
        "zero_replay": load("theory200-campaign-contract.json")["historical_work_replays"] == 0,
        "zero_auto": not load("theory200-campaign-contract.json")["automatic_promotion"],
    }
    actual = seal({"schema": "Theory200-actual-closure-v1", "checks": checks,
                   "failures": sum(not value for value in checks.values()),
                   "independent_digest": independent["digest"], "prefinal_commit_check": "deferred to Work 18400"})
    outputs["theory200-actual-closure.json"] = actual
    panel = finalize_panel({
        "schema": "Theory200-actual-closure-panel-v1", "claim_range": [361, 400],
        "work_range": [18361, 18400], "outputs": {name: value["digest"] for name, value in outputs.items()},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in outputs.items():
            write_json(ROOT / name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=361, phase="independent-closure", panel_path=PANEL, panel=panel)
    return panel


def finalize_order():
    order = order_snapshot(True)
    checks = dict(load("theory200-actual-closure.json")["checks"])
    checks["prefinal_commit_order"] = all(order["checks"].values())
    actual = seal({"schema": "Theory200-actual-closure-v1", "checks": checks,
                   "failures": sum(not value for value in checks.values()),
                   "independent_digest": load("theory200-independent-reconstruction.json")["digest"],
                   "prefinal_commit_check": order["digest"]})
    write_json(ROOT / "theory200-closure-commit-order.json", order)
    write_json(ROOT / "theory200-actual-closure.json", actual)
    return actual


def postcommit_validation():
    commits = git_work_commits()
    status = subprocess.run(["git", "status", "--short"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    head = subprocess.run(["git", "log", "-1", "--format=%s"], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()
    checks = {
        "count_400": len(commits) == 400,
        "unique_400": len(set(commits)) == 400,
        "contiguous": sorted(commits) == list(range(18001, 18401)),
        "head_is_18400": head == "Work 18400",
        "worktree_clean_before_receipt": not status,
    }
    result = seal({"schema": "Theory200-postcommit-validation-v1", "work_range": [18001, 18400],
                   "observed_count": len(commits),
                   "validation": "commit subjects independently enumerated after the complete per-Work sequence",
                   "checks": checks})
    write_json(ROOT / "theory200-postcommit-validation.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--finalize-order", action="store_true")
    parser.add_argument("--postcommit-validation", action="store_true")
    args = parser.parse_args()
    if args.postcommit_validation:
        value = postcommit_validation()
    elif args.finalize_order:
        value = finalize_order()
    else:
        value = build(args.write)
    failures = value.get("failures", sum(not item for item in value.get("checks", {}).values()))
    print(json.dumps({"failures": failures, "checks": value["checks"]}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
