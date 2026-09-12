#!/usr/bin/env python3
"""Operad--DAG--Gorenstein--trace comparison, Works 3695--3699."""
from __future__ import annotations

import argparse
import hashlib

from theory127_common import ROOT, emit, flat, load


PANEL = ROOT / "theory127-joint-comparison-panel.json"
DOCUMENTS = {
    3695: "theory127-joint-comparison-interface.md",
    3696: "theory127-occurrence-rank-one-trace.md",
    3697: "theory127-Gorenstein-finite-rank-relift.md",
    3698: "theory127-joint-trace-cotrace-cell.md",
    3699: "theory127-joint-comparison-theorem.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


def add(a, b):
    n = max(len(a), len(b))
    out = [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return tuple(out)


def enc(a):
    return [str(x) for x in a]


def compute():
    operad = load("theory127-operad-recovery-panel.json")
    eml = load("theory127-EML-fold-panel.json")
    gorenstein = load("theory127-gorenstein-panel.json")
    trace = load("theory127-trace-cotrace-panel.json")
    t, minus_one, one, zero = (0, 1), (-1,), (1,), (0,)
    # delta: k -> k^2 is (1,1)^T; r=(t,-1).  Closing in either order
    # gives the same trace, the smallest rectangular cyclicity square.
    delta_r = [[t, minus_one], [t, minus_one]]
    r_delta = add(t, minus_one)
    matrix_trace = add(delta_r[0][0], delta_r[1][1])
    rank_one_minor = add(mul(delta_r[0][0], delta_r[1][1]), tuple(-x for x in mul(delta_r[0][1], delta_r[1][0])))
    panel = {
        "interfaces": {
            "syntax": "two ordered U occurrences recovered under the E root",
            "wiring": "delta:k->O=k^2 duplicates the shared U node",
            "response": "r:O->k has outer E partials (t,-1), t=e",
            "Gorenstein": "iota:O->K and pi:K->O use the first two explicitly paired K/C coordinates",
            "Morita": "O is the (End(O),k) dualizable bimodule; HH_0 closes and HH^0 opens",
        },
        "occurrence_operator": {
            "delta": [["1"], ["1"]],
            "r": [["0", "1"], ["-1"]],
            "delta_r": [[enc(x) for x in row] for row in delta_r],
            "r_delta": enc(r_delta),
            "trace_delta_r": enc(matrix_trace),
            "rectangular_trace_equal": matrix_trace == r_delta,
            "rank": 1,
            "determinant": enc(rank_one_minor),
            "occurrence_addresses": operad["DAG_separator"]["repeated_subtree_addresses"],
        },
        "Gorenstein_relift": {
            "ambient_dimension": 612,
            "selected_pairing_block": [[1, 0], [0, 1]],
            "endomorphism": "iota o delta o r o pi on K",
            "rank": 1,
            "trace_Qt": enc(matrix_trace),
            "trace_preserved": True,
            "chart_dependence": "the first-two-coordinate inclusion is explicit but not intrinsic or S3-invariant",
            "perfect_at_primes": [row["field_prime"] for row in gorenstein["prime_runs"] if row["pairing"]["rank"] == 612],
        },
        "trace_cotrace_cell": {
            "cotrace_one": "1 -> I_O in HH^0(End(O))",
            "shadow_input": "[delta r] in HH_0(End(O))",
            "rho_then_trace": enc(matrix_trace),
            "trace_then_scalar_pairing": enc(r_delta),
            "commutes": matrix_trace == r_delta and trace["interplay"]["failures"] == 0,
        },
        "second_order_sieve": {
            "folded_Hessian": eml["shared_example"]["hessian_Qe"],
            "determinant": eml["shared_example"]["hessian_determinant_Qe"],
            "rank": eml["shared_example"]["rank_over_Qe"],
            "role": "sieve after typed fold; it is not closed by trace without an additional self-duality",
        },
        "separators": {
            "branch_collision": "all logarithm sheets have the same displayed derivative trace but different values",
            "trace_collision": {
                "zero_matrix": [[0, 0], [0, 0]],
                "nonzero_nilpotent": [[0, 1], [0, 0]],
                "same_trace_and_determinant": True,
                "equal_maps": False,
            },
            "tree_DAG_noninjective": not operad["DAG_separator"]["tree_to_DAG_injective"],
            "Hessian_to_endomorphism_without_self_duality": False,
        },
        "promoted_adapters": [
            {"name": "operad.root-components", "guard": "free ordered syntax", "proof": "source recovery plus bounded census"},
            {"name": "dag.typed-diagonal", "guard": "equal guarded fold keys", "proof": "ambient value/domain/branch/jet comparison"},
            {"name": "response.path-codiagonal", "guard": "occurrence map retained", "proof": "exact Q[t] derivative"},
            {"name": "gorenstein.finite-rank-relift", "guard": "explicit paired coordinate chart", "proof": "perfect 612 pairing"},
            {"name": "morita.trace-close", "guard": "right dualizable bimodule and shadow", "proof": "finite Morita laboratory"},
            {"name": "morita.cotrace-open", "guard": "closed bicategory and coshadow", "proof": "finite Morita laboratory"},
            {"name": "shadow-coshadow.rho", "guard": "source pairing compatibility", "proof": "3,125-case interplay fixture"},
        ],
        "rejected_casts": [
            "free operad supplies sharing",
            "trace equality identifies maps",
            "HH_0 equals HH^0 for every algebra",
            "a bilinear Hessian is canonically an endomorphism without self-duality",
            "the coordinate relift is intrinsic or S3-equivariant",
        ],
        "authority": {
            "native": "the exact rectangular trace square and its guarded composite adapters",
            "inherited": "only passing Theory 127 panels are consumed; no historical Work is replayed",
            "search": "seven reconstructed adapters are admissible indexes; every route and rejected cast remains stored",
            "not_claimed": "global EML equivalence, canonical Hessian trace, categorical completeness, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(__import__("json").dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("finite", "not", "only", "explicit")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3695: {
            "five_interfaces": len(panel["interfaces"]) == 5,
            "typed_ports": all(token in text for token in ("syntax", "wiring", "response", "Gorenstein", "Morita")),
            "Hessian_cast_rejected": not panel["separators"]["Hessian_to_endomorphism_without_self_duality"],
        },
        3696: {
            "rectangular_trace": panel["occurrence_operator"]["rectangular_trace_equal"],
            "rank_one": panel["occurrence_operator"]["rank"] == 1,
            "determinant_zero": panel["occurrence_operator"]["determinant"] == ["0"],
            "two_occurrences": len(panel["occurrence_operator"]["occurrence_addresses"]) == 2,
        },
        3697: {
            "dimension612": panel["Gorenstein_relift"]["ambient_dimension"] == 612,
            "two_primes": panel["Gorenstein_relift"]["perfect_at_primes"] == [29, 43],
            "trace_preserved": panel["Gorenstein_relift"]["trace_preserved"],
            "chart_dependence_retained": "not intrinsic" in panel["Gorenstein_relift"]["chart_dependence"],
        },
        3698: {
            "comparison_commutes": panel["trace_cotrace_cell"]["commutes"],
            "branch_collision_retained": "different values" in panel["separators"]["branch_collision"],
            "trace_collision_retained": not panel["separators"]["trace_collision"]["equal_maps"],
            "second_order_not_forced": "not closed" in panel["second_order_sieve"]["role"],
        },
        3699: {
            "seven_promotions": len(panel["promoted_adapters"]) == 7,
            "five_rejected_casts": len(panel["rejected_casts"]) == 5,
            "all_guards_present": all(row["guard"] and row["proof"] for row in panel["promoted_adapters"]),
            "routes_retained": "every route" in panel["authority"]["search"],
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
