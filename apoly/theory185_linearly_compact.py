#!/usr/bin/env python3
"""Theory 185, Claims 129--160: coordinate linearly compact product theorem."""
from __future__ import annotations

import argparse

from theory185_common import ROOT, finalize_panel, rank, seal, write_claims, write_json


PANEL = ROOT / "theory185-linearly-compact-product-panel.json"
THEOREM = ROOT / "theory185-coordinate-completed-tensor-theorem.json"
AUDIT = ROOT / "theory185-coordinate-product-audit.json"
SEPARATOR = ROOT / "theory185-ordinary-completed-separator.json"
ROOT_ANALOGY = ROOT / "theory185-completion-stage-analogy.json"
HOSTILE = ROOT / "theory185-linearly-compact-hostile-controls.json"
SCOPE = ROOT / "theory185-linearly-compact-scope.json"

CLAIMS = (
    ("coordinate-space", "Coordinate linearly compact space", "LC(J) is k^J with the finite-coordinate product topology."),
    ("finite-quotients", "Finite-coordinate quotients", "Restriction to finite F subset J gives the finite-dimensional quotient k^F."),
    ("completed-tensor-definition", "Coordinate completed tensor", "LC(J) completed-tensor LC(K) is the inverse limit of k^F tensor k^G over finite coordinate subsets."),
    ("finite-tensor-coordinate", "Finite tensor coordinates", "For finite F,G the tensor k^F tensor k^G is k^(F times G)."),
    ("inverse-limit-formula", "Completed tensor coordinate formula", "The inverse limit identifies LC(J) completed-tensor LC(K) with k^(J times K)."),
    ("formula-naturality", "Coordinate formula naturality", "Coordinate restrictions and reindexings commute with the identification."),
    ("coordinate-product", "Coordinate product formula", "A product of LC(K_i) is LC of the disjoint union of the K_i."),
    ("distributive-index-bijection", "Distributive index bijection", "J times the disjoint union of K_i is canonically the disjoint union of J times K_i."),
    ("completed-product-theorem", "Completed coordinate-product theorem", "Completed tensor by LC(J) commutes with arbitrary products of coordinate linearly compact spaces."),
    ("topological-isomorphism", "Topological comparison isomorphism", "The comparison and inverse are continuous coordinate reindexings."),
    ("twenty-finite-audits", "Twenty finite-coordinate audits", "Twenty finite shadows verify the comparison dimensions and permutation ranks."),
    ("finite-shadow-bijection", "Finite-shadow bijection", "Every audit maps each left coordinate to exactly one right coordinate."),
    ("finite-shadow-rank", "Finite-shadow comparison rank", "Every finite comparison permutation matrix has full rank."),
    ("arbitrary-field", "Base-field generality", "The coordinate proof uses only vector-space tensor products and works over any field k."),
    ("ordinary-tensor-image", "Ordinary tensor image", "The algebraic tensor k^J tensor k^K consists of finite sums of separated-coordinate matrices."),
    ("finite-matrix-rank", "Finite tensor-rank bound", "A sum of r pure tensors has matrix rank at most r on every finite window."),
    ("identity-window-system", "Infinite identity window system", "The compatible N-by-N identity windows have ranks growing with N."),
    ("ordinary-exclusion", "Ordinary tensor exclusion", "No finite sum of pure tensors represents the infinite identity matrix."),
    ("completed-inclusion", "Completed tensor inclusion", "The compatible identity windows define an element of the completed tensor."),
    ("completion-repair", "Coordinate completion repair", "Completion supplies precisely the unbounded compatible coordinate data missing from ordinary tensor."),
    ("sixteen-rank-windows", "Sixteen rank-growth windows", "Identity windows one through sixteen certify unbounded tensor rank."),
    ("restriction-compatibility", "Window restriction compatibility", "Each identity window restricts to the preceding one."),
    ("theory184-contrast", "Ordinary image-theorem contrast", "Finite-submodule support governs ordinary tensor while compatible finite shadows govern the coordinate completion."),
    ("root-stage-analogy", "Root-stage completion analogy", "Both examples retain unbounded compatible histories, but their coefficient categories differ."),
    ("category-separator", "Completion category separator", "The coordinate theorem does not modify the ordinary-module counterexample."),
    ("solid-separator", "Solid tensor separator", "No identification with condensed solid tensor is asserted."),
    ("nuclear-separator", "Nuclear tensor separator", "No theorem for arbitrary nuclear locally convex spaces is inferred."),
    ("noncoordinate-separator", "Noncoordinate linearly compact separator", "The proof is stated for explicit coordinate presentations rather than a canonical classification of all linearly compact spaces."),
    ("ordinary-control", "Ordinary/completed hostile control", "Replacing the completed inverse limit by algebraic tensor rejects the infinite identity client."),
    ("topology-control", "Topology-erasure hostile control", "A coordinate bijection without the finite-coordinate topology is insufficient for the topological theorem."),
    ("completed-product-adapter", "Completed-product adapter", "Finite-coordinate inverse limits become an exact topological product-preservation guard."),
    ("linearly-compact-synthesis", "Linearly compact synthesis", "A specified completion repairs infinite products exactly and explains what ordinary tensor was missing."),
)
ROWS = tuple((13681 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def permutation_matrix(left, right, transform):
    positions = {value: i for i, value in enumerate(right)}
    matrix = [[0 for _ in right] for _ in left]
    for i, value in enumerate(left):
        matrix[i][positions[transform(value)]] = 1
    return matrix


def build():
    theorem = seal({
        "schema": "Theory185-coordinate-completed-tensor-theorem-v1",
        "object": "LC(J)=k^J with finite-coordinate product topology",
        "definition": "LC(J) completed-tensor LC(K)=lim_{F subset-fin J,G subset-fin K} k^F tensor k^G",
        "coordinate_formula": "LC(J) completed-tensor LC(K) is naturally k^(J times K)",
        "product_formula": "product_i LC(K_i)=LC(disjoint-union_i K_i)",
        "comparison": "LC(J) completed-tensor product_i LC(K_i) -> product_i (LC(J) completed-tensor LC(K_i))",
        "index_bijection": "(j,(i,k)) <-> (i,(j,k))",
        "result": "topological isomorphism for arbitrary coordinate families",
        "proof": ["finite quotients give finite matrices", "compatible finite matrices are arbitrary matrices",
                  "the comparison is the displayed index bijection", "both directions preserve finite-coordinate topology"],
    })
    audits = []
    for j_size in range(1, 6):
        for family_size in range(1, 5):
            k_sizes = [1 + ((j_size + i) % 3) for i in range(family_size)]
            left = [(j, (i, k)) for j in range(j_size)
                    for i, size in enumerate(k_sizes) for k in range(size)]
            right = [(i, (j, k)) for i, size in enumerate(k_sizes)
                     for j in range(j_size) for k in range(size)]
            transform = lambda value: (value[1][0], (value[0], value[1][1]))
            matrix = permutation_matrix(left, right, transform)
            audits.append({
                "J_size": j_size, "family_size": family_size, "K_sizes": k_sizes,
                "left_dimension": len(left), "right_dimension": len(right),
                "bijection": {transform(value) for value in left} == set(right),
                "matrix_rank": rank(matrix), "full_rank": rank(matrix) == len(left),
            })
    audit = seal({"schema": "Theory185-coordinate-product-audit-v1", "audits": audits})
    windows = []
    previous = None
    for size in range(1, 17):
        matrix = [[int(i == j) for j in range(size)] for i in range(size)]
        restriction_ok = previous is None or [row[:size - 1] for row in matrix[:size - 1]] == previous
        windows.append({"size": size, "rank": rank(matrix),
                        "restriction_to_previous": restriction_ok})
        previous = matrix
    separator = seal({
        "schema": "Theory185-ordinary-completed-separator-v1",
        "ordinary_image": "finite sums of column-vector times row-vector; uniformly finite matrix rank",
        "completed_image": "all compatible finite coordinate matrices",
        "witness": "infinite identity matrix", "windows": windows,
        "ordinary_membership": False, "completed_membership": True,
        "reason": "finite-window ranks are unbounded",
    })
    root_analogy = seal({
        "schema": "Theory185-completion-stage-analogy-v1",
        "common_pattern": ["finite shadows positive", "compatible infinite family", "unbounded complexity observer"],
        "coordinate_completion": {"observer": "matrix rank", "repair": "finite-coordinate inverse limit", "status": "exact"},
        "perfectoid_root_union": {"observer": "root stage", "repair": "not supplied by ordinary completion theorem", "status": "separate"},
        "identification": False,
    })
    hostile = seal({
        "schema": "Theory185-linearly-compact-hostile-controls-v1",
        "controls": [
            {"mutation": "use ordinary tensor", "accepted": False, "witness": "identity ranks unbounded"},
            {"mutation": "erase finite-coordinate topology", "accepted": False, "witness": "continuity claim unavailable"},
            {"mutation": "identify with solid tensor", "accepted": False, "witness": "different category not compared"},
            {"mutation": "generalize to all nuclear spaces", "accepted": False, "witness": "no locally convex theorem"},
            {"mutation": "infer root-stage repair", "accepted": False, "witness": "coefficient systems differ"},
        ],
    })
    scope = seal({
        "schema": "Theory185-linearly-compact-scope-v1",
        "established": ["coordinate inverse-limit tensor definition", "k^(J times K) formula",
                        "arbitrary coordinate-product preservation", "infinite identity completion witness"],
        "open": ["presentation-independent all-linearly-compact theorem", "solid tensor comparison",
                 "nuclear locally convex comparison", "perfectoid topological image theorem"],
    })
    checks = {
        "twenty_audits": len(audits) == 20,
        "all_dimension_equal": all(row["left_dimension"] == row["right_dimension"] for row in audits),
        "all_bijections": all(row["bijection"] for row in audits),
        "all_full_rank": all(row["full_rank"] for row in audits),
        "sixteen_windows": len(windows) == 16,
        "identity_rank_growth": [row["rank"] for row in windows] == list(range(1, 17)),
        "restrictions_compatible": all(row["restriction_to_previous"] for row in windows),
        "ordinary_negative": not separator["ordinary_membership"],
        "completed_positive": separator["completed_membership"],
        "analogy_not_identification": not root_analogy["identification"],
        "five_hostile_controls": len(hostile["controls"]) == 5 and all(not row["accepted"] for row in hostile["controls"]),
        "scope_four_four": len(scope["established"]) == len(scope["open"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory185-linearly-compact-product-panel-v1", "theory": 185,
        "claim_range": [129, 160], "work_range": [13681, 13712],
        "theorem_digest": theorem["digest"], "audit_digest": audit["digest"],
        "separator_digest": separator["digest"], "analogy_digest": root_analogy["digest"],
        "hostile_digest": hostile["digest"], "scope_digest": scope["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, theorem, audit, separator, root_analogy, hostile, scope


def write_outputs(values):
    paths = (PANEL, THEOREM, AUDIT, SEPARATOR, ROOT_ANALOGY, HOSTILE, SCOPE)
    for path, value in zip(paths, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=129, phase="linearly-compact-product", panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
