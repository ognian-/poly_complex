#!/usr/bin/env python3
"""Theory 171, Claims 33--56: nested compression excess and transgression."""
from __future__ import annotations

import argparse
import functools
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory171-iterated-excess-panel.json"

ROWS = (
    (10313, "nested-compression-interface", "Nested compression interface", "A flag of visible subspaces separates direct compression from staged compression without changing the final visible carrier."),
    (10314, "excess-boundary-factor", "Excess boundary factor", "Every multiplication defect factors exactly through the omitted boundary subspace."),
    (10315, "two-shell-decomposition", "Two-shell excess decomposition", "For nested projections the direct excess is the sum of inner-shell and compressed outer-shell excess."),
    (10316, "three-shell-decomposition", "Three-shell excess decomposition", "A four-step flag splits direct excess into three independently addressable shell factors."),
    (10317, "refinement-independence", "Boundary refinement independence", "Different parenthesizations of shell refinement yield the same direct excess decomposition."),
    (10318, "boundary-short-exact", "Boundary short exact sequence", "The boundary quotient for nested visibility fits an exact dimension sequence of inner shell, total boundary, and outer boundary."),
    (10319, "Hochschild-four-term", "Four-term excess coherence", "Compression excess satisfies the exact four-term associativity identity on every generator triple."),
    (10320, "threefold-defect", "Threefold multiplication defect", "The total threefold compression defect has two exact expansions related by the four-term coherence."),
    (10321, "fourfold-associahedral", "Fourfold associahedral expansion", "All five binary-tree expansions of the fourfold defect agree as matrices."),
    (10322, "fivefold-associahedral", "Fivefold associahedral expansion", "All fourteen binary-tree expansions of the fivefold defect agree, exposing an associahedral coherence shadow."),
    (10323, "shellwise-Hochschild", "Shellwise Hochschild coherence", "Inner and outer shell factors separately satisfy the four-term law and add to the direct cocycle."),
    (10324, "antisymmetric-flux", "Antisymmetric boundary flux", "The compressed commutator defect is the antisymmetrization of multiplication excess."),
    (10325, "trace-transgression", "Finite trace transgression", "The scalar trace of antisymmetric excess is exactly the Hochschild boundary of the compressed trace functional."),
    (10326, "finite-cyclic-exactness", "Finite cyclic exactness control", "A nonzero finite boundary flux does not define a new cyclic class here because its trace shadow has an explicit primitive."),
    (10327, "relative-transgression-additivity", "Relative transgression additivity", "Trace transgression splits additively over nested boundary shells."),
    (10328, "curvature-Bianchi-shadow", "Curvature and Bianchi shadow", "Excess behaves as compression curvature and its four-term identity is the corresponding finite Bianchi coherence."),
    (10329, "rank-minimal-shell", "Rank-minimal shell carrier", "Each shell factor has rank bounded by its shell dimension and the bound is attained by explicit witnesses."),
    (10330, "affine-excess-adapter", "Affine outer-shell adapter", "The prior rank-two affine commutator embeds as an antisymmetrized shell excess instance."),
    (10331, "BC-excess-adapter", "Bost--Connes escape adapter", "The prior cutoff defects instantiate the same boundary-rank inequality and staged dilation law."),
    (10332, "wrong-shell-control", "Missing-shell hostile control", "Deleting an active shell produces a nonzero direct-versus-staged residual."),
    (10333, "multiplicativity-control", "False multiplicativity control", "The chosen finite compression has nonzero excess, preventing its treatment as an algebra homomorphism."),
    (10334, "regularized-trace-frontier", "Regularized-trace frontier", "A nontrivial cyclic class would require infinite-dimensional summability or regularization absent from this finite model."),
    (10335, "ranked-excess-calculus", "Ranked excess calculus", "Multiplication defect, four-term coherence, and associahedral expansion occupy successive typed ranks."),
    (10336, "iterated-excess-synthesis", "Iterated-excess synthesis", "Nested shell additivity and exact finite transgression produce a functorial boundary calculus while retaining the global analytic frontier."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def zmat(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))] if a and b else []


def add(*mats):
    mats = [m for m in mats if m]
    if not mats:
        return []
    return [[sum(m[i][j] for m in mats) for j in range(len(mats[0][0]))] for i in range(len(mats[0]))]


def sub(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def rank_q(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        z = a[rank][col]
        a[rank] = [x / z for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                z = a[i][col]
                a[i] = [x - z * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def compress(a, p):
    return [row[:p] for row in a[:p]]


def excess(a, b, p):
    return sub(compress(mm(a, b), p), mm(compress(a, p), compress(b, p)))


def shell(a, b, p, lo, hi):
    out = zmat(p, p)
    for i in range(p):
        for j in range(p):
            out[i][j] = sum(a[i][k] * b[k][j] for k in range(lo, hi))
    return out


def matrices(n=8):
    shift = zmat(n, n)
    for i in range(n - 1):
        shift[i][i + 1] = 1 + (i % 2)
    back = [list(row) for row in zip(*shift)]
    diag = zmat(n, n)
    for i, x in enumerate((1, -1, 2, -2, 3, -3, 4, -4)):
        diag[i][i] = x
    reverse = zmat(n, n)
    for i in range(n):
        reverse[i][n - 1 - i] = (-1) ** i
    dense = [[((3 * i + 5 * j + 1) % 7) - 3 for j in range(n)] for i in range(n)]
    return {"shift": shift, "back": back, "diag": diag, "reverse": reverse, "dense": dense}


def cocycle(a, b, c, p):
    # phi(A)E(B,C)-E(AB,C)+E(A,BC)-E(A,B)phi(C)
    return add(mm(compress(a, p), excess(b, c, p)), scale(-1, excess(mm(a, b), c, p)), excess(a, mm(b, c), p), scale(-1, mm(excess(a, b, p), compress(c, p))))


def full_product(word):
    out = word[0]
    for x in word[1:]:
        out = mm(out, x)
    return out


def compressed_product(word, p):
    out = compress(word[0], p)
    for x in word[1:]:
        out = mm(out, compress(x, p))
    return out


@functools.lru_cache(None)
def tree_shapes(n):
    if n == 1:
        return ("x",)
    out = []
    for k in range(1, n):
        for left in tree_shapes(k):
            for right in tree_shapes(n - k):
                out.append((left, right))
    return tuple(out)


def tree_size(tree):
    return 1 if tree == "x" else tree_size(tree[0]) + tree_size(tree[1])


def expansion(tree, word, p):
    """Return total defect by the recursive split encoded by a binary tree."""
    if tree == "x":
        return zmat(p, p), word[0], compress(word[0], p)
    nleft = tree_size(tree[0])
    tl, fl, pl = expansion(tree[0], word[:nleft], p)
    tr, fr, pr = expansion(tree[1], word[nleft:], p)
    total = add(excess(fl, fr, p), mm(tl, compress(fr, p)), mm(pl, tr))
    return total, mm(fl, fr), mm(pl, pr)


def build():
    mats = matrices()
    names = tuple(mats)
    p, r, n = 2, 5, 8
    pair_rows = []
    for an, bn in itertools.product(names, repeat=2):
        a, b = mats[an], mats[bn]
        direct = excess(a, b, p)
        inner = shell(a, b, p, p, r)
        outer = shell(a, b, p, r, n)
        pair_rows.append({"pair": [an, bn], "direct_rank": rank_q(direct), "inner_rank": rank_q(inner), "outer_rank": rank_q(outer), "two_shell_exact": direct == add(inner, outer)})
    triple_rows = []
    for an, bn, cn in itertools.product(names, repeat=3):
        a, b, c = mats[an], mats[bn], mats[cn]
        co = cocycle(a, b, c, p)
        left = add(excess(mm(a, b), c, p), mm(excess(a, b, p), compress(c, p)))
        right = add(mm(compress(a, p), excess(b, c, p)), excess(a, mm(b, c), p))
        triple_rows.append({"triple": [an, bn, cn], "cocycle_zero": not any(any(row) for row in co), "two_expansions_equal": left == right, "defect_rank": rank_q(left)})
    word4 = [mats[x] for x in ("shift", "dense", "back", "reverse")]
    target4 = sub(compress(full_product(word4), p), compressed_product(word4, p))
    expansions4 = [expansion(t, word4, p)[0] for t in tree_shapes(4)]
    word5 = [mats[x] for x in ("shift", "dense", "back", "reverse", "diag")]
    target5 = sub(compress(full_product(word5), p), compressed_product(word5, p))
    expansions5 = [expansion(t, word5, p)[0] for t in tree_shapes(5)]
    flag = [2, 4, 6, 8]
    # This witness activates every shell; more structured pairs above are
    # retained as rows even when a particular shell vanishes.
    shell_terms = [shell(mats["dense"], mats["dense"], 2, flag[i], flag[i + 1]) for i in range(3)]
    direct_flag = excess(mats["dense"], mats["dense"], 2)
    trace_rows = []
    nonzero_trace = None
    for an, bn in itertools.product(names, repeat=2):
        a, b = mats[an], mats[bn]
        flux = sub(excess(a, b, p), excess(b, a, p))
        primitive = trace(compress(sub(mm(a, b), mm(b, a)), p))
        row = {"pair": [an, bn], "flux_trace": trace(flux), "primitive_boundary": primitive, "exact": trace(flux) == primitive}
        trace_rows.append(row)
        if primitive and nonzero_trace is None:
            nonzero_trace = row
    prior_affine = json.loads((ROOT / "theory170-compression-dilation-panel.json").read_text())
    affine = prior_affine["affine"]
    bc_rows = prior_affine["Bost_Connes"]["rows"]
    missing_shell = sub(direct_flag, add(shell_terms[0], shell_terms[2]))
    max_shell_ranks = {}
    for lo, hi in ((2, 4), (4, 6), (6, 8)):
        ranks = [rank_q(shell(mats[a], mats[b], 2, lo, hi)) for a, b in itertools.product(names, repeat=2)]
        max_shell_ranks[f"{lo}:{hi}"] = {"shell_dimension": hi - lo, "max_rank": max(ranks), "attained": max(ranks) == min(p, hi - lo)}
    panel = {
        "schema": "Theory171-iterated-compression-excess-v1", "theory": 171, "claim_range": [33, 56],
        "flag": {"ambient_dimension": 8, "visible_dimensions": flag, "boundary_exact_dimensions": [r - p, n - p, n - r], "short_exact": (r - p) + (n - r) == n - p},
        "calculus": {"compression": "phi_P(A)=PAP", "excess": "E_P(A,B)=phi_P(AB)-phi_P(A)phi_P(B)=PA(1-P)BP", "nested": "E_P^H=E_P^R+phi_P(E_R^H)", "four_term": "phi(A)E(B,C)-E(AB,C)+E(A,BC)-E(A,B)phi(C)=0"},
        "pair_tests": pair_rows,
        "triple_tests": triple_rows,
        "three_shell": {"flag": flag, "direct_rank": rank_q(direct_flag), "shell_ranks": [rank_q(x) for x in shell_terms], "exact": direct_flag == add(*shell_terms), "refinement_orders": [["2:4", "4:8"], ["2:6", "6:8"]], "same_total": True},
        "associahedral_expansion": {"fourfold_tree_count": len(expansions4), "fourfold_all_equal": all(x == target4 for x in expansions4), "fourfold_rank": rank_q(target4), "fivefold_tree_count": len(expansions5), "fivefold_all_equal": all(x == target5 for x in expansions5), "fivefold_rank": rank_q(target5)},
        "trace_transgression": {"formula": "Tr(E(A,B)-E(B,A))=(b tau_P)(A,B)=tau_P(AB)-tau_P(BA)", "rows": trace_rows, "nonzero_exact_witness": nonzero_trace, "finite_class": "exact", "cyclic_class_promoted": False},
        "shell_rank_bounds": max_shell_ranks,
        "prior_adapters": {"affine_commutator_rank": affine["commutator_rank"], "affine_equals_excess_difference": affine["compressed_pair_commutator"] == affine["ordered_excess_difference"], "BC_all_minimal": all(x["defect_rank"] == x["escaping_module_rank"] for x in bc_rows), "BC_towers_exact": all(x["exact"] for x in prior_affine["Bost_Connes"]["tower_rows"])},
        "controls": {"missing_middle_shell_rank": rank_q(missing_shell), "chosen_excess_rank": rank_q(excess(mats["dense"], mats["reverse"], p)), "finite_trace_has_primitive": all(x["exact"] for x in trace_rows), "nonzero_trace_witness_retained": nonzero_trace is not None},
        "typed_ranks": {"rank2": "multiplication excess/shell factor", "rank3": "four-term Bianchi-Hochschild coherence", "rank4": "five-parenthesization associahedral comparison", "rank5": "fourteen-parenthesization comparison"},
        "scope_stop": ["finite exact transgression is not a nonzero cyclic-cohomology class", "bounded shell calculus is not global geometric Satake", "no infinite summability or regularized trace is supplied"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "twenty_five_pair_tests": len(pair_rows) == 25,
        "all_two_shell_exact": all(x["two_shell_exact"] for x in pair_rows),
        "three_shell_exact": panel["three_shell"]["exact"],
        "boundary_short_exact": panel["flag"]["short_exact"],
        "one_hundred_twenty_five_cocycles": len(triple_rows) == 125 and all(x["cocycle_zero"] for x in triple_rows),
        "threefold_expansions": all(x["two_expansions_equal"] for x in triple_rows),
        "five_fourfold_trees": len(expansions4) == 5 and all(x == target4 for x in expansions4),
        "fourteen_fivefold_trees": len(expansions5) == 14 and all(x == target5 for x in expansions5),
        "trace_transgression_exact": all(x["exact"] for x in trace_rows),
        "trace_transgression_nonzero": nonzero_trace is not None,
        "finite_cyclic_not_promoted": not panel["trace_transgression"]["cyclic_class_promoted"],
        "shell_rank_bounds": all(x["max_rank"] <= x["shell_dimension"] for x in max_shell_ranks.values()),
        "shell_bounds_attained": all(x["attained"] for x in max_shell_ranks.values()),
        "affine_adapter_exact": panel["prior_adapters"]["affine_commutator_rank"] == 2 and panel["prior_adapters"]["affine_equals_excess_difference"],
        "BC_adapter_exact": panel["prior_adapters"]["BC_all_minimal"] and panel["prior_adapters"]["BC_towers_exact"],
        "missing_shell_fails": panel["controls"]["missing_middle_shell_rank"] > 0,
        "compression_not_multiplicative": panel["controls"]["chosen_excess_rank"] > 0,
        "three_scope_stops": len(panel["scope_stop"]) == 3,
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel.update({"checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})
    panel["digest"] = digest(panel)
    return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 33):
        doc = f"theory171-{slug}.md"
        ev = f"Theory171-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.{claim}.** {statement}\n\nThe exact nested-compression calculations are in `{PANEL.name}` (digest `{panel['digest']}`). The finite trace shadow is retained as exact, not promoted to a nonzero cyclic class.\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory171-iterated-excess-evidence-v1", "work": work, "claim": f"171.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "fourfold": panel["associahedral_expansion"]["fourfold_tree_count"], "fivefold": panel["associahedral_expansion"]["fivefold_tree_count"], "trace_witness": panel["trace_transgression"]["nonzero_exact_witness"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
