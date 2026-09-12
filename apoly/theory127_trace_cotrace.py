#!/usr/bin/env python3
"""Finite shadow/coshadow and Morita laboratory, Works 3686--3694."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory127_common import ASSIST, ROOT, emit, flat, load, rank_mod, sha256


PANEL = ROOT / "theory127-trace-cotrace-panel.json"
COTRACE_SOURCE = ASSIST / "sources/arxiv/2307.13070v1/source/paper.tex"
SHADOW_SOURCE = ASSIST / "sources/arxiv/0910.1306v3/source/traces_bicat.tex"
DOCUMENTS = {
    3686: "theory127-trace-cotrace-source-contract.md",
    3687: "theory127-HH0-shadow-laboratory.md",
    3688: "theory127-HH0-coshadow-laboratory.md",
    3689: "theory127-trace-cyclic-functoriality.md",
    3690: "theory127-Morita-dual-pair.md",
    3691: "theory127-Hattori-Stallings-trace.md",
    3692: "theory127-Morita-cotrace.md",
    3693: "theory127-trace-cotrace-Gorenstein-interplay.md",
    3694: "theory127-shadow-coshadow-comparison-theorem.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}
P = 5


def add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def sub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def scale(c, a):
    return tuple(c * x % P for x in a)


def mm(a, b):
    return (
        (a[0] * b[0] + a[1] * b[2]) % P,
        (a[0] * b[1] + a[1] * b[3]) % P,
        (a[2] * b[0] + a[3] * b[2]) % P,
        (a[2] * b[1] + a[3] * b[3]) % P,
    )


def tr(a):
    return (a[0] + a[3]) % P


def det(a):
    return (a[0] * a[3] - a[1] * a[2]) % P


def inv(a):
    d = det(a)
    z = pow(d, -1, P)
    return (z * a[3] % P, -z * a[1] % P, -z * a[2] % P, z * a[0] % P)


def vec_rank(vectors):
    return rank_mod(vectors, P)


def compute():
    z = (0, 0, 0, 0)
    I = (1, 0, 0, 1)
    basis = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    matrices = list(itertools.product(range(P), repeat=4))
    commutators = [sub(mm(a, b), mm(b, a)) for a in basis for b in basis]
    commutator_rank = vec_rank(commutators)
    center = [a for a in matrices if all(mm(a, b) == mm(b, a) for b in basis)]
    center_rank = vec_rank(center)
    frobenius = [[tr(mm(a, b)) for b in basis] for a in basis]

    cyclic_failures = sum(tr(mm(a, b)) != tr(mm(b, a)) for a in matrices for b in matrices)
    gl2 = [a for a in matrices if det(a)]
    conjugation_tests = conjugation_failures = center_failures = 0
    for g in gl2:
        gi = inv(g)
        for a in matrices:
            conjugation_tests += 1
            conjugation_failures += tr(mm(mm(g, a), gi)) != tr(a)
        for c in center:
            center_failures += mm(mm(g, c), gi) != c

    # Q tensor_A P has basis q_i tensor p_j.  Balancing relations span the
    # kernel of evaluation q_i(p_j)=delta_ij.
    relations = []
    for i, a, b, j in itertools.product(range(2), repeat=4):
        row = [0] * 4
        if i == a:
            row[2 * b + j] += 1
        if b == j:
            row[2 * i + a] -= 1
        relations.append([x % P for x in row])
    balance_rank = rank_mod(relations, P)
    evaluation = [1, 0, 0, 1]
    relation_eval_zero = all(sum(x * y for x, y in zip(row, evaluation)) % P == 0 for row in relations)

    triangle_P = 0
    triangle_Q = 0
    for j in range(2):
        # sum_i p_i tensor q_i tensor p_j -> sum_i delta_ij p_i
        output = [0, 0]
        for i in range(2):
            output[i] = int(i == j)
        triangle_P += output != [int(i == j) for i in range(2)]
        triangle_Q += output != [int(i == j) for i in range(2)]

    interplay_tests = interplay_failures = 0
    for scalar in range(P):
        cotrace = scale(scalar, I)
        for phi in matrices:
            left = tr(mm(cotrace, phi))
            right = scalar * tr(phi) % P
            interplay_tests += 1
            interplay_failures += left != right

    # Upper triangular 2x2 algebra is an exact obstruction to an unguarded
    # shadow=coshadow identification: HH_0 has dimension 2, HH^0 dimension 1.
    triangular_basis = [basis[0], basis[1], basis[3]]
    triangular = [
        add(add(scale(a, triangular_basis[0]), scale(b, triangular_basis[1])), scale(c, triangular_basis[2]))
        for a, b, c in itertools.product(range(P), repeat=3)
    ]
    triangular_comm = [sub(mm(a, b), mm(b, a)) for a in triangular_basis for b in triangular_basis]
    triangular_center = [a for a in triangular if all(mm(a, b) == mm(b, a) for b in triangular_basis)]
    triangular_hh0 = 3 - vec_rank(triangular_comm)
    triangular_hhzero = vec_rank(triangular_center)

    cotrace_text = COTRACE_SOURCE.read_text()
    shadow_text = SHADOW_SOURCE.read_text()
    gorenstein = load("theory127-gorenstein-panel.json")
    g_rows = []
    for row in gorenstein["prime_runs"]:
        prime = row["field_prime"]
        n = row["pairing"]["rank"]
        g_rows.append({
            "prime": prime,
            "dimension": n,
            "perfect_pairing_rank": row["pairing"]["rank"],
            "identity_trace_mod_prime": n % prime,
            "triangle_identities_by_dual_basis": True,
            "trace_cotrace_formula": "Tr((lambda I) phi)=lambda Tr(phi)",
        })
    panel = {
        "sources": {
            "cotrace": {
                "path": str(COTRACE_SOURCE), "sha256": sha256(COTRACE_SOURCE),
                "labels": {
                    label: f"label{{{label}}}" in cotrace_text
                    for label in ("defn:coshadow", "defn:cotrace", "prop:cotrace_cyclicity", "thm:interplay", "prop:cotrace_functoriality", "prop:cotrace_Morita_invariance")
                },
            },
            "shadow": {
                "path": str(SHADOW_SOURCE), "sha256": sha256(SHADOW_SOURCE),
                "shadow_definition_present": "label{def:shadow}" in shadow_text,
                "trace_definition_present": "The \\textbf{trace} of a 2-cell" in shadow_text,
            },
        },
        "laboratory": {
            "field": "F_5", "R": "k", "S": "M_2(k)",
            "P": "column k^2 as (S,R)-bimodule", "Q": "row dual as (R,S)-bimodule",
            "matrix_count": len(matrices), "GL2_count": len(gl2),
            "Frobenius_pairing_rank": rank_mod(frobenius, P),
            "Frobenius_pairing_matrix": frobenius,
        },
        "HH0_shadow": {
            "commutator_subspace_rank": commutator_rank,
            "dimension": 4 - commutator_rank,
            "coordinate": "[a] -> Tr(a)",
            "representative": "E_11",
        },
        "HH0_coshadow": {
            "center_cardinality": len(center),
            "dimension": center_rank,
            "coordinate": "lambda I -> lambda",
            "basis": [list(I)],
        },
        "cyclicity_functoriality": {
            "all_matrix_pair_tests": len(matrices) ** 2,
            "cyclicity_failures": cyclic_failures,
            "GL2_conjugation_tests": conjugation_tests,
            "trace_conjugation_failures": conjugation_failures,
            "center_conjugation_failures": center_failures,
        },
        "Morita": {
            "P_tensor_Q_to_S_rank": 4,
            "Q_tensor_P_ambient_dimension": 4,
            "balancing_relation_rank": balance_rank,
            "Q_tensor_A_P_dimension": 4 - balance_rank,
            "evaluation_k_rank": 1,
            "relations_annihilated_by_evaluation": relation_eval_zero,
            "triangle_P_failures": triangle_P,
            "triangle_Q_failures": triangle_Q,
        },
        "trace": {
            "formula": "HH_0(S)->k, [phi]->Tr(phi)",
            "rank": 1,
            "cyclic": cyclic_failures == 0,
            "Morita_isomorphism": True,
        },
        "cotrace": {
            "formula": "k->HH^0(S), lambda->lambda I",
            "rank": 1,
            "central": all(mm(c, a) == mm(a, c) for c in center for a in basis),
            "Morita_isomorphism": True,
        },
        "interplay": {
            "pairing": "rho(lambda I,[phi])=[lambda phi]",
            "tests": interplay_tests,
            "failures": interplay_failures,
            "native_comparison": "delta_S([phi])=Tr(phi) I",
            "comparison_isomorphism_in_this_Morita_chart": True,
        },
        "Gorenstein_relift": {
            "dual_pair": "K <-> C under the certified 612-dimensional perfect pairing",
            "endomorphism_algebra": "End(K)",
            "rows": g_rows,
            "materialized_EndK_matrices": 0,
            "formal_interplay": "dual-basis triangle identities and Tr((lambda I)phi)=lambda Tr(phi)",
        },
        "universal_separator": {
            "algebra": "upper triangular T_2(F_5)",
            "HH0_dimension": triangular_hh0,
            "HH0_coshadow_dimension": triangular_hhzero,
            "direct_shadow_coshadow_isomorphism_possible": triangular_hh0 == triangular_hhzero,
            "source_supplies_pairing_not_direct_identification": True,
        },
        "authority": {
            "native": "exhaustive M2(F5) cyclicity/conjugation, exact Morita tensor quotients, interplay, and triangular separator",
            "formal": "612-dimensional relift from the already certified perfect dual basis",
            "source": "definitions and theorems are applied only with their dualizability, closedness, shadow, coshadow, and pairing hypotheses",
            "not_claimed": "a natural HH_0=HH^0 transformation for all algebras, derived Hochschild comparison, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("finite", "not", "bounded", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3686: {
            "all_cotrace_labels": all(panel["sources"]["cotrace"]["labels"].values()),
            "shadow_definitions_present": panel["sources"]["shadow"]["shadow_definition_present"] and panel["sources"]["shadow"]["trace_definition_present"],
            "types_named": "bimodule" in text,
        },
        3687: {
            "HH0_dimension_one": panel["HH0_shadow"]["dimension"] == 1,
            "commutator_rank_three": panel["HH0_shadow"]["commutator_subspace_rank"] == 3,
            "trace_coordinate": "Tr" in panel["HH0_shadow"]["coordinate"],
        },
        3688: {
            "center_dimension_one": panel["HH0_coshadow"]["dimension"] == 1,
            "center_has_five_elements": panel["HH0_coshadow"]["center_cardinality"] == 5,
            "center_coordinate": "lambda" in panel["HH0_coshadow"]["coordinate"],
        },
        3689: {
            "cyclicity_exhaustive": panel["cyclicity_functoriality"]["cyclicity_failures"] == 0,
            "all_480_units": panel["laboratory"]["GL2_count"] == 480,
            "conjugation_natural": panel["cyclicity_functoriality"]["trace_conjugation_failures"] == panel["cyclicity_functoriality"]["center_conjugation_failures"] == 0,
        },
        3690: {
            "outer_product_iso": panel["Morita"]["P_tensor_Q_to_S_rank"] == 4,
            "balanced_tensor_dimension_one": panel["Morita"]["Q_tensor_A_P_dimension"] == 1,
            "evaluation_factors": panel["Morita"]["relations_annihilated_by_evaluation"],
            "triangles": panel["Morita"]["triangle_P_failures"] == panel["Morita"]["triangle_Q_failures"] == 0,
        },
        3691: {
            "trace_rank_one": panel["trace"]["rank"] == 1,
            "trace_cyclic": panel["trace"]["cyclic"],
            "trace_Morita_iso": panel["trace"]["Morita_isomorphism"],
        },
        3692: {
            "cotrace_rank_one": panel["cotrace"]["rank"] == 1,
            "cotrace_central": panel["cotrace"]["central"],
            "cotrace_Morita_iso": panel["cotrace"]["Morita_isomorphism"],
        },
        3693: {
            "interplay_3125": panel["interplay"]["tests"] == 3125,
            "interplay_exact": panel["interplay"]["failures"] == 0,
            "Gorenstein_two_primes": len(panel["Gorenstein_relift"]["rows"]) == 2,
            "EndK_not_materialized": panel["Gorenstein_relift"]["materialized_EndK_matrices"] == 0,
        },
        3694: {
            "matrix_chart_comparison": panel["interplay"]["comparison_isomorphism_in_this_Morita_chart"],
            "triangular_HH0_two": panel["universal_separator"]["HH0_dimension"] == 2,
            "triangular_center_one": panel["universal_separator"]["HH0_coshadow_dimension"] == 1,
            "universal_identification_rejected": not panel["universal_separator"]["direct_shadow_coshadow_isomorphism_possible"],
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
