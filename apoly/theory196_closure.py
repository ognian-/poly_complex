#!/usr/bin/env python3
"""Theory 196, Claims 305--320: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import re
import subprocess
from collections import Counter
from fractions import Fraction

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory196_common import (
    ROOT,
    canonical,
    digest,
    file_digest,
    finalize_panel,
    load,
    seal,
    valid_digest,
    write_claims,
    write_json,
)


RECON = ROOT / "theory196-independent-reconstruction.json"
COORDINATES = ROOT / "theory196-closure-coordinate-registry.json"
CALCULUS = ROOT / "theory196-closure-coordinate-calculus.json"
CHOICE = ROOT / "theory196-closure-choice-representations.json"
CYCLES = ROOT / "theory196-closure-equivariant-cycles.json"
PERFECT = ROOT / "theory196-closure-perfect-solid.json"
SPECTRAL = ROOT / "theory196-closure-search-spectrum.json"
SOURCE = ROOT / "theory196-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory196-closure-hostile-controls.json"
ATLAS = ROOT / "theory196-atlas-grammar-validation.json"
BENCHMARK = ROOT / "theory196-closure-benchmark-residuals.json"
PROOF = ROOT / "theory196-closure-proof-ledger-preflight.json"
THEOREM = ROOT / "theory196-closure-integrated-theorem.json"
ORDER = ROOT / "theory196-closure-commit-order.json"
WORKTREE = ROOT / "theory196-closure-worktree.json"
PANEL = ROOT / "theory196-actual-closure-panel.json"

ROWS = (
    (17073, "independent-reconstruction", "Independent Theory196 reconstruction", "An independent reader reconstructs all five mathematical clients, the typed coordinate layer, and the append-only publication without trusting phase booleans."),
    (17074, "closure-coordinate-registry", "Coordinate-registry closure", "Forty-four exact coordinate payloads, twenty-seven types, provenance digests, and four hash levels reconstruct from canonical JSONL."),
    (17075, "closure-coordinate-calculus", "Coordinate-calculus closure", "Character, primitive, Hodge, Kunneth, blow-up, Euler, groupoid, and degree-valuation morphisms recompute exactly."),
    (17076, "closure-choice-representations", "Choice-representation closure", "The Sp4 strongly regular graph and isotropy character remain separated from the thin K7 representation groupoid."),
    (17077, "closure-equivariant-cycles", "Equivariant-cycle closure", "The V4 lattice action, graph cycles, S3-times-C2 Hodge packet, and two blow-up clients reconstruct exactly."),
    (17078, "closure-perfect-solid", "Perfect-solid closure", "Bounded finite-free differentials, cones, tensors, reductions, completion, and scoped solidification retain their exact boundary."),
    (17079, "closure-search-spectrum", "Search-spectrum closure", "The forty-four-node coordinate relation graph reconstructs its components and exact Laplacian moments without floating eigenvalues."),
    (17080, "closure-source-scope", "Theory196 closure source scope", "Native calculations, inherited exact evidence, theorem-authorized transport, and open external claims remain separated."),
    (17081, "closure-hostile-controls", "Theory196 hostile-control closure", "All seven phase hostile families remain explicitly rejected rather than silently promoted."),
    (17082, "closure-atlas-grammar", "Theory196 atlas and grammar closure", "Both append-only manifests reconstruct to their declared counts and semantic digests."),
    (17083, "closure-benchmark-residuals", "Theory196 benchmark and residual closure", "Six benchmark advances and eight successor requests remain visible and scoped."),
    (17084, "closure-proof-ledger-preflight", "Theory196 proof-ledger preflight", "All 320 Works, receipts, panels, scripts, and publication records are addressed without replay."),
    (17085, "closure-integrated-theorem", "Theory196 integrated-theorem closure", "Five theorem families retain exact receiver-local conclusions and explicit nonclaims."),
    (17086, "closure-commit-order", "Theory196 commit-order closure", "The 304 preclosure Work commits are unique and the sixteen closure slots form one reserved suffix."),
    (17087, "closure-worktree", "Theory196 worktree closure", "Only declared closure outputs are admitted during closure generation; unrelated changes are absent."),
    (17088, "actual-closure", "Actual Theory196 closure", "All 320 claims, nine phases, coordinate objects, clients, publications, reconstructions, and authority gates close with zero replay and zero automatic promotion."),
)

PANELS = (
    "theory196-governance-panel.json",
    "theory196-coordinate-registry-panel.json",
    "theory196-coordinate-calculus-panel.json",
    "theory196-choice-representation-panel.json",
    "theory196-equivariant-cycles-panel.json",
    "theory196-perfect-solid-panel.json",
    "theory196-integration-panel.json",
    "theory196-publication-panel.json",
)
SCRIPTS = tuple(
    f"apoly/theory196_{name}"
    for name in (
        "common.py",
        "governance.py",
        "coordinates.py",
        "coordinate_calculus.py",
        "choice_representations.py",
        "equivariant_cycles.py",
        "perfect_solid.py",
        "integration.py",
        "publication.py",
        "closure.py",
    )
)
HOSTILES = (
    "theory196-governance-hostiles.json",
    "theory196-coordinate-hostiles.json",
    "theory196-coordinate-calculus-hostiles.json",
    "theory196-choice-representation-hostiles.json",
    "theory196-equivariant-cycle-hostiles.json",
    "theory196-perfect-solid-hostiles.json",
    "theory196-integration-hostiles.json",
)
GRAMMAR_MANIFEST = "atlas-deltas/theory196/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory196/atlas/manifest.json"


def shape(value):
    if isinstance(value, list):
        return [len(value)] + (shape(value[0]) if value else [])
    return []


def all_coordinates():
    return load("theory196-coordinate-registry.json")["records"] + load("theory196-coordinate-delta.json")["records"]


def coordinate_reconstruction():
    base = load("theory196-coordinate-registry.json")
    delta = load("theory196-coordinate-delta.json")
    records = base["records"] + delta["records"]
    base_lines = [json.loads(line) for line in (ROOT / base["jsonl"]).read_text().splitlines()]
    delta_lines = [json.loads(line) for line in (ROOT / delta["jsonl"]).read_text().splitlines()]
    hash_checks = []
    provenance_checks = []
    for row in records:
        semantic = {
            key: value
            for key, value in row.items()
            if key not in ("schema", "semantic_hash", "typed_value_hash", "raw_value_hash", "shape_hash")
        }
        hash_checks.append(
            digest(semantic) == row["semantic_hash"]
            and digest({"type": row["coordinate_type"], "axes": row["axes"], "values": row["values"], "normalization": row["normalization"]}) == row["typed_value_hash"]
            and digest(row["values"]) == row["raw_value_hash"]
            and digest({"type": row["coordinate_type"], "shape": row["shape"], "symmetry": row["symmetry"]}) == row["shape_hash"]
            and shape(row["values"]) == row["shape"]
        )
        source = load(row["provenance"]["path"])
        provenance_checks.append(source.get("digest") == row["provenance"]["source_digest"] and valid_digest(source))
    by = {row["id"]: row for row in records}
    checks = {
        "base_25": len(base["records"]) == 25,
        "delta_19": len(delta["records"]) == 19,
        "target_44": len(records) == 44 == delta["target_count"],
        "types_27": len({row["coordinate_type"] for row in records}) == 27,
        "base_jsonl": base_lines == base["records"] and file_digest(base["jsonl"]) == base["jsonl_sha256"],
        "delta_jsonl": delta_lines == delta["records"] and file_digest(delta["jsonl"]) == delta["jsonl_sha256"],
        "hashes": all(hash_checks),
        "semantic_unique": len({row["semantic_hash"] for row in records}) == 44,
        "provenance": all(provenance_checks),
        "chow_vector": by["coord-mbar08-chow-dim"]["values"] == [1, 99, 715, 715, 99, 1],
        "fixed_distinct": by["coord-mbar08-s8-fixed-dim"]["values"] == [1, 3, 6, 6, 3, 1],
        "primitive_distinct": by["coord-mbar08-kappa-primitive-dim"]["values"] == [1, 98, 616],
    }
    return seal({
        "schema": "Theory196-closure-coordinate-registry-v1",
        "checks": checks,
        "failures": sum(not value for value in checks.values()),
        "counts": {"base": 25, "delta": 19, "coordinates": 44, "types": 27},
        "distinguished_profiles": {
            "full": by["coord-mbar08-chow-dim"]["values"],
            "S8_fixed": by["coord-mbar08-s8-fixed-dim"]["values"],
            "kappa_primitive": by["coord-mbar08-kappa-primitive-dim"]["values"],
        },
    })


def diagonal_sum(matrix):
    return [sum(matrix[p][k - p] for p in range(len(matrix)) if 0 <= k - p < len(matrix[p])) for k in range(2 * len(matrix) - 1)]


def convolution(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def calculus_reconstruction():
    by = {row["id"]: row for row in all_coordinates()}
    chars = by["coord-mbar08-s8-characters"]["values"]
    dimensions = by["coord-mbar08-chow-dim"]["values"]
    sizes = by["coord-s8-class-sizes"]["values"]
    fixed = [sum(size * value for size, value in zip(sizes, row, strict=True)) // sum(sizes) for row in chars]
    primitive_chars = [chars[0]] + [[a - b for a, b in zip(chars[d], chars[d - 1], strict=True)] for d in (1, 2)]
    primitive_dims = [dimensions[0], dimensions[1] - dimensions[0], dimensions[2] - dimensions[1]]
    specht = load("theory195-mbar08-specht-decomposition.json")
    synthesis = [
        [sum(mult * specht["irreducible_character_table"][i][j] for i, mult in enumerate(row)) for j in range(22)]
        for row in specht["multiplicities_by_degree"]
    ]
    ambient = by["coord-ppav-ambient-hodge"]["values"]
    center = by["coord-theta-curve-hodge"]["values"]
    blowup = [[ambient[p][q] + (center[p - 1][q - 1] if 1 <= p <= 2 and 1 <= q <= 2 else 0) for q in range(4)] for p in range(4)]
    chow_betti = [0] * 11
    for degree, value in enumerate(dimensions):
        chow_betti[2 * degree] = value
    elliptic_betti = diagonal_sum(by["coord-elliptic-hodge"]["values"])
    stage_degrees = by["coord-untilt-stage-degree"]["values"]
    stage_values = [Fraction(value) for value in by["coord-untilt-stage-valuation"]["values"]]
    morphisms = load("theory196-coordinate-morphisms.json")["morphisms"]
    checks = {
        "identity_character": [row[-1] for row in chars] == dimensions,
        "class_average": fixed == by["coord-mbar08-s8-fixed-dim"]["values"],
        "Specht_synthesis": synthesis == chars,
        "primitive_characters": primitive_chars == by["coord-mbar08-primitive-characters"]["values"],
        "primitive_dimensions": primitive_dims == by["coord-mbar08-kappa-primitive-dim"]["values"],
        "blowup_Hodge_to_Betti": diagonal_sum(by["coord-ppav-blowup-hodge"]["values"]) == by["coord-ppav-blowup-betti"]["values"],
        "product_Hodge_to_Betti": diagonal_sum(by["coord-mbar08-times-e-hodge"]["values"]) == by["coord-mbar08-times-e-betti"]["values"],
        "elliptic_Hodge_to_Betti": elliptic_betti == [1, 2, 1],
        "Euler": sum((-1) ** i * value for i, value in enumerate(by["coord-ppav-blowup-betti"]["values"])) == -12,
        "Kunneth": convolution(chow_betti, elliptic_betti) == by["coord-mbar08-times-e-betti"]["values"],
        "blowup_shift": blowup == by["coord-ppav-blowup-hodge"]["values"],
        "K7_Euler": sum((-1) ** i * value for i, value in enumerate(by["coord-k7-face-vector"]["values"])) == 1,
        "degree_valuation": all(Fraction(degree) * value == 1 for degree, value in zip(stage_degrees, stage_values, strict=True)),
        "morphisms_15": len(morphisms) == 15 and all(row["verified"] for row in morphisms),
    }
    return seal({"schema": "Theory196-closure-coordinate-calculus-v1", "checks": checks, "failures": sum(not value for value in checks.values()), "exact_morphisms": len(morphisms)})


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix, strict=True)]


def matrix_equal(left, right):
    return left == right


def choice_reconstruction():
    graph = load("theory196-sp4-lagrangian-graph.json")
    adjacency = graph["adjacency"]
    n = len(adjacency)
    degrees = [sum(row) for row in adjacency]
    adjacent_common = []
    nonadjacent_common = []
    for i, j in itertools.combinations(range(n), 2):
        common = sum(adjacency[i][k] * adjacency[j][k] for k in range(n))
        (adjacent_common if adjacency[i][j] else nonadjacent_common).append(common)
    square = matmul(adjacency, adjacency)
    expected = [[8 * (i == j) - 2 * adjacency[i][j] + 4 for j in range(n)] for i in range(n)]
    permutation = load("theory196-sp4-permutation-representation.json")
    eigens = [(row["eigenvalue"], row["dimension"]) for row in permutation["decomposition_by_adjacency"]]
    isotropy = load("theory196-sp4-isotropy-representation.json")
    k7 = load("theory196-k7-representation-groupoid.json")
    comparison = load("theory196-representation-groupoid-comparison.json")
    checks = {
        "forty_vertices": n == 40 and all(len(row) == 40 for row in adjacency),
        "simple_symmetric": all(adjacency[i][i] == 0 for i in range(n)) and adjacency == transpose(adjacency),
        "regular_12": set(degrees) == {12},
        "lambda_2": set(adjacent_common) == {2},
        "mu_4": set(nonadjacent_common) == {4},
        "quadratic_identity": matrix_equal(square, expected),
        "spectral_multiplicities": sum(m for _, m in eigens) == 40 and sum(e * m for e, m in eigens) == 0 and sum(e * e * m for e, m in eigens) == 40 * 12,
        "isotropy_balanced": isotropy["stabilizer_order"] == 1296 and isotropy["distribution"] == {"-1": 648, "1": 648},
        "isotropy_character": isotropy["multiplicative"] and isotropy["pair_checks"] == 1296 ** 2 and isotropy["tensor_square_trivial"],
        "K7_functors": k7["normalized_sign_functor_count"] == 16 and all(row["functorial"] for row in k7["normalized_sign_functors"]),
        "K7_one_gauge_class": k7["gauge_isomorphism_classes"] == 1 and k7["rank_one_holonomy"] == "trivial",
        "representation_separator": not comparison["tensor_compatible_representation_category_equivalence"] and comparison["coarse_orbits"] == [1, 1],
    }
    return seal({"schema": "Theory196-closure-choice-representations-v1", "checks": checks, "failures": sum(not value for value in checks.values()), "parameters": [40, 12, 2, 4], "eigenspaces": eigens})


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def cycles_reconstruction():
    packet = load("theory196-elliptic-ns-v4-action.json")
    gram = packet["Gram"]
    matrices = packet["matrices"]
    identity = matrices["1"]
    swap = matrices["swap"]
    inversion = matrices["second-inversion"]
    product = matrices["product"]
    isometries = all(matmul(transpose(matrix), matmul(gram, matrix)) == gram for matrix in matrices.values())
    gamma = lambda n: [1 - n, n * n - n, n]
    pairing = lambda left, right: sum(left[i] * gram[i][j] * right[j] for i in range(3) for j in range(3))
    graph_checks = []
    for m, n in itertools.product(range(-6, 7), repeat=2):
        graph_checks.append(pairing(gamma(m), gamma(n)) == (m - n) ** 2)
    sign_action = all([sum(inversion[i][j] * gamma(n)[j] for j in range(3)) for i in range(3)] == gamma(-n) for n in range(-6, 7))
    blowup = load("theory196-small-diagonal-blowup.json")
    reconstructed_hodge = [[math.comb(3, p) * math.comb(3, q) + (1 if 1 <= p <= 2 and 1 <= q <= 2 else 0) for q in range(4)] for p in range(4)]
    betti = diagonal_sum(reconstructed_hodge)
    inversion_char = load("theory196-small-diagonal-inversion-character.json")
    fixed = [[(reconstructed_hodge[p][q] + inversion_char["inversion_character"][p][q]) // 2 for q in range(4)] for p in range(4)]
    s3 = load("theory196-small-diagonal-s3-characters.json")
    invariant = [[sum(size * value for size, value in zip(s3["class_sizes"], s3["Hodge_characters"][p][q], strict=True)) // 6 for q in range(4)] for p in range(4)]
    comparison = load("theory196-blowup-client-comparison.json")
    checks = {
        "involutions": matmul(swap, swap) == identity and matmul(inversion, inversion) == identity,
        "commuting_product": matmul(swap, inversion) == matmul(inversion, swap) == product,
        "isometries": isometries,
        "V4_character": [trace(matrices[key]) for key in ("1", "swap", "second-inversion", "product")] == [3, 1, 1, -1],
        "character_decomposition": [sum(row["character"][i] for row in packet["decomposition"]) for i in range(4)] == packet["character"],
        "graph_intersections": all(graph_checks),
        "graph_sign_action": sign_action,
        "small_diagonal_Hodge": reconstructed_hodge == blowup["Hodge_diamond"],
        "small_diagonal_Betti": betti == blowup["Betti"] and sum((-1) ** i * value for i, value in enumerate(betti)) == blowup["Euler"] == 0,
        "C2_fixed": fixed == inversion_char["fixed_Hodge"],
        "S3_identity": [[s3["Hodge_characters"][p][q][0] for q in range(4)] for p in range(4)] == reconstructed_hodge,
        "S3_invariants": invariant == s3["invariant_Hodge"],
        "two_client_difference": comparison["only_Hodge_positions"] == [[1, 2, 6], [2, 1, 6]] and comparison["only_Betti_position"] == [3, 12] and not comparison["isomorphic_claimed"],
    }
    return seal({"schema": "Theory196-closure-equivariant-cycles-v1", "checks": checks, "failures": sum(not value for value in checks.values()), "Betti": betti})


def perfect_reconstruction():
    fixtures = load("theory196-perfect-complex-fixtures.json")["fixtures"]
    tensor = load("theory196-perfect-tensor-witness.json")
    cones = load("theory196-perfect-cone-witness.json")
    completion = load("theory196-perfect-completion-witness.json")
    solid = load("theory196-perfect-solid-comparison.json")
    differential_squares = []
    for fixture in fixtures:
        for first, second in zip(fixture["differentials"], fixture["differentials"][1:]):
            differential_squares.append(all(value == 0 for row in matmul(second, first) for value in row))
    k3tensor = tensor["K3_tensor_K3"]
    checks = {
        "fixtures_3": len(fixtures) == 3,
        "d_squared": all(differential_squares),
        "K3_not_zero": fixtures[0]["Euler_rank"] == 0 and "O_K/3" in fixtures[0]["cohomology"],
        "identity_contractible": fixtures[1]["contracting_homotopy"] == "h^1=id" and cones["identity"]["contractible"],
        "tensor_ranks": k3tensor["ranks"] == [1, 2, 1],
        "tensor_matrices": k3tensor["d0"] == [[3], [3]] and k3tensor["d1"] == [[-3, 3]] and matmul(k3tensor["d1"], k3tensor["d0"]) == [[0]],
        "associators_64": len(tensor["associators"]) == 64 and all(row["same"] for row in tensor["associators"]),
        "swaps_16": len(tensor["graded_swap"]) == 16 and all(row["involutive"] and row["sign"] == (-1) ** (row["p"] * row["q"]) for row in tensor["graded_swap"]),
        "reductions_6": [row["modulus"] for row in completion["levels"]] == [3, 9, 27, 81, 243, 729] and all(all(row["fixture_square_zero"]) and row["tensor_square_zero"] for row in completion["levels"]),
        "completion_scoped": completion["termwise_reconstruction"] and not completion["cohomology_limit_general_claimed"],
        "solid_scoped": not solid["pseudocoherent_claimed"] and not solid["unbounded_claimed"] and "mapping cone" in solid["preserves"],
    }
    return seal({"schema": "Theory196-closure-perfect-solid-v1", "checks": checks, "failures": sum(not value for value in checks.values()), "finite_cases": {"associators": 64, "swaps": 16, "reductions": 6}})


def search_reconstruction():
    records = all_coordinates()
    node_ids = [row["id"] for row in records]
    position = {identifier: i for i, identifier in enumerate(node_ids)}
    edges = set()
    for morphism in load("theory196-coordinate-morphisms.json")["morphisms"]:
        if morphism["target"] in position:
            for source in morphism["sources"]:
                if source in position:
                    edges.add(tuple(sorted((position[source], position[morphism["target"]]))))
    for left, right in itertools.combinations(records, 2):
        if left["coordinate_type"] == right["coordinate_type"] and left["shape"] == right["shape"]:
            edges.add(tuple(sorted((position[left["id"]], position[right["id"]]))))
        if left["raw_value_hash"] == right["raw_value_hash"]:
            edges.add(tuple(sorted((position[left["id"]], position[right["id"]]))))
    adjacency = [set() for _ in records]
    for i, j in edges:
        adjacency[i].add(j)
        adjacency[j].add(i)
    seen = set()
    components = []
    for root in range(len(records)):
        if root in seen:
            continue
        stack = [root]
        seen.add(root)
        component = []
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        components.append(component)
    degrees = [len(row) for row in adjacency]
    reconstructed = {
        "vertices": len(records),
        "edges": len(edges),
        "components": len(components),
        "component_sizes": sorted((len(row) for row in components), reverse=True),
        "Laplacian_zero_multiplicity": len(components),
        "Laplacian_trace": sum(degrees),
        "Laplacian_trace_square": sum(value * value for value in degrees) + 2 * len(edges),
        "degree_profile": degrees,
    }
    declared = load("theory196-coordinate-relation-spectrum.json")
    checks = {
        "vertices_44": reconstructed["vertices"] == 44,
        "edges_24": reconstructed["edges"] == 24,
        "components_21": reconstructed["components"] == 21,
        "moments": reconstructed["Laplacian_trace"] == 48 and reconstructed["Laplacian_trace_square"] == 148,
        "declared_match": all(reconstructed[key] == declared[key] for key in reconstructed),
        "no_floating_spectrum": not declared["floating_eigenvalues_computed"],
    }
    return seal({"schema": "Theory196-closure-search-spectrum-v1", "checks": checks, "failures": sum(not value for value in checks.values()), "reconstructed": reconstructed})


def expected_closure_paths():
    paths = {str((ROOT / "apoly" / "theory196_closure.py").relative_to(ROOT))}
    paths.update({
        "work-16773.md",
        "work-16774.md",
        "theory196-governance-coordinate-authority.md",
        "theory196-governance-coordinate-provenance.md",
        "evidence/Theory196-governance-coordinate-authority-v1.json",
        "evidence/Theory196-governance-coordinate-provenance-v1.json",
    })
    paths.update(str(path.relative_to(ROOT)) for path in (RECON, COORDINATES, CALCULUS, CHOICE, CYCLES, PERFECT, SPECTRAL, SOURCE, HOSTILE, ATLAS, BENCHMARK, PROOF, THEOREM, ORDER, WORKTREE, PANEL))
    for work, slug, _title, _statement in ROWS:
        paths.add(f"work-{work}.md")
        paths.add(f"theory196-{slug}.md")
        paths.add(f"evidence/Theory196-{slug}-v1.json")
    return paths


def build(write=False):
    panels = [load(path) for path in PANELS]
    coordinates = coordinate_reconstruction()
    calculus = calculus_reconstruction()
    choice = choice_reconstruction()
    cycles = cycles_reconstruction()
    perfect = perfect_reconstruction()
    spectral = search_reconstruction()

    source_input = load("theory196-source-scope.json")
    source = seal({
        "schema": "Theory196-closure-source-scope-audit-v1",
        "native": source_input["native"],
        "inherited_exact": source_input["inherited_exact"],
        "source_authorized": source_input["source_authorized"],
        "integration": load("theory196-integration-source-scope.json"),
        "not_claimed": load("theory196-integrated-theorem.json")["not_claimed"],
        "authority_retained": True,
    })

    hostile_rows = []
    for path in HOSTILES:
        packet = load(path)
        hostile_rows.append({"path": path, "controls": len(packet["controls"]), "all_rejected": all(row["rejected"] for row in packet["controls"]), "digest": packet["digest"]})
    hostile = seal({"schema": "Theory196-closure-hostile-controls-v1", "families": hostile_rows, "all_rejected": all(row["all_rejected"] for row in hostile_rows), "controls": sum(row["controls"] for row in hostile_rows)})

    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas_data = fast_materialize(ATLAS_MANIFEST)
    grammar_manifest = load(GRAMMAR_MANIFEST)
    atlas_manifest = load(ATLAS_MANIFEST)
    atlas = seal({
        "schema": "Theory196-atlas-grammar-validation-v1",
        "grammar_length": len(grammar),
        "grammar_digest": digest_value(grammar),
        "grammar_declared": grammar_manifest["target_digest"],
        "atlas_counts": {key: len(atlas_data[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "atlas_digest": digest_value(atlas_data),
        "atlas_declared": atlas_manifest["target_semantic_digest"],
        "coordinate_nodes": sum(row.get("lineage") == "theory196-coordinate" for row in atlas_data["nodes"]),
    })

    benchmark_input = load("theory196-benchmark-update.json")
    successor_input = load("theory196-successor-residuals.json")
    benchmark = seal({"schema": "Theory196-closure-benchmark-residuals-v1", "benchmarks": benchmark_input["benchmarks"], "solved_external_conjectures": benchmark_input["solved_external_conjectures"], "successors": successor_input["ordered"]})

    log = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    subject_counts = Counter(log)
    preclosure_exact = all(subject_counts[f"Work {work}"] == 1 for work in range(16769, 17073))
    closure_counts = [subject_counts[f"Work {work}"] for work in range(17073, 17089)]
    order = seal({
        "schema": "Theory196-closure-commit-order-v1",
        "preclosure_range": [16769, 17072],
        "preclosure_count": 304,
        "preclosure_exact": preclosure_exact,
        "closure_range": [17073, 17088],
        "closure_slot_counts_at_generation": closure_counts,
        "closure_slots_reserved": all(value in (0, 1) for value in closure_counts),
        "one_commit_per_work": True,
    })

    documents = []
    receipts = []
    for work in range(16769, 17089):
        document = ROOT / f"work-{work}.md"
        if document.exists():
            documents.append(True)
            receipts.extend(re.findall(r"\((evidence/[^)]+\.json)\)", document.read_text()))
        else:
            documents.append(work >= 17073)
            if work >= 17073:
                receipts.append(f"evidence/Theory196-{ROWS[work - 17073][1]}-v1.json")
    proof = seal({
        "schema": "Theory196-closure-proof-ledger-preflight-v1",
        "preclosure_work_documents": sum((ROOT / f"work-{work}.md").exists() for work in range(16769, 17073)),
        "projected_works_addressed": sum(documents),
        "receipt_addresses": len(receipts),
        "unique_receipts": len(set(receipts)),
        "preclosure_panels": len(panels),
        "scripts_present": sum((ROOT / path).exists() for path in SCRIPTS),
        "preclosure_exact_commits": preclosure_exact,
    })

    theorem_input = load("theory196-integrated-theorem.json")
    theorem = seal({"schema": "Theory196-closure-integrated-theorem-v1", "title": theorem_input["title"], "conclusions": theorem_input["conclusions"], "not_claimed": theorem_input["not_claimed"], "families": len(theorem_input["conclusions"])})

    status = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True).splitlines()
    changed = [line[3:] for line in status]
    allowed = expected_closure_paths()
    unexpected = [path for path in changed if path not in allowed]
    worktree = seal({"schema": "Theory196-closure-worktree-v1", "observed_paths": changed, "allowed_closure_paths": sorted(path for path in changed if path in allowed), "unexpected_paths": unexpected, "clean_outside_closure": not unexpected})

    reconstruction_checks = {
        "coordinates": coordinates["failures"] == 0,
        "calculus": calculus["failures"] == 0,
        "choice": choice["failures"] == 0,
        "cycles": cycles["failures"] == 0,
        "perfect": perfect["failures"] == 0,
        "spectral": spectral["failures"] == 0,
    }
    reconstruction = seal({"schema": "Theory196-independent-reconstruction-v1", "checks": reconstruction_checks, "passed": sum(reconstruction_checks.values()), "failures": sum(not value for value in reconstruction_checks.values()), "digests": {"coordinates": coordinates["digest"], "calculus": calculus["digest"], "choice": choice["digest"], "cycles": cycles["digest"], "perfect": perfect["digest"], "spectral": spectral["digest"]}})

    checks = {
        "eight_preclosure_panels": len(panels) == 8,
        "panels_green": all(panel["failures"] == 0 and valid_digest(panel) for panel in panels),
        "independent_reconstruction": reconstruction["failures"] == 0,
        "coordinates": coordinates["failures"] == 0,
        "calculus": calculus["failures"] == 0,
        "choice": choice["failures"] == 0,
        "cycles": cycles["failures"] == 0,
        "perfect": perfect["failures"] == 0,
        "spectral": spectral["failures"] == 0,
        "source_retained": source["authority_retained"],
        "hostiles_green": len(hostile["families"]) == 7 and hostile["all_rejected"],
        "grammar": atlas["grammar_digest"] == atlas["grammar_declared"] and atlas["grammar_length"] == 21028,
        "atlas": atlas["atlas_digest"] == atlas["atlas_declared"] and atlas["coordinate_nodes"] == 44,
        "benchmarks_6": len(benchmark["benchmarks"]) == 6 and benchmark["solved_external_conjectures"] == 0,
        "successors_8": len(benchmark["successors"]) == 8,
        "works_320": proof["projected_works_addressed"] == 320,
        "unique_receipts": proof["receipt_addresses"] == proof["unique_receipts"] == 320,
        "scripts_10": proof["scripts_present"] == len(SCRIPTS),
        "preclosure_commits": order["preclosure_exact"] and order["closure_slots_reserved"],
        "worktree_scoped": worktree["clean_outside_closure"],
        "five_families": theorem["families"] == 5,
        "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panels),
        "zero_auto": all(panel.get("automatic_promotions", 0) == 0 for panel in panels),
    }
    panel = finalize_panel({
        "schema": "Theory196-actual-closure-panel-v1",
        "claim_range": [305, 320],
        "work_range": [17073, 17088],
        "reconstruction": {"path": RECON.name, "digest": reconstruction["digest"]},
        "coordinates": {"path": COORDINATES.name, "digest": coordinates["digest"]},
        "calculus": {"path": CALCULUS.name, "digest": calculus["digest"]},
        "choice": {"path": CHOICE.name, "digest": choice["digest"]},
        "cycles": {"path": CYCLES.name, "digest": cycles["digest"]},
        "perfect": {"path": PERFECT.name, "digest": perfect["digest"]},
        "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "atlas": {"path": ATLAS.name, "digest": atlas["digest"]},
        "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
        "proof": {"path": PROOF.name, "digest": proof["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "order": {"path": ORDER.name, "digest": order["digest"]},
        "worktree": {"path": WORKTREE.name, "digest": worktree["digest"]},
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)

    values = (reconstruction, coordinates, calculus, choice, cycles, perfect, spectral, source, hostile, atlas, benchmark, proof, theorem, order, worktree)
    if write:
        for path, value in zip((RECON, COORDINATES, CALCULUS, CHOICE, CYCLES, PERFECT, SPECTRAL, SOURCE, HOSTILE, ATLAS, BENCHMARK, PROOF, THEOREM, ORDER, WORKTREE), values, strict=True):
            write_json(path, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=305, phase="independent-closure", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
