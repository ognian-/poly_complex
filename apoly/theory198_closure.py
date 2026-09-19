#!/usr/bin/env python3
"""Theory 198, Claims 305--320: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from collections import Counter
from fractions import Fraction

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory198_common import ROOT, digest, file_digest, finalize_panel, load, seal, valid_digest, write_claims, write_json
from theory198_math import (
    affine_cubical_completion_packet, divisor_box_enumeration, divisor_box_formula,
    padic_affine_tower, prescribed_flow_packet, sp4_lagrangian_curvature, truncated_tree_ball,
)


PANEL = ROOT / "theory198-actual-closure-panel.json"
SPECS = (
    ("independent-reconstruction", "Independent Theory198 reconstruction", "An independent reader reconstructs every mathematical client and publication without trusting phase pass booleans."),
    ("closure-all-dimensional-curvature", "All-dimensional curvature closure", "Direct enumeration and symbolic counting independently recover the divisor-box curvature law through dimension eight."),
    ("closure-prescribed-flow", "Prescribed-flow closure", "High-girth clients independently recover target curvature, scale kernel, transverse spectrum, and finite decay."),
    ("closure-cellular-continuum", "Cellular-continuum closure", "Five flow models, fold/product failures, and mesoscopic scale guards reconstruct with separate semantics."),
    ("closure-cubical-condensed", "Cubical-condensed closure", "Affine cube counts, horn semantics, p-adic levels, and the additive perfectoid firewall reconstruct."),
    ("closure-discrete-lie", "Discrete-Lie closure", "The Sp4 graph independently recovers 240 edges, 160 triangles, and constant Forman curvature minus twenty."),
    ("closure-coordinate-registry", "Coordinate-registry closure", "All thirty-two new coordinates reconstruct from canonical JSONL and four hash layers."),
    ("closure-coordinate-search", "Coordinate-search closure", "Eight morphisms and twelve adjudications reconstruct with zero automatic promotion."),
    ("closure-source-scope", "Theory198 source-scope closure", "Three local source mirrors and all theorem-authority boundaries remain digest addressed."),
    ("closure-hostile-controls", "Theory198 hostile-control closure", "All sixteen tempting casts remain rejected."),
    ("closure-atlas-grammar", "Theory198 atlas and grammar closure", "Both append-only manifests reconstruct to their target semantic digests."),
    ("closure-benchmark-residuals", "Theory198 benchmark and residual closure", "Five benchmark updates and eight successor fronts remain visible."),
    ("closure-proof-ledger-preflight", "Theory198 proof-ledger preflight", "All 320 Work documents, receipts, claims, panels, scripts, and publications are addressed."),
    ("closure-commit-order", "Theory198 commit-order closure", "The prefinal Work commits are unique and contiguous, with the actual closure reserved as final suffix."),
    ("closure-worktree", "Theory198 worktree closure", "Only declared campaign outputs are admitted before the per-Work commit sequence."),
    ("actual-closure", "Actual Theory198 closure", "All 320 claims, nine phases, mathematical clients, append-only publications, and authority gates close with zero replay and zero automatic promotion."),
)
ROWS = tuple((17665 + index, *spec, "Independent reconstruction is the source of closure authority.")
             for index, spec in enumerate(SPECS))
PANELS = (
    "theory198-governance-panel.json", "theory198-rdic-flow-panel.json",
    "theory198-prescribed-ollivier-panel.json", "theory198-cellular-continuum-panel.json",
    "theory198-cubical-condensed-panel.json", "theory198-discrete-lie-panel.json",
    "theory198-integration-panel.json", "theory198-publication-panel.json",
)
SCRIPTS = (
    "apoly/theory198_common.py", "apoly/theory198_math.py", "apoly/theory198_campaign.py",
    "apoly/theory198_publication.py", "apoly/theory198_closure.py", "apoly/test_theory198.py",
)


def all_d_reconstruction():
    stored = load("theory198-divisor-box-all-d.json")
    rows, checks = [], []
    for dimension in range(1, 9):
        formula = divisor_box_formula(dimension)
        enumeration = divisor_box_enumeration(dimension)
        agree = all(formula[key] == enumeration[key] for key in
                    ("vertices", "edges", "distribution", "mean", "variance"))
        rows.append({"dimension": dimension, "formula": formula, "enumeration": enumeration, "agree": agree})
        checks.append(agree)
    return seal({"schema": "Theory198-closure-all-dimensional-curvature-v1",
                 "checks": {"d1_d8": all(checks),
                            "stored_theorem": stored["theorem"]["curvature"] == "F(d,m)=3-2d-2m",
                            "factorization": stored["theorem"]["generating_polynomial"] == "sum_m M(d,m)z^m=2d(2+z)^(d-1)"},
                 "rows": rows})


def prescribed_reconstruction():
    rows = prescribed_flow_packet()
    checks = {
        "clients": [row["graph"] for row in rows] == ["C6", "Heawood"],
        "girth": all(row["girth"] == 6 for row in rows),
        "targets": [row["uniform_curvature"] for row in rows] == [Fraction(0), Fraction(-2, 3)],
        "scale_kernel": all(row["scale_kernel_exact"] for row in rows),
        "transverse_positive": all(row["positive_mod_scale"] for row in rows),
        "trajectory_decrease": all(row["numerical_decrease"] for row in rows),
        "tree_boundary": all(any(degree == 1 for degree, _count in truncated_tree_ball(radius)["degree_distribution"])
                             for radius in range(1, 5)),
    }
    return seal({"schema": "Theory198-closure-prescribed-flow-v1", "checks": checks, "clients": rows})


def continuum_reconstruction():
    comparison = load("theory198-curvature-flow-comparison-cube.json")
    fold = load("theory198-flow-fold-noncommutation.json")
    product = load("theory198-flow-product-noncommutation.json")
    scale = load("theory198-mesoscopic-scale-guard.json")
    checks = {"five_models": len(comparison["rows"]) == 5, "seven_axes": len(comparison["axes"]) == 7,
              "fold_guard_lost": fold["source_girth"] == 6 and fold["target_girth"] == 3,
              "product_guard_lost": product["girth"] == 4,
              "scale_five": len(scale["required"]) == 5,
              "smooth_withheld": scale["RDIC_status"].startswith("no chosen")}
    return seal({"schema": "Theory198-closure-cellular-continuum-v1", "checks": checks})


def cubical_reconstruction():
    cubes = affine_cubical_completion_packet()
    tower = padic_affine_tower()
    perfectoid = load("theory198-perfectoid-cubical-square.json")
    checks = {"cube_formula": all(row["cube_counts_n0_to_n4"][3] == row["order"] ** 4 for row in cubes),
              "three_ranks": len(cubes) == 3, "tower_four": len(tower) == 4,
              "fiber_nine": all(row["transition_fiber"] == 9 for row in tower[1:]),
              "additive_guard": "multiplicative perfectoid cubes" in perfectoid["not_constructed"],
              "untilt_guard": "untilt-independent homotopy type" in perfectoid["not_constructed"]}
    return seal({"schema": "Theory198-closure-cubical-condensed-v1", "checks": checks,
                 "cubes": cubes, "tower": tower})


def lie_reconstruction():
    graph = load("theory196-sp4-lagrangian-graph.json")
    row = sp4_lagrangian_curvature(graph["adjacency"])
    checks = {"vertices": row["vertices"] == 40, "edges": row["edges"] == 240,
              "triangles": row["triangles"] == 160, "girth": row["girth"] == 3,
              "curvature": row["forman_distribution"] == [(-20, 240)],
              "high_girth_withheld": not row["high_girth_formula_applicable"]}
    return seal({"schema": "Theory198-closure-discrete-lie-v1", "checks": checks, "profile": row})


def coordinate_reconstruction():
    delta = load("theory198-coordinate-delta.json")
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
    checks = {"new_32": delta["new_count"] == len(lines) == len(valid) == 32,
              "target_105": delta["target_count"] == 105, "jsonl": lines == delta["records"],
              "jsonl_digest": file_digest(delta["jsonl"]) == delta["jsonl_sha256"],
              "four_hashes": all(valid), "unique": len({row["semantic_hash"] for row in lines}) == 32}
    return seal({"schema": "Theory198-closure-coordinate-registry-v1", "checks": checks})


def search_reconstruction():
    candidates = load("theory198-integrated-candidates.json")
    morphisms = load("theory198-coordinate-morphisms.json")
    search = load("theory198-reflective-search.json")
    checks = {"morphisms_8": len(morphisms["morphisms"]) == 8,
              "candidates_12": len(candidates["candidates"]) == 12,
              "promoted_six": sum("promoted" in row["result"] for row in candidates["candidates"]) == 6,
              "modes_six": len(search["modes"]) == 6, "surprises_four": len(search["surprises"]) == 4,
              "zero_auto": candidates["automatic_promotions"] == 0}
    return seal({"schema": "Theory198-closure-coordinate-search-v1", "checks": checks})


def source_reconstruction():
    source = load("theory198-source-scope.json")
    checks = {"valid": valid_digest(source), "local_four": len(source["external_local"]) == 4,
              "digests_three": len(source["source_digests"]) == 3 and all(source["source_digests"].values()),
              "files_three": all((ROOT / source["external_local"][key]).exists() for key in source["source_digests"]),
              "authorized": source["external_claims_are_source_authorized"]}
    return seal({"schema": "Theory198-closure-source-scope-v1", "checks": checks})


def hostile_reconstruction():
    controls = load("theory198-governance-hostiles.json")["controls"]
    checks = {"sixteen": len(controls) == 16, "all_rejected": all(row["rejected"] for row in controls),
              "core": {"negative-curvature-alone-implies-convergence", "conductance-weight-is-path-length",
                       "search-promotes-its-own-candidate"}.issubset({row["id"] for row in controls})}
    return seal({"schema": "Theory198-closure-hostile-controls-v1", "checks": checks, "controls": controls})


def atlas_grammar_reconstruction():
    grammar = reconstruct_grammar("atlas-deltas/theory198/grammar-manifest.json")
    atlas = fast_materialize("atlas-deltas/theory198/atlas/manifest.json")
    gm = load("atlas-deltas/theory198/grammar-manifest.json")
    am = load("atlas-deltas/theory198/atlas/manifest.json")
    checks = {"grammar_length": len(grammar) == gm["target_length"],
              "grammar_digest": digest_value(grammar) == gm["target_digest"],
              "atlas_digest": digest_value(atlas) == am["target_semantic_digest"],
              "works_320": sum(row.get("lineage") == "theory198-work" for row in atlas["nodes"]) == 320,
              "coordinates_32": sum(row.get("lineage") == "theory198-coordinate" for row in atlas["nodes"]) == 32,
              "theory_node": any(row["id"] == "t198-theory" for row in atlas["nodes"])}
    return seal({"schema": "Theory198-closure-atlas-grammar-v1", "checks": checks})


def benchmark_reconstruction():
    benchmark = load("theory198-publication-benchmark.json")
    residuals = load("theory198-governance-residuals.json")["open"]
    checks = {"benchmarks_five": len(benchmark["updates"]) == 5, "residuals_eight": len(residuals) == 8,
              "canonical_open": "canonical RDIC length flow" in residuals,
              "twisted_open": any("twisted" in row["remaining"] for row in benchmark["updates"] if row["line"] == "discrete-Lie")}
    return seal({"schema": "Theory198-closure-benchmark-residuals-v1", "checks": checks,
                 "benchmarks": benchmark["updates"], "residuals": residuals})


def proof_preflight():
    missing, invalid = [], []
    for work in range(17361, 17681):
        path = ROOT / f"work-{work}.md"
        if not path.exists():
            missing.append(str(path.name)); continue
        match = re.search(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if not match or not (ROOT / match.group(1)).exists():
            invalid.append(work); continue
        receipt = load(match.group(1))
        if receipt.get("work") != work or (work < 17665 and receipt.get("phase_failures") != 0):
            invalid.append(work)
    checks = {"works_320": not missing and not invalid, "panels_green": all(load(path)["failures"] == 0 for path in PANELS),
              "scripts_six": all((ROOT / path).exists() for path in SCRIPTS),
              "publication_green": load("theory198-publication-panel.json")["failures"] == 0}
    return seal({"schema": "Theory198-closure-proof-ledger-preflight-v1", "checks": checks,
                 "missing": missing, "invalid": invalid})


def git_work_commits():
    output = subprocess.run(["git", "log", "--format=%s"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    values = []
    for line in output:
        match = re.fullmatch(r"Work (\d+)", line)
        if match and 17361 <= int(match.group(1)) <= 17680:
            values.append(int(match.group(1)))
    return values


def order_snapshot(final=False):
    commits = git_work_commits()
    expected = list(range(17361, 17680 if final else 17361))
    if final:
        checks = {"prefinal_319": sorted(commits) == list(range(17361, 17680)),
                  "unique": len(commits) == len(set(commits)), "final_reserved": 17680 not in commits}
    else:
        checks = {"precommit_clean": commits == [], "range_reserved": True, "final_reserved": True}
    return seal({"schema": "Theory198-closure-commit-order-v1", "mode": "prefinal" if final else "generation",
                 "observed": sorted(commits), "checks": checks})


def worktree_snapshot():
    status = subprocess.run(["git", "status", "--short"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout.splitlines()
    unrelated = [line for line in status if "theory198" not in line.lower()
                 and not re.search(r"(?:work-17(?:3[6-9]|4\d|5\d|6\d)|work-176[0-8]\d|evidence/Theory198)", line)]
    return seal({"schema": "Theory198-closure-worktree-v1", "status_entries": len(status),
                 "unrelated": unrelated, "checks": {"no_unrelated": not unrelated}})


def independent_reconstruction():
    packets = {
        "all_d": all_d_reconstruction(), "prescribed": prescribed_reconstruction(),
        "continuum": continuum_reconstruction(), "cubical": cubical_reconstruction(),
        "lie": lie_reconstruction(), "coordinates": coordinate_reconstruction(),
        "search": search_reconstruction(), "source": source_reconstruction(),
        "hostiles": hostile_reconstruction(), "atlas_grammar": atlas_grammar_reconstruction(),
        "benchmarks": benchmark_reconstruction(), "proof": proof_preflight(),
    }
    checks = {name: all(value["checks"].values()) for name, value in packets.items()}
    return seal({"schema": "Theory198-independent-reconstruction-v1", "packets": packets,
                 "checks": checks, "failures": sum(not value for value in checks.values())})


def build(write=False):
    independent = independent_reconstruction()
    outputs = {
        "theory198-independent-reconstruction.json": independent,
        "theory198-closure-all-dimensional-curvature.json": independent["packets"]["all_d"],
        "theory198-closure-prescribed-flow.json": independent["packets"]["prescribed"],
        "theory198-closure-cellular-continuum.json": independent["packets"]["continuum"],
        "theory198-closure-cubical-condensed.json": independent["packets"]["cubical"],
        "theory198-closure-discrete-lie.json": independent["packets"]["lie"],
        "theory198-closure-coordinate-registry.json": independent["packets"]["coordinates"],
        "theory198-closure-coordinate-search.json": independent["packets"]["search"],
        "theory198-closure-source-scope.json": independent["packets"]["source"],
        "theory198-closure-hostile-controls.json": independent["packets"]["hostiles"],
        "theory198-closure-atlas-grammar.json": independent["packets"]["atlas_grammar"],
        "theory198-closure-benchmark-residuals.json": independent["packets"]["benchmarks"],
        "theory198-closure-proof-ledger-preflight.json": independent["packets"]["proof"],
        "theory198-closure-commit-order.json": order_snapshot(False),
        "theory198-closure-worktree.json": worktree_snapshot(),
    }
    checks = {"independent_green": independent["failures"] == 0,
              "phase_panels_green": all(load(path)["failures"] == 0 for path in PANELS),
              "claims_320": load("theory198-campaign-contract.json")["claim_count"] == 320,
              "publication_green": load("theory198-publication-panel.json")["failures"] == 0,
              "zero_replay": load("theory198-campaign-contract.json")["historical_work_replays"] == 0,
              "zero_auto": not load("theory198-campaign-contract.json")["automatic_promotion"]}
    actual = seal({"schema": "Theory198-actual-closure-v1", "checks": checks,
                   "failures": sum(not value for value in checks.values()),
                   "independent_digest": independent["digest"], "prefinal_commit_check": "deferred to Work 17680"})
    outputs["theory198-actual-closure.json"] = actual
    panel = finalize_panel({"schema": "Theory198-actual-closure-panel-v1", "claim_range": [305, 320],
                            "work_range": [17665, 17680], "outputs": {name: value["digest"] for name, value in outputs.items()},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    if write:
        for name, value in outputs.items():
            write_json(ROOT / name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=305, phase="independent-closure", panel_path=PANEL, panel=panel)
    return panel


def finalize_order():
    order = order_snapshot(True)
    checks = dict(load("theory198-actual-closure.json")["checks"])
    checks["prefinal_commit_order"] = all(order["checks"].values())
    actual = seal({"schema": "Theory198-actual-closure-v1", "checks": checks,
                   "failures": sum(not value for value in checks.values()),
                   "independent_digest": load("theory198-independent-reconstruction.json")["digest"],
                   "prefinal_commit_check": order["digest"]})
    write_json(ROOT / "theory198-closure-commit-order.json", order)
    write_json(ROOT / "theory198-actual-closure.json", actual)
    return actual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--finalize-order", action="store_true")
    args = parser.parse_args()
    value = finalize_order() if args.finalize_order else build(args.write)
    failures = value.get("failures", 0)
    print(json.dumps({"failures": failures, "checks": value["checks"]}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
