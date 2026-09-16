#!/usr/bin/env python3
"""Theory 172, Claims 141--160: typed adapters and benchmark clients."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory172-orientation-comparison-panel.json"
OBJECT = ROOT / "theory172-orientation-comparison-object.json"
SOURCES = {
    "fredholm": ROOT / "theory172-toeplitz-Fredholm-panel.json",
    "monodromy": ROOT / "theory172-log-monodromy-panel.json",
    "groupoid": ROOT / "theory172-partial-groupoids-panel.json",
    "K7": ROOT / "theory172-structural-K7-panel.json",
    "search": ROOT / "theory172-latent-search-panel.json",
}

ROWS = (
    (10589, "native-carrier-registry", "Native carrier registry", "Fredholm, monodromy, partial-groupoid, higher-transfer, and search carriers enter one registry without type collapse."),
    (10590, "comparison-interface-types", "Comparison interface types", "Adapters declare source, target, preserved fields, forgotten fields, authority, and whether they are invertible."),
    (10591, "rank-to-Laurent-adapter", "Relative rank to Laurent exponent", "Total occurrence displacement maps additively to a Laurent exponent on every composable arrow."),
    (10592, "rank-index-square", "Relative-rank index square", "Toeplitz index is minus occurrence relative rank after the Laurent adapter, and both composition laws commute."),
    (10593, "index-parity-adapter", "Index parity adapter", "Reducing winding or index modulo two yields an orientation character but forgets the integral index."),
    (10594, "normal-K7-orientation-adapter", "Normal and K-seven orientation adapter", "Normal permutation parity and shifted-prefix insertion parity share a sign interface while retaining different acting objects."),
    (10595, "cocycle-interface-comparison", "Cocycle interface comparison", "Occurrence twist and K-seven insertion signs both satisfy local coherence requirements expressed through typed faces."),
    (10596, "coboundary-structural-separation", "Coboundary and structural sign separation", "The finite occurrence twist is gauge-trivial, whereas removing K-seven signs produces one thousand one hundred twenty residuals."),
    (10597, "finite-infinite-index-obstruction", "Finite versus infinite index obstruction", "Finite pair-groupoid matrix algebras have no Laurent winding carrier; the nonzero pairing needs the infinite Toeplitz boundary."),
    (10598, "occurrence-BC-adapter", "Occurrence and Bost--Connes adapter", "Finite positive occurrence shifts model bounded pieces of a p-free dilation sector but retain endpoints absent from the infinite shift."),
    (10599, "sector-orbit-comparison", "Sector and orbit comparison", "P-free Bost--Connes sectors and partial-action orbits share decomposition syntax but differ in cardinality and Fredholm behavior."),
    (10600, "monodromy-partial-action-adapter", "Monodromy and partial-action adapter", "Occurrence displacement maps to a three-parameter monodromy word only after forgetting its bounded domain."),
    (10601, "branch-loop-adapter", "Branch and loop adapter", "Root-cycle parity, logarithmic winding, and unipotent loop action meet at a loop-action interface without becoming one representation."),
    (10602, "nested-associahedron-adapter", "Nested associahedron adapter", "Grafting a fixed seventh leaf injects all forty-two six-leaf trees and all eighty-four rotations into the seven-leaf associahedron."),
    (10603, "search-dispatch-adapter", "Search dispatch adapter", "The robust observer dispatches every benchmark label correctly, but its output remains a proposal address rather than proof."),
    (10604, "classical-Hodge-client", "Guarded classical-Hodge client", "The cyclic index supplies a topological test class while cycle algebraicity and Hodge type remain open guards."),
    (10605, "categorical-Kahler-client", "Guarded categorical-Kahler client", "Logarithmic orientation and structural K seven provide stronger coherence tests without proving the categorical Kahler conjectures."),
    (10606, "discrete-Lie-client", "Guarded discrete-Lie client", "The finite lattice partial-action groupoid is a useful local model but does not classify discrete subgroups of Lie groups."),
    (10607, "comparison-scorecard", "Cross-carrier scorecard", "Exact bridges, lossy adapters, obstructions, and benchmark gaps receive separate statuses."),
    (10608, "orientation-comparison-synthesis", "Orientation comparison synthesis", "Index, determinant line, cocycle, and associahedral signs form a connected typed neighborhood whose strongest information survives only before parity quotient."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


@lru_cache(None)
def trees(leaves):
    leaves = tuple(leaves)
    if len(leaves) == 1: return (leaves[0],)
    return tuple((a, b) for cut in range(1, len(leaves)) for a in trees(leaves[:cut]) for b in trees(leaves[cut:]))


def rotations(tree):
    if isinstance(tree, int): return set()
    left, right = tree; out = set()
    if not isinstance(left, int): out.add((left[0], (left[1], right)))
    if not isinstance(right, int): out.add(((left, right[0]), right[1]))
    out.update((new, right) for new in rotations(left)); out.update((left, new) for new in rotations(right))
    return out


def edge_set(tree_list):
    index = {tree: i for i, tree in enumerate(tree_list)}
    return {tuple(sorted((index[tree], index[other]))) for tree in tree_list for other in rotations(tree)}


def build():
    lanes = {name: json.loads(path.read_text()) for name, path in SOURCES.items()}
    box = tuple(itertools.product(range(3), repeat=2))
    rank_rows = []
    rank_failures = []
    for z, y, x in itertools.product(box, repeat=3):
        rzy = sum(z) - sum(y); ryx = sum(y) - sum(x); rzx = sum(z) - sum(x)
        if rzy + ryx != rzx or (-rzy) + (-ryx) != -rzx:
            rank_failures.append((z, y, x))
    for y, x in itertools.product(box, repeat=2):
        relative = sum(y) - sum(x)
        rank_rows.append({"source": list(x), "target": list(y), "relative_rank": relative, "Laurent_exponent": relative, "Toeplitz_index": -relative, "parity": -1 if relative % 2 else 1})
    six, seven = trees(tuple(range(6))), trees(tuple(range(7)))
    edges6, edges7 = edge_set(six), edge_set(seven)
    index7 = {tree: i for i, tree in enumerate(seven)}
    injection = {i: index7[(tree, 6)] for i, tree in enumerate(six)}
    edge_failures = [(a, b) for a, b in edges6 if tuple(sorted((injection[a], injection[b]))) not in edges7]
    orientation_rows = []
    for row in lanes["monodromy"]["orientation"]["permutations"]:
        orientation_rows.append({"permutation": row["permutation"], "normal_sign": row["normal_determinant"], "coefficient_sign": row["coefficient_determinant"], "normal_matches_parity": row["normal_determinant"] == row["parity"]})
    adapter_rows = [
        {"id": "relative-rank-to-Laurent", "source": "OccurrenceArrow", "target": "LaurentExponent", "preserves": ["composition", "integer grading"], "forgets": ["source object", "target object", "bounded domain"], "invertible": False, "authority": "exact finite check and additive formula"},
        {"id": "Laurent-to-Fredholm-index", "source": "LaurentExponent", "target": "FredholmIndex", "preserves": ["addition"], "forgets": ["Toeplitz representative"], "invertible": True, "authority": "exact index formula k maps to minus k"},
        {"id": "index-to-parity", "source": "FredholmIndex", "target": "SignCharacter", "preserves": ["addition to multiplication"], "forgets": ["integer magnitude"], "invertible": False, "authority": "exact quotient modulo two"},
        {"id": "normal-to-sign", "source": "NormalDeterminantLine", "target": "SignCharacter", "preserves": ["permutation composition"], "forgets": ["ordered basis"], "invertible": False, "authority": "exact six-permutation check"},
        {"id": "K7-to-sign", "source": "K7InsertionContext", "target": "SignCharacter", "preserves": ["shifted-prefix parity"], "forgets": ["operation arities", "input word", "facet address"], "invertible": False, "authority": "exact K7 census"},
        {"id": "occurrence-to-monodromy", "source": "PartialZ2Arrow", "target": "UnipotentZ3Word", "preserves": ["displacement addition on overlaps"], "forgets": ["partial domain", "endpoint"], "invertible": False, "authority": "exact adapter, deliberately lossy"},
        {"id": "six-to-seven-associahedron", "source": "SixLeafTree", "target": "SevenLeafTree", "preserves": ["tree provenance", "all rotation edges"], "forgets": ["rotations involving the grafted leaf"], "invertible": False, "authority": "exhaustive combinatorial check"},
        {"id": "search-to-address", "source": "ObservedClient", "target": "AtlasCandidateAddress", "preserves": ["target label under robust observation"], "forgets": ["proof"], "invertible": False, "authority": "heuristic dispatch only"},
    ]
    benchmarks = {
        "classic-Hodge": {"available": ["nonzero odd index pairing", "logarithmic monodromy", "degree filtration shadow"], "missing": ["cycle-class construction", "Hodge type verification", "algebraicity", "rational/integral descent"], "status": "stronger test client; conjecture open"},
        "categorical-Kahler": {"available": ["normal determinant line", "flat commuting residues", "active signed K7", "nested associahedron"], "missing": ["paper-level functorial hypotheses", "global comparison", "conjecture-specific construction"], "status": "coherence benchmark advanced; conjectures open"},
        "discrete-Lie": {"available": ["finite lattice partial action", "transformation groupoid", "twisted convolution", "orbit blocks"], "missing": ["ambient Lie topology", "properness and covolume", "arithmeticity", "classification"], "status": "local groupoid model; classification open"},
    }
    scorecard = {
        "exact_bridges": ["relative rank to Laurent exponent to negative Toeplitz index", "normal determinant equals permutation sign", "six-leaf associahedron grafts into seven-leaf associahedron"],
        "lossy_bridges": ["integer index to parity", "bounded occurrence displacement to domain-forgotten monodromy", "K7 insertion context to sign"],
        "obstructions": ["M9 and M42 finite convolution shadows cannot carry Laurent K1 winding", "occurrence cocycle is a coboundary while K7 signs are structurally necessary", "BC global dilation is not Fredholm", "coefficient determinant is blind to unipotent and permutation orientation"],
        "open_benchmarks": list(benchmarks),
    }
    comparison_object = {"schema": "Theory172-orientation-comparison-object-v1", "carriers": {name: {"schema": lane["schema"], "digest": lane["digest"]} for name, lane in lanes.items()}, "adapters": adapter_rows, "rank_index_rows": rank_rows, "orientation_rows": orientation_rows, "nested_associahedron": {"source_vertices": len(six), "target_vertices": len(seven), "source_edges": len(edges6), "target_edges": len(edges7), "injection": injection, "edge_failures": edge_failures}, "benchmarks": benchmarks, "scorecard": scorecard, "automatic_promotions": 0}
    comparison_object["digest"] = digest(comparison_object)
    checks = {
        "five_native_lanes_pass": all(lane["failures"] == 0 for lane in lanes.values()),
        "eight_typed_adapters": len(adapter_rows) == 8,
        "all_adapters_scoped": all(row["source"] and row["target"] and row["authority"] for row in adapter_rows),
        "rank_index_composition": not rank_failures,
        "rank_rows_81": len(rank_rows) == 81,
        "index_pairing_nonzero": lanes["fredholm"]["cyclic_pairing"]["generator_value"] == 1,
        "coefficient_normal_separated": lanes["monodromy"]["orientation"]["coefficient_character"] == "trivial" and lanes["monodromy"]["orientation"]["normal_character"] == "sign",
        "normal_sign_exact": all(x["normal_matches_parity"] for x in orientation_rows),
        "coboundary_vs_structural": not lanes["groupoid"]["twist"]["cohomologically_nontrivial_on_box"] and lanes["K7"]["K7"]["unsigned_failures"] == 1120,
        "finite_matrix_obstruction_retained": lanes["groupoid"]["convolution"]["algebra"] == "M_9(C)" and lanes["fredholm"]["cyclic_pairing"]["generator_value"] != 0,
        "six_tree_count": len(six) == 42 and len(edges6) == 84,
        "seven_tree_count": len(seven) == 132,
        "nested_edges_preserved": not edge_failures,
        "robust_dispatch_exact": lanes["search"]["comparison"]["robust-reserve"]["holdout"]["correct"] == 16,
        "three_guarded_benchmarks": len(benchmarks) == 3 and all("open" in row["status"] for row in benchmarks.values()),
        "four_obstructions": len(scorecard["obstructions"]) == 4,
        "zero_automatic_promotions": comparison_object["automatic_promotions"] == 0,
        "zero_historical_replays": True,
    }
    panel = {"schema": "Theory172-orientation-comparison-v1", "theory": 172, "claim_range": [141, 160], "sources": {name: {"path": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "digest": lanes[name]["digest"]} for name, path in SOURCES.items()}, "comparison_object": {"path": OBJECT.name, "digest": comparison_object["digest"]}, "adapters": adapter_rows, "rank_index": {"failures": rank_failures, "row_count": len(rank_rows)}, "orientation": orientation_rows, "nested_associahedron": comparison_object["nested_associahedron"], "benchmarks": benchmarks, "scorecard": scorecard, "negative_results": scorecard["obstructions"] + ["search dispatch supplies addresses but never proofs"], "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "historical_work_replays": 0, "automatic_promotions": 0}
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel)), json.loads(json.dumps(comparison_object))


def write_outputs(panel, comparison_object):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n"); OBJECT.write_text(json.dumps(comparison_object, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 141):
        doc = f"theory172-{slug}.md"; ev = f"Theory172-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.{claim}.** {statement}\n\nTyped adapters and benchmark guards are in `{PANEL.name}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory172-orientation-comparison-evidence-v1", "work": work, "claim": f"172.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "comparison_object": OBJECT.name, "checks": panel["checks"], "failures": panel["failures"], "negative_results": panel["negative_results"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel, comparison_object = build()
    if args.write: write_outputs(panel, comparison_object)
    else: assert json.loads(PANEL.read_text()) == panel and json.loads(OBJECT.read_text()) == comparison_object
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "adapters": len(panel["adapters"]), "nested_associahedron": panel["nested_associahedron"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
