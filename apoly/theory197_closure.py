#!/usr/bin/env python3
"""Theory 197, Claims 257--272: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import re
import sqlite3
import subprocess
from collections import Counter
from fractions import Fraction

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory197_common import (
    ROOT, digest, file_digest, finalize_panel, load, seal, valid_digest, write_claims, write_json,
)


PANEL = ROOT / "theory197-actual-closure-panel.json"
OUTPUTS = {
    "theory197-independent-reconstruction.json": "independent",
    "theory197-closure-common-fiber.json": "common",
    "theory197-closure-equivariant-chow.json": "equivariant",
    "theory197-closure-rdic-curvature.json": "curvature",
    "theory197-closure-weighted-carry.json": "carry",
    "theory197-closure-corpus-index.json": "corpus",
    "theory197-closure-coordinate-registry.json": "coordinates",
    "theory197-closure-coordinate-search.json": "search",
    "theory197-closure-source-scope-audit.json": "source",
    "theory197-closure-hostile-controls.json": "hostiles",
    "theory197-atlas-grammar-validation.json": "atlas_grammar",
    "theory197-closure-benchmark-residuals.json": "benchmarks",
    "theory197-closure-proof-ledger-preflight.json": "proof",
    "theory197-closure-commit-order.json": "order",
    "theory197-closure-worktree.json": "worktree",
    "theory197-closure-integrated-theorem.json": "theorem",
}
SPECS = (
    ("independent-reconstruction", "Independent Theory197 reconstruction", "An independent reader reconstructs the mathematical clients, coordinate layer, corpus projection, and append-only publication without trusting phase booleans."),
    ("closure-common-fiber", "Common-fiber closure", "The Koszul tensor square and elliptic cohomology independently recover the same guarded exterior algebra over the residue field."),
    ("closure-equivariant-chow", "Equivariant-Chow closure", "The S3 character, irreducible multiplicities, invariant profile, and genus response recompute exactly."),
    ("closure-rdic-curvature", "RDIC-curvature closure", "Prime-exponent boxes independently recover their edge counts and Forman distributions while observer firewalls remain active."),
    ("closure-weighted-carry", "Weighted-carry closure", "Direct digit arithmetic independently verifies the discounted carry identity and its Kummer forgetting map."),
    ("closure-corpus-index", "Corpus-index closure", "The durable packets, search ledger, and candidate cards agree with the disposable SQLite query projection."),
    ("closure-coordinate-registry", "Coordinate-registry closure", "All twenty-nine new typed coordinates reconstruct from canonical JSONL with four hash levels and source digests."),
    ("closure-coordinate-search", "Coordinate-search closure", "The finite relation graph, exact morphisms, candidates, and hostile separators reconstruct without automatic promotion."),
    ("closure-source-scope", "Theory197 closure source scope", "Native calculations, inherited evidence, theorem-authorized transport, and open external claims remain separated."),
    ("closure-hostile-controls", "Theory197 hostile-control closure", "All twelve tempting promotions remain explicitly rejected."),
    ("closure-atlas-grammar", "Theory197 atlas and grammar closure", "Both append-only manifests reconstruct to their declared counts and semantic digests."),
    ("closure-benchmark-residuals", "Theory197 benchmark and residual closure", "Eight benchmark updates and six successor requests remain visible and scoped."),
    ("closure-proof-ledger-preflight", "Theory197 proof-ledger preflight", "All 272 Works, receipts, panels, scripts, and publication records are addressed without replay."),
    ("closure-commit-order", "Theory197 commit-order closure", "The 256 preclosure Work commits are unique and the sixteen closure slots form one reserved suffix."),
    ("closure-worktree", "Theory197 worktree closure", "Only declared closure outputs are admitted during generation; unrelated changes are absent."),
    ("actual-closure", "Actual Theory197 closure", "All 272 claims, nine phases, mathematical clients, publications, reconstructions, and authority gates close with zero replay and zero automatic promotion."),
)
ROWS = tuple((17345 + index, *spec) for index, spec in enumerate(SPECS))
PANELS = (
    "theory197-governance-panel.json", "theory197-realization-panel.json",
    "theory197-equivariant-chow-panel.json", "theory197-rdic-curvature-panel.json",
    "theory197-prime-carry-panel.json", "theory197-corpus-adapters-panel.json",
    "theory197-integration-panel.json", "theory197-publication-panel.json",
)
SCRIPTS = (
    "apoly/theory197_common.py", "apoly/theory197_math.py", "apoly/theory197_campaign.py",
    "apoly/theory197_publication.py", "apoly/theory197_closure.py", "apoly/test_theory197.py",
)
GRAMMAR_MANIFEST = "atlas-deltas/theory197/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory197/atlas/manifest.json"


def shape(value):
    return [len(value)] + (shape(value[0]) if value else []) if isinstance(value, list) else []


def common_reconstruction():
    packet = load("theory197-common-exterior-fiber.json")
    integral = packet["integral_complex"]
    residue = packet["derived_residue_fiber"]
    elliptic = packet["elliptic_cohomology"]
    d_squared = integral["d1"][0][0] * integral["d0"][0][0] + integral["d1"][0][1] * integral["d0"][1][0]
    multiplication = residue["multiplication"]
    checks = {
        "integral_d_squared": d_squared == 0,
        "residue_differential_zero": residue["d0"] == [[0], [0]] and residue["d1"] == [[0, 0]],
        "profile_121": residue["homology_dimensions"] == elliptic["betti_dimensions"] == [1, 2, 1],
        "exterior_squares": multiplication["e1*e1"] == multiplication["e2*e2"] == 0,
        "anticommutation": multiplication["e1*e2"] == "e12" and multiplication["e2*e1"] == "-e12",
        "basis_guard": "basis choice in degree one" in packet["guards"],
        "canonical_withheld": "canonical comparison" in packet["not_claimed"],
    }
    return seal({"schema": "Theory197-closure-common-fiber-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "profile": [1, 2, 1]})


def equivariant_reconstruction():
    packet = load("theory197-small-diagonal-equivariant-chow.json")
    response = load("theory197-blowup-genus-response.json")
    class_sizes = [1, 3, 2]
    permutation = [3, 1, 0]
    square_class = [0, 0, 2]
    symmetric_square = [(permutation[i] ** 2 + permutation[square_class[i]]) // 2 for i in range(3)]
    exceptional = [1, 1, 1]
    blowup = [left + right for left, right in zip(symmetric_square, exceptional, strict=True)]
    irreducibles = {"trivial": [1, 1, 1], "sign": [1, -1, 1], "standard": [2, 0, -1]}
    multiplicities = {
        name: sum(size * x * y for size, x, y in zip(class_sizes, blowup, character, strict=True)) // 6
        for name, character in irreducibles.items()
    }
    invariants = [
        sum(size * value for size, value in zip(class_sizes, character, strict=True)) // 6
        for character in [[1, 1, 1], blowup, blowup, [1, 1, 1]]
    ]
    checks = {
        "ambient_character": symmetric_square == [6, 2, 0] == packet["ambient_NS_character"],
        "blowup_character": blowup == [7, 3, 1] == packet["blowup_codimension_one_character"],
        "multiplicities": multiplicities == {"trivial": 3, "sign": 0, "standard": 2},
        "invariants": invariants == [1, 3, 3, 1] == packet["S3_invariant_profile"],
        "genus_gap": response["theta_curve_genus"] - response["small_diagonal_genus"] == 6,
        "distance": response["hodge_L1_distance"] == 12,
        "non_tate_support": response["non_Tate_support"] == [[1, 2], [2, 1]],
        "full_chow_withheld": not packet["full_Chow_ring_claimed"],
    }
    return seal({"schema": "Theory197-closure-equivariant-chow-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()),
                 "character": blowup, "multiplicities": multiplicities, "invariants": invariants})


def independent_box(dimension):
    vertices = list(itertools.product(range(3), repeat=dimension))
    degree = {}
    for vertex in vertices:
        degree[vertex] = sum(1 for axis in range(dimension) for step in (-1, 1)
                             if 0 <= vertex[axis] + step < 3)
    edges = []
    for vertex in vertices:
        for axis in range(dimension):
            neighbor = list(vertex)
            neighbor[axis] += 1
            neighbor = tuple(neighbor)
            if neighbor in degree:
                edges.append((vertex, neighbor))
    distribution = sorted(Counter(4 - degree[left] - degree[right] for left, right in edges).items())
    return len(vertices), len(edges), [[value, count] for value, count in distribution]


def curvature_reconstruction():
    packet = load("theory197-rdic-curvature-observers.json")
    computed = [independent_box(dimension) for dimension in (1, 2, 3)]
    expected = [(3, 2, [[1, 2]]), (9, 12, [[-3, 4], [-1, 8]]),
                (27, 54, [[-7, 6], [-5, 24], [-3, 24]])]
    product = load("theory197-forman-product-correction.json")
    flow = load("theory197-rdic-forman-flow.json")
    dimension = load("theory197-rdic-real-dimension-probe.json")
    checks = {
        "independent_census": computed == expected,
        "stored_census": [(box["vertices"], box["edges"], box["forman_distribution"]) for box in packet["boxes"]] == expected,
        "nonlazy_flat": all(box["ollivier_nonlazy_distribution"] == [["0", box["edges"]]] for box in packet["boxes"]),
        "lazy_separates": len({json.dumps(box["ollivier_half_lazy_distribution"], sort_keys=True) for box in packet["boxes"]}) == 3,
        "sturm_one_root": all(orbit["CD_three_halves"]["root_count_in_interval"] == 1 for box in packet["boxes"] for orbit in box["bakry_emery_vertex_orbits"]),
        "product_residual": "2 deg_H(h)" in product["fold_residual"],
        "flow_diagnostic": flow["status"].startswith("computational diagnostic"),
        "fractional_cells_withheld": not dimension["intrinsic_fractional_cells_claimed"],
    }
    return seal({"schema": "Theory197-closure-rdic-curvature-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "independent_boxes": computed})


def digits(number, prime):
    out = []
    while number:
        out.append(number % prime)
        number //= prime
    return out or [0]


def weight(number, prime):
    return Fraction(prime, prime * prime - 1) * sum(Fraction(value, prime ** index)
                                                    for index, value in enumerate(digits(number, prime)))


def carries(left, right, prime):
    a, b = digits(left, prime), digits(right, prime)
    carry = 0
    out = []
    for index in range(max(len(a), len(b)) + 1):
        total = (a[index] if index < len(a) else 0) + (b[index] if index < len(b) else 0) + carry
        carry = total // prime
        if carry:
            out.append(index)
    return out


def carry_reconstruction():
    failures = []
    counts = Counter()
    for prime in (2, 3, 5, 7):
        for left in range(65):
            for right in range(65):
                positions = carries(left, right, prime)
                defect = weight(left, prime) + weight(right, prime) - weight(left + right, prime)
                expected = sum(Fraction(1, prime ** position) for position in positions)
                counts[prime] += 1
                if defect != expected:
                    failures.append([prime, left, right, str(defect), str(expected)])
    packet = load("theory197-weighted-carry-defect.json")
    checks = {
        "exhaustive": not failures and sum(counts.values()) == 4 * 65 * 65,
        "source_formula_corrected": "p/(p^2-1)" in packet["weight"],
        "telescoping": packet["proof_telescoping_factor"] == "p/(p^2-1)*(p-p^{-1})=1",
        "zero_locus": packet["zero_locus"] == "carry-free base-p addition",
        "not_primality_oracle": "standalone digit-pattern primality criterion" in load("theory197-wave26-primality-consequence.json")["not_gain"],
    }
    return seal({"schema": "Theory197-closure-weighted-carry-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "pairs_checked": dict(counts),
                 "counterexamples": failures})


def corpus_reconstruction():
    assist = ROOT / "../poly-assist"
    packet_files = sorted((assist / "search-runs/arxiv/wave27-packets").glob("*.json"))
    search_rows = [json.loads(line) for line in (assist / "search-runs/arxiv/wave27-search-runs.jsonl").read_text().splitlines() if line.strip()]
    card_rows = [json.loads(line) for line in (assist / "backlog/arxiv-candidates.jsonl").read_text().splitlines() if line.strip()]
    connection = sqlite3.connect(assist / "indexes/arxiv-corpus.sqlite")
    stored = {name: connection.execute(f"select count(*) from {name}").fetchone()[0]
              for name in ("result_packets", "search_runs", "candidate_cards")}
    unresolved = {
        "packets": connection.execute("select count(*) from result_packets where version_id is null").fetchone()[0],
        "cards": connection.execute("select count(*) from candidate_cards where version_id is null").fetchone()[0],
    }
    unique_subruns = len({row.get("subrun") for row in search_rows})
    connection.close()
    expected = {"result_packets": len(packet_files), "search_runs": len(search_rows), "candidate_cards": len(card_rows)}
    checks = {
        "durable_counts": expected == {"result_packets": 28, "search_runs": 29, "candidate_cards": 36},
        "sqlite_parity": stored == expected,
        "subruns_unique": unique_subruns == len(search_rows),
        "versions_resolved": unresolved == {"packets": 0, "cards": 0},
        "authority_boundary": "corpus-sqlite-is-mathematical-authority" in {
            row["id"] for row in load("theory197-governance-hostiles.json")["controls"]
        },
    }
    return seal({"schema": "Theory197-closure-corpus-index-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "durable": expected,
                 "stored": stored, "unresolved": unresolved})


def coordinate_reconstruction():
    delta = load("theory197-coordinate-delta.json")
    records = delta["records"]
    lines = [json.loads(line) for line in (ROOT / delta["jsonl"]).read_text().splitlines()]
    hashes, provenance = [], []
    for row in records:
        semantic = {key: value for key, value in row.items()
                    if key not in ("schema", "semantic_hash", "typed_value_hash", "raw_value_hash", "shape_hash")}
        hashes.append(
            digest(semantic) == row["semantic_hash"]
            and digest({"coordinate_type": row["coordinate_type"], "axes": row["axes"],
                        "values": row["values"], "normalization": row["normalization"]}) == row["typed_value_hash"]
            and digest(row["values"]) == row["raw_value_hash"]
            and digest({"coordinate_type": row["coordinate_type"], "shape": row["shape"],
                        "symmetry": row["symmetry"]}) == row["shape_hash"]
            and shape(row["values"]) == row["shape"]
        )
        provenance.append(file_digest(row["provenance"]["path"]) == row["provenance"]["source_digest"])
    checks = {
        "new_29": len(records) == delta["new_count"] == 29,
        "target_73": delta["target_count"] == 73,
        "jsonl": lines == records and file_digest(delta["jsonl"]) == delta["jsonl_sha256"],
        "hashes": all(hashes), "semantic_unique": len({row["semantic_hash"] for row in records}) == 29,
        "provenance": all(provenance), "types_16": len({row["coordinate_type"] for row in records}) == 16,
    }
    return seal({"schema": "Theory197-closure-coordinate-registry-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "coordinates": 29, "types": 16})


def search_reconstruction():
    spectrum = load("theory197-coordinate-relation-spectrum.json")
    morphisms = load("theory197-coordinate-morphisms.json")["morphisms"]
    candidates = load("theory197-integrated-candidates.json")["candidates"]
    checks = {
        "handshake": spectrum["Laplacian_trace"] == 2 * spectrum["edges"],
        "zero_multiplicity": spectrum["Laplacian_zero_multiplicity"] == spectrum["components"],
        "morphisms_8": len(morphisms) == 8,
        "candidates_8": len(candidates) == 8,
        "promotions_3": sum("promoted" in row["result"] for row in candidates) == 3,
        "GM_negative": any(row["id"] == "GM-spectral-blindness" and row["result"] == "negative theorem" for row in candidates),
        "zero_auto": load("theory197-integrated-candidates.json")["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory197-closure-coordinate-search-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "spectrum": spectrum})


def source_audit():
    source = load("theory197-source-scope.json")
    external = source["external_local"]
    checks = {
        "source_valid": valid_digest(source),
        "internal_scoped": source["internal"] == ["Theory191--196 current-root evidence"],
        "external_four": len(external) == 4,
        "padic_exists": (ROOT / external["p_adic_fourier"]).exists(),
        "gm_exists": (ROOT / external["gm_switching"]).exists(),
        "source_authorized": source["external_claims_are_source_authorized"],
    }
    return seal({"schema": "Theory197-closure-source-scope-audit-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "scope": source})


def hostile_reconstruction():
    controls = load("theory197-governance-hostiles.json")["controls"]
    candidates = load("theory197-integrated-candidates.json")["candidates"]
    checks = {
        "twelve": len(controls) == 12,
        "all_rejected": all(row["rejected"] for row in controls),
        "integration_clean": all("automatic" not in row["result"] for row in candidates),
        "key_firewalls": {"digit-pattern-proves-primality", "adjacency-spectrum-determines-incidence",
                          "CD-three-halves-creates-half-cells"}.issubset({row["id"] for row in controls}),
    }
    return seal({"schema": "Theory197-closure-hostile-controls-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "controls": controls})


def atlas_grammar_reconstruction():
    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas = fast_materialize(ATLAS_MANIFEST)
    grammar_manifest = load(GRAMMAR_MANIFEST)
    atlas_manifest = load(ATLAS_MANIFEST)
    checks = {
        "grammar_length": len(grammar) == grammar_manifest["target_length"],
        "grammar_digest": digest_value(grammar) == grammar_manifest["target_digest"],
        "atlas_digest": digest_value(atlas) == atlas_manifest["target_semantic_digest"],
        "works_272": sum(row.get("lineage") == "theory197-work" for row in atlas["nodes"]) == 272,
        "coordinates_29": sum(row.get("lineage") == "theory197-coordinate" for row in atlas["nodes"]) == 29,
        "theory_node": any(row["id"] == "t197-theory" for row in atlas["nodes"]),
    }
    return seal({"schema": "Theory197-atlas-grammar-validation-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()),
                 "grammar_target": len(grammar),
                 "atlas_counts": {name: len(atlas[name]) for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}})


def benchmark_reconstruction():
    benchmarks = load("theory197-benchmark-update.json")["benchmarks"]
    successors = load("theory197-roadmap-update.json")["priority"]
    checks = {
        "eight_benchmarks": len(benchmarks) == 8,
        "six_successors": len(successors) == 6,
        "classic_hodge_open": next(row for row in benchmarks if row["line"] == "classic-Hodge")["status"].endswith("conjecture open"),
        "prime_no_algorithm": next(row for row in benchmarks if row["line"] == "prime-Wave26")["status"].endswith("no new algorithm"),
        "nilspace_priority": successors[0]["front"] == "cubical completion to nilspace",
    }
    return seal({"schema": "Theory197-closure-benchmark-residuals-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()),
                 "benchmarks": benchmarks, "successors": successors})


def proof_preflight():
    proof = load("theory197-proof-ledger.json")
    claims = proof["claims"]
    receipts = [ROOT / row["evidence"] for row in claims]
    panels = [load(name) for name in PANELS]
    checks = {
        "claims_272": len(claims) == 272 and [row["work"] for row in claims] == list(range(17089, 17361)),
        "receipts_exist": all(path.exists() for path in receipts[:256]),
        "future_receipts_reserved": all(str(path).endswith(".json") for path in receipts[256:]),
        "panels_eight": len(panels) == 8 and all(panel["failures"] == 0 for panel in panels),
        "panel_digests": all(valid_digest(panel) for panel in panels),
        "scripts": all((ROOT / path).exists() for path in SCRIPTS),
        "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panels),
    }
    return seal({"schema": "Theory197-closure-proof-ledger-preflight-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()), "claims": len(claims)})


def commit_order_reconstruction(require_commits):
    output = subprocess.run(
        ["git", "log", "--format=%s", "--max-count=400"], cwd=ROOT,
        check=True, text=True, capture_output=True,
    ).stdout.splitlines()
    work_numbers = [int(match.group(1)) for line in output if (match := re.fullmatch(r"Work (\d+)", line))]
    present = {number for number in work_numbers if 17089 <= number <= 17344}
    closure_present = {number for number in work_numbers if 17345 <= number <= 17360}
    checks = {
        "preclosure_unique": len(present) == 256 if require_commits else len(present) in (0, 256),
        "preclosure_contiguous": present == set(range(17089, 17345)) if require_commits else (not present or present == set(range(17089, 17345))),
        "closure_reserved": not closure_present if require_commits else (
            not closure_present or closure_present == set(range(17345, 17361))
        ),
    }
    return seal({"schema": "Theory197-closure-commit-order-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()),
                 "preclosure_present": len(present), "reserved_suffix": [17345, 17360]})


def worktree_reconstruction(require_clean):
    status = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, check=True,
                            text=True, capture_output=True).stdout.splitlines()
    checks = {"clean_before_generation": not status if require_clean else True,
              "no_unrelated_changes": not status if require_clean else True}
    return seal({"schema": "Theory197-closure-worktree-v1", "checks": checks,
                 "failures": sum(not value for value in checks.values()),
                 "status_before_generation": status if not require_clean else []})


def build(write=False):
    common = common_reconstruction()
    equivariant = equivariant_reconstruction()
    curvature = curvature_reconstruction()
    carry = carry_reconstruction()
    corpus = corpus_reconstruction()
    coordinates = coordinate_reconstruction()
    search = search_reconstruction()
    source = source_audit()
    hostiles = hostile_reconstruction()
    atlas_grammar = atlas_grammar_reconstruction()
    benchmarks = benchmark_reconstruction()
    proof = proof_preflight()
    order = commit_order_reconstruction(require_commits=write)
    worktree = worktree_reconstruction(require_clean=write)
    independent_checks = {
        "common": common["failures"] == 0, "equivariant": equivariant["failures"] == 0,
        "curvature": curvature["failures"] == 0, "carry": carry["failures"] == 0,
        "corpus": corpus["failures"] == 0, "coordinates": coordinates["failures"] == 0,
        "search": search["failures"] == 0, "atlas_grammar": atlas_grammar["failures"] == 0,
    }
    independent = seal({
        "schema": "Theory197-independent-reconstruction-v1", "checks": independent_checks,
        "failures": sum(not value for value in independent_checks.values()),
        "method": "independent finite calculations plus canonical-manifest reconstruction",
    })
    theorem_checks = {
        "all_clients": independent["failures"] == 0,
        "authority": source["failures"] == 0 and hostiles["failures"] == 0,
        "publication": atlas_grammar["failures"] == 0,
        "proof": proof["failures"] == 0,
        "commit_order": order["failures"] == 0,
        "worktree": worktree["failures"] == 0,
        "benchmarks": benchmarks["failures"] == 0,
    }
    theorem = seal({
        "schema": "Theory197-closure-integrated-theorem-v1", "checks": theorem_checks,
        "failures": sum(not value for value in theorem_checks.values()),
        "statement": "Three demanded adapters are exact under guards; four observer families and two hostiles refine the atlas without collapsing carriers.",
        "not_claimed": load("theory197-integrated-theorem.json")["not_claimed"],
    })
    values = {
        "independent": independent, "common": common, "equivariant": equivariant,
        "curvature": curvature, "carry": carry, "corpus": corpus, "coordinates": coordinates,
        "search": search, "source": source, "hostiles": hostiles, "atlas_grammar": atlas_grammar,
        "benchmarks": benchmarks, "proof": proof, "order": order, "worktree": worktree,
        "theorem": theorem,
    }
    checks = {
        "sixteen_records": len(values) == 16,
        "all_records_green": all(value["failures"] == 0 for value in values.values()),
        "claims_272": load("theory197-proof-ledger.json")["claims"][-1]["claim"] == "197.272",
        "nine_phases": len(load("theory197-phase-plan.json")["phases"]) == 9,
        "zero_replays": load("theory197-campaign-contract.json")["historical_work_replays"] == 0,
        "zero_auto": not load("theory197-campaign-contract.json")["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory197-actual-closure-panel-v1", "claim_range": [257, 272],
        "work_range": [17345, 17360],
        "records": {name: {"path": path, "digest": values[key]["digest"]} for path, key in OUTPUTS.items() for name in [key]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for path, key in OUTPUTS.items():
            write_json(ROOT / path, values[key])
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=257, phase="independent-closure", panel_path=PANEL, panel=panel)
    return panel, values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, _values = build(args.write)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
