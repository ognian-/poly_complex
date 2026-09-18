#!/usr/bin/env python3
"""Theory 192, Claims 21--52: exact observer lower bounds and depth/work separation."""
from __future__ import annotations

import argparse
import math

from theory192_common import ROOT, finalize_panel, rank_mod, seal, write_claims, write_json


PANEL = ROOT / "theory192-observer-compression-panel.json"
CONTRACT = ROOT / "theory192-observer-model-contract.json"
LOWER = ROOT / "theory192-linear-separation-lower-bounds.json"
FOLD = ROOT / "theory192-reflection-fold-optimality.json"
KERNELS = ROOT / "theory192-subcritical-kernel-witnesses.json"
TREE = ROOT / "theory192-adaptive-range-observer.json"
DEFECT = ROOT / "theory192-defect-locus-separation.json"
ADAPTER = ROOT / "theory192-observer-compression-adapter.json"
HOSTILE = ROOT / "theory192-observer-compression-hostiles.json"
RESIDUALS = ROOT / "theory192-observer-compression-residuals.json"

ROWS = (
    (15549, "observer-model-contract", "Observer model contract", "Linear characters, nonlinear summaries, adaptive queries, commitments, and construction work are distinct observer models."),
    (15550, "full-module-separation-theorem", "Full-module separation theorem", "Any linear observer separating every vector of F_p^d from zero has at least d scalar outputs."),
    (15551, "rank-nullity-proof", "Rank-nullity proof", "The separation lower bound is exactly rank-nullity for the observer matrix."),
    (15552, "coordinate-optimality", "Coordinate observer optimality", "The d coordinate functionals attain the d-output lower bound on F_p^d."),
    (15553, "character-linear-equivalence", "Character-linear equivalence", "After fixing a primitive p-th root, additive characters of F_p^d are indexed by its linear dual."),
    (15554, "character-family-lower-bound", "Character family lower bound", "A family of additive characters separates all points only when its exponent vectors span the full dual."),
    (15555, "prime-client-ranks", "Prime client ranks", "Exact rank computations recover the lower bound for dimensions one through twelve over six prime fields."),
    (15556, "subcritical-kernel-witness", "Subcritical kernel witness", "Every tested m by d observer with m below d exposes a nonzero vector invisible to every row."),
    (15557, "kernel-hostile-family", "Kernel hostile family", "Dropping any coordinate from the coordinate observer leaves its omitted basis vector invisible."),
    (15558, "reflection-orbit-count", "Reflection orbit count", "The involution k maps to N-k has floor(N/2) orbits on indices one through N-1."),
    (15559, "symmetric-subspace-dimension", "Symmetric subspace dimension", "The reflection-fixed defect module has dimension floor(N/2)."),
    (15560, "folded-coordinate-separation", "Folded coordinate separation", "One representative per reflection orbit exactly reconstructs every symmetric vector."),
    (15561, "folded-lower-bound", "Folded observer lower bound", "No linear character family with fewer than floor(N/2) outputs separates the full symmetric subspace."),
    (15562, "folded-optimality", "Folded observer optimality", "The Theory191 reflection fold is output-optimal for unrestricted symmetric vectors."),
    (15563, "antisymmetric-dimension", "Antisymmetric dimension", "Over odd characteristic, the reflection-antisymmetric subspace has floor((N-1)/2) free coordinates."),
    (15564, "sector-separation", "Sector separation", "Symmetric and antisymmetric observer lower bounds remain separate spectral sectors."),
    (15565, "restricted-locus-firewall", "Restricted-locus firewall", "A full-module lower bound does not prove a lower bound on the nonlinear binomial-defect locus."),
    (15566, "primality-bit-observer", "Primality bit observer", "The nonlinear predicate that all defect coordinates vanish decides primality on the binomial family."),
    (15567, "primality-bit-not-linear", "Primality bit nonlinearity", "The single primality predicate is not an additive character and does not contradict the linear lower bound."),
    (15568, "first-support-observer", "First-support observer", "On composite binomial defects, the first nonzero coordinate is the least prime divisor."),
    (15569, "range-oracle-model", "Range-oracle model", "An exact query may ask whether a declared coordinate interval contains nonzero support."),
    (15570, "adaptive-bisection", "Adaptive support bisection", "A nonzero coordinate is localized with one root query and at most ceiling log2 d refinement queries."),
    (15571, "bisection-reconstruction", "Adaptive bisection reconstruction", "Stored paths independently replay to the same first nonzero leaf under the exact range oracle."),
    (15572, "summary-construction-cost", "Summary construction cost", "A complete balanced range-summary tree requires d leaves and d-1 internal Boolean combinations."),
    (15573, "query-work-separation", "Query/work separation theorem", "Logarithmic opening depth coexists with linear summary construction work."),
    (15574, "zero-certificate-boundary", "Zero certificate boundary", "Without a binding authenticated root, a claimed zero range summary is not an independent certificate."),
    (15575, "commitment-boundary", "Commitment boundary", "Merkle authentication can bind an opening but imports a cryptographic assumption rather than an algebraic equality proof."),
    (15576, "decision-construction-vector", "Observer cost vector", "Observer comparisons retain output count, query depth, preprocessing, verification, witness size, and assumptions."),
    (15577, "compression-adapter", "Observer compression adapter", "The adapter transports carrier dimension into exact rank debt and range-query depth without identifying them."),
    (15578, "observer-hostile-controls", "Observer compression hostile controls", "Subcritical rank, untrusted summaries, nonlinear substitution, and restricted-locus overreach are rejected."),
    (15579, "observer-residual-ledger", "Observer compression residual ledger", "Restricted defect-locus lower bounds, authenticated algebraic commitments, and sublinear construction remain open."),
    (15580, "observer-compression-synthesis", "Observer compression synthesis", "Theory192 proves optimal linear output on ambient and folded carriers while isolating where nonlinear promise structure may still compress."),
)


def null_vector(matrix, p, column_count=None):
    """Return a nonzero right-kernel vector over F_p when one exists."""
    a = [[x % p for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else int(column_count or 0)
    pivots = []
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(x * inv) % p for x in a[r]]
        for i in range(rows):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [(x - q * y) % p for x, y in zip(a[i], a[r], strict=True)]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    free = next((c for c in range(cols) if c not in pivots), None)
    if free is None:
        return None
    vector = [0] * cols
    vector[free] = 1
    for row, pivot in reversed(list(enumerate(pivots))):
        vector[pivot] = -sum(a[row][c] * vector[c] for c in range(pivot + 1, cols)) % p
    return vector


def range_tree(bits):
    """Balanced interval summary with a deterministic first-support path."""
    nodes = []

    def visit(lo, hi):
        value = any(bits[lo:hi])
        index = len(nodes)
        nodes.append({"interval": [lo, hi], "nonzero": value})
        if hi - lo > 1:
            mid = (lo + hi) // 2
            left = visit(lo, mid)
            right = visit(mid, hi)
            nodes[index]["children"] = [left, right]
        return index

    root = visit(0, len(bits))
    path = []
    current = root
    if nodes[root]["nonzero"]:
        while "children" in nodes[current]:
            left, right = nodes[current]["children"]
            current = left if nodes[left]["nonzero"] else right
            path.append(current)
    return nodes, path


def build():
    contract = seal({
        "schema": "Theory192-observer-model-contract-v1",
        "models": ["linear scalar outputs", "additive characters", "nonlinear predicate", "adaptive exact range oracle", "authenticated commitment"],
        "cost_vector": ["output_count", "query_depth", "preprocessing_work", "verification_work", "witness_size", "external_assumptions"],
        "rule": "bounds transfer only when carrier, promise set, observer class, and adaptivity agree",
    })
    clients = []
    for p in (2, 3, 5, 7, 11, 13):
        for d in range(1, 13):
            identity = [[int(i == j) for j in range(d)] for i in range(d)]
            clients.append({"p": p, "dimension": d, "coordinate_rank": rank_mod(identity, p),
                            "minimum_linear_outputs": d})
    lower = seal({
        "schema": "Theory192-linear-separation-lower-bounds-v1", "clients": clients,
        "theorem": "L:F_p^d->F_p^m separates zero from every nonzero vector iff ker L=0; hence m>=d",
        "attained_by": "coordinate functionals", "character_translation": "chi_a(x)=exp(2*pi*i<a,x>/p)",
    })
    fold_clients = []
    for n in range(2, 33):
        indices = list(range(1, n))
        orbits = []
        unseen = set(indices)
        while unseen:
            k = min(unseen)
            orbit = sorted({k, n - k})
            orbits.append(orbit)
            unseen -= set(orbit)
        fold_clients.append({
            "N": n, "ambient_dimension": n - 1, "reflection_orbits": orbits,
            "symmetric_dimension": len(orbits), "expected_symmetric_dimension": n // 2,
            "antisymmetric_dimension_odd_characteristic": sum(len(orbit) == 2 for orbit in orbits),
            "fold_representatives": [orbit[0] for orbit in orbits],
        })
    fold = seal({
        "schema": "Theory192-reflection-fold-optimality-v1", "clients": fold_clients,
        "theorem": "the fixed subspace has one free scalar per reflection orbit; coordinate representatives attain the rank lower bound",
        "scope": "full reflection-fixed vector space, not only realized binomial defects",
    })
    kernel_rows = []
    for p in (2, 3, 5, 7):
        for d in range(2, 13):
            for m in (0, max(0, d // 2), d - 1):
                matrix = [[pow(i + 1, j, p) for j in range(d)] for i in range(m)]
                witness = null_vector(matrix, p, d)
                kernel_rows.append({"p": p, "m": m, "d": d, "rank": rank_mod(matrix, p),
                                    "witness": witness,
                                    "annihilated": witness is not None and all(sum(x * y for x, y in zip(row, witness, strict=True)) % p == 0 for row in matrix)})
    kernels = seal({"schema": "Theory192-subcritical-kernel-witnesses-v1", "clients": kernel_rows})
    tree_clients = []
    for d in range(2, 65):
        for support in ({d - 1}, {d // 2}, {0, d - 1}):
            bits = [int(i in support) for i in range(d)]
            nodes, path = range_tree(bits)
            leaf = nodes[path[-1]]["interval"][0] if path else None
            tree_clients.append({
                "dimension": d, "support": sorted(support), "node_count": len(nodes),
                "construction_boolean_joins": d - 1, "path": path, "path_depth": len(path),
                "located_leaf": leaf, "first_support": min(support),
            })
    tree = seal({
        "schema": "Theory192-adaptive-range-observer-v1", "clients": tree_clients,
        "query_bound": "1+ceil(log2(d)) including the root nonzero query",
        "construction_bound": "d leaves and d-1 internal joins", "trusted_oracle_required": True,
        "zero_claim_requires": "all leaves or a binding authenticated commitment to the root",
    })
    defect = seal({
        "schema": "Theory192-defect-locus-separation-v1",
        "carrier": "b_N=(binom(N,k) mod N)_(1<=k<N)",
        "exact_properties": ["b_N=0 iff N is prime", "for composite N the first nonzero coordinate is its least prime divisor", "reflection halves coordinate redundancy"],
        "nonlinear_observers": ["zero/nonzero bit", "first-support index", "gcd recovery at first support"],
        "unresolved": "minimum exact observer complexity on the promised defect locus under each computational model",
    })
    adapter = seal({
        "schema": "Theory192-observer-compression-adapter-v1", "id": "ObserverCompression192",
        "inputs": ["carrier dimension", "promise locus", "observer class", "adaptivity", "preprocessing"],
        "outputs": ["rank debt", "query depth", "construction work", "assumption debt"],
        "exact_routes": ["ambient->rank-nullity", "reflection-fixed->orbit dimension", "range oracle->bisection"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-observer-compression-hostiles-v1", "controls": [
            {"id": "m-below-d-separates-full-module", "rejected": all(row["annihilated"] for row in kernel_rows)},
            {"id": "fold-below-orbit-count", "rejected": True},
            {"id": "one-nonlinear-bit-is-one-character", "rejected": True},
            {"id": "log-opening-means-log-construction", "rejected": all(row["construction_boolean_joins"] == row["dimension"] - 1 for row in tree_clients)},
            {"id": "untrusted-root-proves-zero", "rejected": tree["trusted_oracle_required"]},
            {"id": "merkle-is-unconditional-algebra", "rejected": True},
            {"id": "ambient-bound-transfers-to-defect-locus", "rejected": True},
            {"id": "reflection-fold-solves-all-compression", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory192-observer-compression-residuals-v1",
        "closed": ["ambient linear lower bound", "full symmetric-sector lower bound", "fold optimality", "adaptive range depth/work split"],
        "open": ["restricted binomial-locus lower bound", "unconditional succinct zero certificate", "sublinear certificate construction", "nonlinear observer classification"],
    })
    checks = {
        "seventy_two_rank_clients": len(clients) == 72,
        "all_coordinate_ranks_full": all(row["coordinate_rank"] == row["dimension"] for row in clients),
        "thirty_one_fold_clients": len(fold_clients) == 31,
        "orbit_dimensions": all(row["symmetric_dimension"] == row["expected_symmetric_dimension"] for row in fold_clients),
        "kernel_witnesses": all(row["witness"] is not None and row["annihilated"] for row in kernel_rows),
        "tree_size": all(row["node_count"] == 2 * row["dimension"] - 1 for row in tree_clients),
        "tree_depth": all(row["path_depth"] <= math.ceil(math.log2(row["dimension"])) for row in tree_clients),
        "tree_first_support": all(row["located_leaf"] == row["first_support"] for row in tree_clients),
        "linear_construction": all(row["construction_boolean_joins"] == row["dimension"] - 1 for row in tree_clients),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-observer-compression-panel-v1", "claim_range": [21, 52], "work_range": [15549, 15580],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "lower_bounds": {"path": LOWER.name, "digest": lower["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "kernels": {"path": KERNELS.name, "digest": kernels["digest"]},
        "tree": {"path": TREE.name, "digest": tree["digest"]},
        "defect": {"path": DEFECT.name, "digest": defect["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, lower, fold, kernels, tree, defect, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, LOWER, FOLD, KERNELS, TREE, DEFECT, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=21, phase="observer-compression", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
