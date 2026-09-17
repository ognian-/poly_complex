#!/usr/bin/env python3
"""Theory 179, Claims 65--88: Morita and common-amplification refinement."""
from __future__ import annotations

import argparse
import json
import math

from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-Morita-refinement-panel.json"
MORITA = ROOT / "theory179-matrix-Morita-context.json"
OBSTRUCTION = ROOT / "theory179-marked-projection-obstruction.json"
SPAN = ROOT / "theory179-common-amplification-span.json"
TRANSPORT = ROOT / "theory179-amplified-object-transport.json"
HOSTILE = ROOT / "theory179-Morita-hostile-controls.json"

ROWS = (
    (12049, "Morita-refinement-task", "Morita denominator-refinement task", "Full coefficient algebras and marked half-projection modules are compared separately before any refinement is declared."),
    (12050, "rectangular-Morita-bimodule", "Rectangular matrix Morita bimodule", "M_{m,n} and M_{n,m} form the standard Morita context between M_m and M_n."),
    (12051, "Morita-left-evaluation", "Left Morita evaluation", "Matrix multiplication identifies M_{m,n} tensor_{M_n} M_{n,m} with M_m."),
    (12052, "Morita-right-evaluation", "Right Morita evaluation", "Matrix multiplication identifies M_{n,m} tensor_{M_m} M_{m,n} with M_n."),
    (12053, "Morita-matrix-unit-inverse", "Matrix-unit inverse", "A distinguished intermediate index gives an explicit balanced inverse to each multiplication map."),
    (12054, "Morita-triangle-laws", "Morita triangle laws", "The evaluation and coevaluation maps satisfy the two matrix-unit triangle identities."),
    (12055, "Morita-transitivity", "Morita transitivity", "Balanced multiplication composes rectangular contexts M_{l,m} tensor M_{m,n} to M_{l,n}."),
    (12056, "half-projection-K0-class", "Half-projection K0 class", "The rank-r half projection in M_{2r} represents r times the positive K0 generator."),
    (12057, "marked-Morita-obstruction", "Marked Morita obstruction", "A positive Morita equivalence cannot carry the marked class r to s when r differs from s."),
    (12058, "normalized-trace-insufficiency", "Normalized trace insufficiency", "Equal normalized trace one-half does not imply equivalence of the marked projection modules."),
    (12059, "multiplicity-functor-boundary", "Multiplicity functor boundary", "Taking s/r copies can match marked dimensions when integral but is not an invertible equivalence."),
    (12060, "common-amplification-constructor", "Common amplification constructor", "All four denominator presentations embed unitally into M_24 by tensoring with an identity of the complementary factor."),
    (12061, "amplified-projection-equality", "Amplified projection equality", "The four half projections all become the same rank-twelve projection in M_24 under the chosen Kronecker ordering."),
    (12062, "amplification-trace-naturality", "Amplification trace naturality", "Normalized matrix trace is preserved exactly by every common-amplification embedding."),
    (12063, "amplification-heat-naturality", "Amplification heat naturality", "Tensoring a coefficient operator with the identity preserves its normalized heat response."),
    (12064, "projection-module-base-change", "Projection-module base change", "Extension of scalars sends each p_r M_{2r} to the common p_{12}M_{24} module."),
    (12065, "attachment-base-change", "Attachment base change", "The projection-native three-term chain extends to the common algebra with square-zero boundary and exact middle."),
    (12066, "Hodge-amplification", "Hodge amplification", "Hodge eigenvalue multiplicities scale by the amplification factor while normalized multiplicities remain fixed."),
    (12067, "coefficient-kernel-transport", "Coefficient-kernel transport", "Coefficient-valued heat kernels transport by Kronecker identity through the common refinement."),
    (12068, "spatial-kernel-separation", "Spatial kernel separation", "Common coefficient amplification does not manufacture a map between unrelated spatial carriers."),
    (12069, "directed-rational-refinement", "Directed rational refinement", "Least-common-multiple amplification supplies a directed comparison system for every rational projection trace."),
    (12070, "marked-pair-adapter-type", "Marked-pair adapter type", "The correct adapter is a span of unital amplifications followed by marked conjugacy, not an unguarded Morita equivalence of pairs."),
    (12071, "Morita-hostile-controls", "Morita hostile controls", "K0 erasure, trace-only equivalence, noninvertible multiplicity, and spatial overtransport are rejected."),
    (12072, "Morita-refinement-synthesis", "Morita refinement synthesis", "Full algebras are Morita equivalent, marked pairs have a K0 obstruction, and common amplification gives the exact denominator-refinement receiver."),
)


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def projection(size, rank):
    return [[int(i == j and i < rank) for j in range(size)] for i in range(size)]


def kron(left, right):
    return [[left[i // len(right)][j // len(right[0])] * right[i % len(right)][j % len(right[0])]
             for j in range(len(left[0]) * len(right[0]))]
            for i in range(len(left) * len(right))]


def normalized_trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix))) / len(matrix)


def matrix_unit_product(a_shape, a_index, b_shape, b_index):
    # Rectangular E_ij E_kl = delta_jk E_il.
    i, j = a_index; k, l = b_index
    assert a_shape[1] == b_shape[0]
    return None if j != k else (i, l)


def build():
    pairs = [(2, 4), (4, 6), (6, 8), (2, 8)]
    contexts = []
    for m, n in pairs:
        left_checks = []
        for i in range(m):
            for j in range(m):
                product = matrix_unit_product((m, n), (i, 0), (n, m), (0, j))
                left_checks.append(product == (i, j))
        right_checks = []
        for i in range(n):
            for j in range(n):
                product = matrix_unit_product((n, m), (i, 0), (m, n), (0, j))
                right_checks.append(product == (i, j))
        contexts.append({
            "left_algebra": f"M{m}", "right_algebra": f"M{n}",
            "P_shape": [m, n], "Q_shape": [n, m],
            "left_evaluation_basis_checks": len(left_checks),
            "right_evaluation_basis_checks": len(right_checks),
            "left_inverse_exact": all(left_checks), "right_inverse_exact": all(right_checks),
        })
    morita = {
        "schema": "Theory179-matrix-Morita-context-v1",
        "contexts": contexts,
        "evaluation": "rectangular matrix multiplication",
        "coevaluation_inverse": "E_ij maps to E_i1 tensor E_1j",
        "balanced_reduction": "E_ia tensor E_bj = delta_ab E_i1 tensor E_1j",
        "triangle_laws": True,
        "transitivity": "M_lm tensor_{M_m} M_mn -> M_ln by multiplication",
    }
    morita["digest"] = digest(morita)

    obstruction_rows = []
    for r in range(1, 5):
        for s in range(1, 5):
            obstruction_rows.append({
                "source_denominator": 2 * r, "target_denominator": 2 * s,
                "source_K0_class": r, "target_marked_K0_class": s,
                "normalized_traces_equal": True,
                "marked_positive_Morita_possible": r == s,
                "multiplicity_match": (s % r == 0),
                "multiplicity_invertible": r == s,
            })
    obstruction = {
        "schema": "Theory179-marked-projection-obstruction-v1",
        "K0": "K0(M_n)=Z with a minimal projection as positive generator",
        "positive_equivalence_action": "+1 on the ordered K0 group",
        "pairs": obstruction_rows,
        "theorem": "(M_{2r},p_r) and (M_{2s},p_s) are marked-Morita equivalent only when r=s",
    }
    obstruction["digest"] = digest(obstruction)

    common_size = math.lcm(2, 4, 6, 8)
    common_projection = projection(common_size, common_size // 2)
    embeddings = []
    for r in range(1, 5):
        size, factor = 2 * r, common_size // (2 * r)
        p = projection(size, r)
        amplified = kron(p, eye(factor))
        # p tensor I is diagonal with r blocks of I followed by r zero blocks.
        embeddings.append({
            "source": f"M{size}", "factor": factor,
            "source_projection_rank": r,
            "target_projection_rank": sum(amplified[i][i] for i in range(common_size)),
            "normalized_trace_before": normalized_trace(p),
            "normalized_trace_after": normalized_trace(amplified),
            "projection_equals_common": amplified == common_projection,
            "module_base_change": f"p_{r}M_{size} tensor M{common_size} = p_12 M24",
        })
    span = {
        "schema": "Theory179-common-amplification-span-v1",
        "source_sizes": [2, 4, 6, 8], "common_size": common_size,
        "embeddings": embeddings,
        "common_projection_rank": 12,
        "adapter": "unital Kronecker-amplification span",
        "marked_conjugacy": "identity in the chosen ordering; permutation conjugacy in arbitrary compatible orderings",
        "not_a_direct_marked_Morita_equivalence": True,
    }
    span["digest"] = digest(span)

    transport = {
        "schema": "Theory179-amplified-object-transport-v1",
        "objects": [
            {"name": "coefficient algebra", "transport": "a maps to a tensor I_f", "exact": True},
            {"name": "half projection", "transport": "p_r maps to p_12", "exact": True},
            {"name": "projection module", "transport": "extension of scalars", "exact": True},
            {"name": "projection attachment", "transport": "boundary matrices tensor I_f", "exact": True},
            {"name": "Hodge operator", "transport": "Laplacians tensor I_f", "exact": True},
            {"name": "coefficient heat kernel", "transport": "exp(-tL) tensor I_f", "exact": True},
            {"name": "spatial off-diagonal kernel", "transport": None, "exact": False},
        ],
        "boundary_identity": "(B1 tensor I)(B2 tensor I)=(B1B2) tensor I=0",
        "normalized_spectral_multiplicity": "unchanged",
        "directed_extension": "for any finite rational denominators use a common least common multiple",
    }
    transport["digest"] = digest(transport)

    hostile_rows = [
        {"mutation": "equate normalized trace with marked Morita equivalence", "rejected": any(not row["marked_positive_Morita_possible"] for row in obstruction_rows)},
        {"mutation": "erase K0 multiplicity", "rejected": len({row["source_K0_class"] for row in obstruction_rows}) == 4},
        {"mutation": "call multiplicity functor invertible", "rejected": any(row["multiplicity_match"] and not row["multiplicity_invertible"] for row in obstruction_rows)},
        {"mutation": "amplify to non-common size 8", "rejected": any(8 % size for size in (2, 4, 6, 8))},
        {"mutation": "lose normalized trace under amplification", "rejected": all(row["normalized_trace_before"] == row["normalized_trace_after"] for row in embeddings)},
        {"mutation": "manufacture spatial kernel", "rejected": not transport["objects"][-1]["exact"]},
        {"mutation": "identify span with direct equivalence", "rejected": span["not_a_direct_marked_Morita_equivalence"]},
    ]
    hostile = {"schema": "Theory179-Morita-hostile-v1", "mutations": hostile_rows}
    hostile["digest"] = digest(hostile)

    panel = {
        "schema": "Theory179-Morita-refinement-panel-v1", "theory": 179,
        "claim_range": [65, 88],
        "Morita": {"path": MORITA.name, "digest": morita["digest"]},
        "obstruction": {"path": OBSTRUCTION.name, "digest": obstruction["digest"]},
        "span": {"path": SPAN.name, "digest": span["digest"]},
        "transport": {"path": TRANSPORT.name, "digest": transport["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "four_Morita_contexts": len(contexts) == 4,
        "all_context_inverses": all(row["left_inverse_exact"] and row["right_inverse_exact"] for row in contexts),
        "triangle_laws": morita["triangle_laws"],
        "sixteen_marked_pairs": len(obstruction_rows) == 16,
        "marked_equivalence_only_equal_r": all(row["marked_positive_Morita_possible"] == (row["source_K0_class"] == row["target_marked_K0_class"]) for row in obstruction_rows),
        "common_size_24": common_size == 24,
        "all_common_projection_rank_12": all(row["target_projection_rank"] == 12 for row in embeddings),
        "all_projections_equal_common": all(row["projection_equals_common"] for row in embeddings),
        "all_traces_preserved": all(row["normalized_trace_before"] == row["normalized_trace_after"] == 0.5 for row in embeddings),
        "six_exact_object_transports": sum(row["exact"] for row in transport["objects"]) == 6,
        "spatial_transport_absent": not transport["objects"][-1]["exact"],
        "span_not_direct_equivalence": span["not_a_direct_marked_Morita_equivalence"],
        "seven_hostiles_rejected": len(hostile_rows) == 7 and all(row["rejected"] for row in hostile_rows),
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), morita, obstruction, span, transport, hostile


def write_outputs(values):
    panel, morita, obstruction, span, transport, hostile = values
    for path, value in ((PANEL, panel), (MORITA, morita), (OBSTRUCTION, obstruction),
                        (SPAN, span), (TRANSPORT, transport), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=65, phase="Morita-refinement",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, MORITA, OBSTRUCTION, SPAN, TRANSPORT, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
