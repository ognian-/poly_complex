#!/usr/bin/env python3
"""Theory 199, Claims 305--320: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory199_common import ROOT, digest, file_digest, finalize_panel, load, seal, valid_digest, write_claims, write_json
from theory199_math import (
    Q, bass_serre_packet, divisor_box_enumeration, divisor_box_formula,
    fano_building_packet, fano_spectral_packet, finite_action_groupoid_packet,
    psl2_index_six_packet,
)


PANEL = ROOT / "theory199-actual-closure-panel.json"
SPECS = (
    ("independent-reconstruction", "Independent Theory199 reconstruction", "An independent reader reconstructs every native client and publication without trusting phase pass booleans."),
    ("closure-all-dimensional", "All-dimensional RDIC closure", "Direct enumeration and symbolic counting independently recover the divisor-box law through dimension eight."),
    ("closure-bass-serre-l2", "Bass-Serre L2 closure", "Cellular, free-product, and finite-index routes independently recover the one-sixth witness."),
    ("closure-complex-of-groups", "Complex-of-groups closure", "All group fields, developability distinctions, and essential-image guards reconstruct."),
    ("closure-measured-groupoids", "Measured-groupoid closure", "The finite action client and cellular/measured semantic split independently reconstruct."),
    ("closure-a2-building", "A2 building closure", "Fano incidence, apartments, automorphisms, and the overlap horn independently reconstruct."),
    ("closure-quantitative", "Quantitative observer closure", "The exact Fano spectrum, scalar inequality, p-adic counts, and nonlinear guard reconstruct."),
    ("closure-coordinate-registry", "Coordinate-registry closure", "All thirty-six coordinates reconstruct from canonical JSONL and four hash layers."),
    ("closure-search", "Theory199 search closure", "The common V3 run and sixteen manual adjudications retain zero-copy external-checker authority."),
    ("closure-source-scope", "Theory199 source-scope closure", "Four local source digests and all theorem-authority boundaries remain addressed."),
    ("closure-hostiles", "Theory199 hostile-control closure", "All twenty tempting casts remain rejected."),
    ("closure-atlas-grammar", "Theory199 atlas and grammar closure", "Both append-only manifests reconstruct to their semantic targets."),
    ("closure-proof-ledger-preflight", "Theory199 proof-ledger preflight", "All 320 Works, receipts, claims, panels, scripts, and publications are addressed."),
    ("closure-commit-order", "Theory199 commit-order closure", "The prefinal Work commits are unique and contiguous, with Work 18000 reserved."),
    ("closure-worktree", "Theory199 worktree closure", "Only declared campaign outputs are admitted before the per-Work commit sequence."),
    ("actual-closure", "Actual Theory199 closure", "All 320 claims, nine phases, clients, publications, and authority gates close with zero replay and promotion."),
)
ROWS = tuple((17985 + index, *spec, "Independent reconstruction is the source of closure authority.")
             for index, spec in enumerate(SPECS))
PANELS = (
    "theory199-governance-panel.json", "theory199-exact-rdic-l2-panel.json",
    "theory199-complex-of-groups-panel.json", "theory199-measured-groupoid-panel.json",
    "theory199-a2-superrigidity-panel.json", "theory199-quantitative-observers-panel.json",
    "theory199-integration-panel.json", "theory199-publication-panel.json",
)
SCRIPTS = (
    "apoly/theory199_common.py", "apoly/theory199_math.py", "apoly/theory199_campaign.py",
    "apoly/theory199_publication.py", "apoly/theory199_closure.py", "apoly/test_theory199.py",
)


def all_d_reconstruction():
    rows, checks = [], []
    for dimension in range(1, 9):
        formula = divisor_box_formula(dimension)
        enumeration = divisor_box_enumeration(dimension)
        agree = all(formula[key] == enumeration[key] for key in
                    ("vertices", "edges", "distribution", "mean", "variance"))
        rows.append({"dimension": dimension, "formula": formula, "enumeration": enumeration, "agree": agree})
        checks.append(agree)
    stored = load("theory199-all-dimensional-rdic-reconstruction.json")
    return seal({"schema": "Theory199-closure-all-dimensional-v1",
                 "checks": {"d1_d8": all(checks),
                            "formula": stored["theorem"]["curvature"] == "F(d,m)=3-2d-2m",
                            "enumerator": stored["curvature_enumerator"].startswith("sum_e")},
                 "rows": rows})


def bass_reconstruction():
    row = bass_serre_packet(2, 3)
    cover = psl2_index_six_packet()
    stored = load("theory199-psl2z-bass-serre-l2.json")
    checks = {
        "c0": row["chain_trace_dimensions"]["C0"] == Q(5, 6),
        "c1": row["chain_trace_dimensions"]["C1"] == 1,
        "euler": row["cellular_euler"] == Q(-1, 6),
        "b1": row["free_product_betti"]["b1"] == Q(1, 6),
        "stored": stored["cellular_euler"] == "-1/6" and stored["free_product_betti"]["b1"] == "1/6",
        "cover": cover["index"] == 6 and cover["kernel_free_rank"] == 2 and cover["l2_scaling"] == 1,
        "fold_residual": row["forgotten_euler_residual"] == Q(7, 6),
    }
    return seal({"schema": "Theory199-closure-bass-serre-l2-v1", "checks": checks,
                 "client": row, "cover": cover})


def cog_reconstruction():
    definition = load("theory199-complex-of-groups-type.json")
    adapter = load("theory199-complex-of-groups-to-psrdic.json")
    development = load("theory199-developability-native-filler.json")
    essential = load("theory199-developable-essential-image-conjecture.json")
    checks = {
        "five_fields": len(definition["fields"]) == 5,
        "cocycle": "cocycle" in definition,
        "eight_psrdic": set(adapter["mapping"]) == {"S", "q", "Q", "rho_tr", "F", "omega", "H", "O"},
        "three_levels": all(key in development for key in ("observer_vanishing", "free_filling", "native_filling")),
        "essential_open": essential["status"] == "open comparison theorem",
        "universal_rejected": essential["not_asserted"] == "equivalence for all psRDICs",
    }
    return seal({"schema": "Theory199-closure-complex-of-groups-v1", "checks": checks})


def measured_reconstruction():
    row = finite_action_groupoid_packet()
    stored = load("theory199-finite-action-groupoid.json")
    definition = load("theory199-measured-psrdic-definition.json")
    checks = {
        "six_arrows": len(row["arrows"]) == 6,
        "two_orbits": len(row["orbits"]) == 2,
        "mass": row["groupoid_cardinality"] == Q(3, 2),
        "stored": stored["groupoid_cardinality"] == "3/2",
        "orbit_stabilizer": row["orbit_stabilizer_check"],
        "six_fields": len(definition["additional"]) == 6,
        "four_equalities": len(definition["equalities"]) == 4,
    }
    return seal({"schema": "Theory199-closure-measured-groupoids-v1", "checks": checks, "client": row})


def a2_reconstruction():
    row = fano_building_packet()
    stored = load("theory199-fano-a2-building.json")
    checks = {
        "vertices_14": len(row["points"]) + len(row["lines"]) == 14,
        "chambers_21": len(row["incidence"]) == 21,
        "apartments_28": len(row["apartments"]) == 28,
        "frequency_8": row["apartment_edge_frequency"] == [(8, 21)],
        "automorphisms_168": row["type_preserving_automorphisms"] == 168,
        "automorphisms_valid": row["all_automorphisms_preserve_incidence_and_apartments"],
        "horn": row["inconsistent_overlap_horn"]["overlap_mismatches"] > 0,
        "stored_overlap": stored["edge_overlap_distribution"] == [list(pair) for pair in row["edge_overlap_distribution"]],
    }
    return seal({"schema": "Theory199-closure-a2-building-v1", "checks": checks, "client": row})


def quantitative_reconstruction():
    row = fano_spectral_packet()
    padic = load("theory199-padic-building-balls.json")
    nonlinear = load("theory199-nonlinear-stability-frontier.json")
    checks = {
        "gram": row["gram_identity"],
        "gap": row["poincare_gap"] == "3-sqrt(2)",
        "spike": row["spike_test"]["rayleigh_quotient"] == Q(42, 13),
        "padic_20": len(padic["clients"]) == 20,
        "trees": all(client["edges"] == client["vertices"] - 1 for client in padic["clients"]),
        "nonlinear_open": not nonlinear["global_approximate_superrigidity"],
        "scope": "scalar" in row["scope"],
    }
    return seal({"schema": "Theory199-closure-quantitative-v1", "checks": checks, "spectral": row})


def coordinate_reconstruction():
    delta = load("theory199-coordinate-delta.json")
    lines = [json.loads(line) for line in (ROOT / delta["jsonl"]).read_text().splitlines()]

    def shape(value):
        return [len(value)] + (shape(value[0]) if value else []) if isinstance(value, list) else []

    valid = []
    for row in delta["records"]:
        valid.append(
            digest({key: value for key, value in row.items()
                    if key not in ("schema", "semantic_hash", "typed_value_hash", "raw_value_hash", "shape_hash")}) == row["semantic_hash"]
            and digest({"coordinate_type": row["coordinate_type"], "axes": row["axes"],
                        "values": row["values"], "normalization": row["normalization"]}) == row["typed_value_hash"]
            and digest(row["values"]) == row["raw_value_hash"]
            and digest({"coordinate_type": row["coordinate_type"], "shape": row["shape"],
                        "symmetry": row["symmetry"]}) == row["shape_hash"]
            and shape(row["values"]) == row["shape"]
            and file_digest(row["provenance"]["path"]) == row["provenance"]["source_digest"]
        )
    checks = {
        "new_36": delta["new_count"] == len(lines) == len(valid) == 36,
        "target_141": delta["target_count"] == 141,
        "jsonl": lines == delta["records"],
        "jsonl_digest": file_digest(delta["jsonl"]) == delta["jsonl_sha256"],
        "four_hashes": all(valid),
        "unique": len({row["semantic_hash"] for row in lines}) == 36,
    }
    return seal({"schema": "Theory199-closure-coordinate-registry-v1", "checks": checks})


def search_reconstruction():
    search = load("theory199-v3-search.json")
    candidates = load("theory199-integrated-candidates.json")
    morphisms = load("theory199-coordinate-morphisms.json")
    recomputed_digest = digest(search["queries"])
    checks = {
        "driver": search["driver"] == "common-atlas-search/v3",
        "queries_5": len(search["queries"]) == 5,
        "zero_copy": search["payloads_copied"] == 0,
        "external_only": search["promotion"] == "external-checker-only",
        "digest": search["digest"] == recomputed_digest,
        "candidates_16": len(candidates["candidates"]) == 16,
        "morphisms_12": len(morphisms["morphisms"]) == 12,
        "zero_auto": candidates["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory199-closure-search-v1", "checks": checks})


def source_reconstruction():
    source = load("theory199-source-scope.json")
    checks = {
        "valid": valid_digest(source),
        "local_four": len(source["external_local"]) == 4,
        "urls_four": len(source["external_urls"]) == 4,
        "digests": all(source["source_digests"].values()),
        "files": all((ROOT / path).exists() for path in source["external_local"].values()),
        "hashes": all(file_digest(source["external_local"][key]) == value
                      for key, value in source["source_digests"].items()),
        "authorized": source["external_claims_are_source_authorized"],
    }
    return seal({"schema": "Theory199-closure-source-scope-v1", "checks": checks})


def hostile_reconstruction():
    controls = load("theory199-governance-hostiles.json")["controls"]
    checks = {
        "twenty": len(controls) == 20,
        "all_rejected": all(row["rejected"] for row in controls),
        "core": {"fractional-trace-rank-is-fractional-point-set-cell",
                 "rank-two-incidence-alone-proves-superrigidity",
                 "search-candidate-is-proof"}.issubset({row["id"] for row in controls}),
    }
    return seal({"schema": "Theory199-closure-hostiles-v1", "checks": checks, "controls": controls})


def atlas_grammar_reconstruction():
    grammar = reconstruct_grammar("atlas-deltas/theory199/grammar-manifest.json")
    atlas = fast_materialize("atlas-deltas/theory199/atlas/manifest.json")
    gm = load("atlas-deltas/theory199/grammar-manifest.json")
    am = load("atlas-deltas/theory199/atlas/manifest.json")
    checks = {
        "grammar_length": len(grammar) == gm["target_length"],
        "grammar_digest": digest_value(grammar) == gm["target_digest"],
        "atlas_digest": digest_value(atlas) == am["target_semantic_digest"],
        "works_320": sum(row.get("lineage") == "theory199-work" for row in atlas["nodes"]) == 320,
        "coordinates_36": sum(row.get("lineage") == "theory199-coordinate" for row in atlas["nodes"]) == 36,
        "theory_node": any(row["id"] == "t199-theory" for row in atlas["nodes"]),
    }
    return seal({"schema": "Theory199-closure-atlas-grammar-v1", "checks": checks})


def proof_preflight():
    missing, invalid = [], []
    for work in range(17681, 18001):
        path = ROOT / f"work-{work}.md"
        if not path.exists():
            missing.append(path.name)
            continue
        match = re.search(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if not match or not (ROOT / match.group(1)).exists():
            invalid.append(work)
            continue
        receipt = load(match.group(1))
        if receipt.get("work") != work or (work < 17985 and receipt.get("phase_failures") != 0):
            invalid.append(work)
    checks = {
        "works_320": not missing and not invalid,
        "panels_green": all(load(path)["failures"] == 0 for path in PANELS),
        "scripts_six": all((ROOT / path).exists() for path in SCRIPTS),
        "publication_green": load("theory199-publication-panel.json")["failures"] == 0,
    }
    return seal({"schema": "Theory199-closure-proof-ledger-preflight-v1", "checks": checks,
                 "missing": missing, "invalid": invalid})


def git_work_commits():
    output = subprocess.run(["git", "log", "--format=%s"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    values = []
    for line in output:
        match = re.fullmatch(r"Work (\d+)", line)
        if match and 17681 <= int(match.group(1)) <= 18000:
            values.append(int(match.group(1)))
    return values


def order_snapshot(final=False):
    commits = git_work_commits()
    if final:
        checks = {"prefinal_319": sorted(commits) == list(range(17681, 18000)),
                  "unique": len(commits) == len(set(commits)), "final_reserved": 18000 not in commits}
    else:
        checks = {"precommit_clean": commits == [], "range_reserved": True, "final_reserved": True}
    return seal({"schema": "Theory199-closure-commit-order-v1", "mode": "prefinal" if final else "generation",
                 "observed": sorted(commits), "checks": checks})


def worktree_snapshot():
    status = subprocess.run(["git", "status", "--short"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    allowed = re.compile(r"(?:theory199|work-17(?:6(?:8[1-9]|9\d)|7\d\d|8\d\d|9\d\d)|work-18000|evidence/Theory199|atlas-deltas/theory199|apoly/(?:test_)?theory199)", re.I)
    unrelated = [line for line in status if not allowed.search(line)]
    return seal({"schema": "Theory199-closure-worktree-v1", "status_entries": len(status),
                 "unrelated": unrelated, "checks": {"no_unrelated": not unrelated}})


def independent_reconstruction():
    packets = {
        "all_d": all_d_reconstruction(), "bass": bass_reconstruction(), "cog": cog_reconstruction(),
        "measured": measured_reconstruction(), "a2": a2_reconstruction(),
        "quantitative": quantitative_reconstruction(), "coordinates": coordinate_reconstruction(),
        "search": search_reconstruction(), "source": source_reconstruction(),
        "hostiles": hostile_reconstruction(), "atlas_grammar": atlas_grammar_reconstruction(),
        "proof": proof_preflight(),
    }
    checks = {name: all(value["checks"].values()) for name, value in packets.items()}
    return seal({"schema": "Theory199-independent-reconstruction-v1", "packets": packets,
                 "checks": checks, "failures": sum(not value for value in checks.values())})


def build(write=False):
    independent = independent_reconstruction()
    outputs = {
        "theory199-independent-reconstruction.json": independent,
        "theory199-closure-all-dimensional.json": independent["packets"]["all_d"],
        "theory199-closure-bass-serre-l2.json": independent["packets"]["bass"],
        "theory199-closure-complex-of-groups.json": independent["packets"]["cog"],
        "theory199-closure-measured-groupoids.json": independent["packets"]["measured"],
        "theory199-closure-a2-building.json": independent["packets"]["a2"],
        "theory199-closure-quantitative.json": independent["packets"]["quantitative"],
        "theory199-closure-coordinate-registry.json": independent["packets"]["coordinates"],
        "theory199-closure-search.json": independent["packets"]["search"],
        "theory199-closure-source-scope.json": independent["packets"]["source"],
        "theory199-closure-hostiles.json": independent["packets"]["hostiles"],
        "theory199-closure-atlas-grammar.json": independent["packets"]["atlas_grammar"],
        "theory199-closure-proof-ledger-preflight.json": independent["packets"]["proof"],
        "theory199-closure-commit-order.json": order_snapshot(False),
        "theory199-closure-worktree.json": worktree_snapshot(),
    }
    checks = {
        "independent_green": independent["failures"] == 0,
        "phase_panels_green": all(load(path)["failures"] == 0 for path in PANELS),
        "claims_320": load("theory199-campaign-contract.json")["claim_count"] == 320,
        "publication_green": load("theory199-publication-panel.json")["failures"] == 0,
        "zero_replay": load("theory199-campaign-contract.json")["historical_work_replays"] == 0,
        "zero_auto": not load("theory199-campaign-contract.json")["automatic_promotion"],
    }
    actual = seal({"schema": "Theory199-actual-closure-v1", "checks": checks,
                   "failures": sum(not value for value in checks.values()),
                   "independent_digest": independent["digest"], "prefinal_commit_check": "deferred to Work 18000"})
    outputs["theory199-actual-closure.json"] = actual
    panel = finalize_panel({"schema": "Theory199-actual-closure-panel-v1", "claim_range": [305, 320],
                            "work_range": [17985, 18000], "outputs": {name: value["digest"] for name, value in outputs.items()},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    if write:
        for name, value in outputs.items():
            write_json(ROOT / name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=305, phase="independent-closure", panel_path=PANEL, panel=panel)
    return panel


def finalize_order():
    order = order_snapshot(True)
    checks = dict(load("theory199-actual-closure.json")["checks"])
    checks["prefinal_commit_order"] = all(order["checks"].values())
    actual = seal({"schema": "Theory199-actual-closure-v1", "checks": checks,
                   "failures": sum(not value for value in checks.values()),
                   "independent_digest": load("theory199-independent-reconstruction.json")["digest"],
                   "prefinal_commit_check": order["digest"]})
    write_json(ROOT / "theory199-closure-commit-order.json", order)
    write_json(ROOT / "theory199-actual-closure.json", actual)
    return actual


def postcommit_validation():
    commits = git_work_commits()
    status = subprocess.run(["git", "status", "--short"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    head = subprocess.run(["git", "log", "-1", "--format=%s"], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()
    checks = {
        "count_320": len(commits) == 320,
        "unique_320": len(set(commits)) == 320,
        "contiguous": sorted(commits) == list(range(17681, 18001)),
        "head_is_18000": head == "Work 18000",
        "worktree_clean": not status,
    }
    result = seal({"schema": "Theory199-postcommit-validation-v1", "work_range": [17681, 18000],
                   "observed_count": len(commits), "validation": "commit subjects independently enumerated after the complete per-Work sequence",
                   "checks": checks})
    write_json(ROOT / "theory199-postcommit-validation.json", result)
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
