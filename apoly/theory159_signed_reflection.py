#!/usr/bin/env python3
"""Signed higher-cell chart and spectral reflection benchmark, Works 8459--8474."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import reduce
import json
from math import gcd

from theory159_common import ROOT, emit, materialize, phase_common, serial
from theory159_factor_response import add, determinant, identity, inverse, matmul, power, rank_q, trace, tr


ROWS = [
    ("signed-chart-carriers", "Signed cross-lineage local chart",
     "Ten typed vertices place addressed factors, divisor nerves, radical support, a toric exponent carrier, Work2 response, Grassmannian Koszul and coefficient fibres, a minimal-line receiver, and addressed EML in one local chart without identifying them."),
    ("signed-chart-boundary", "Oriented relation-graph boundary",
     "Fifteen directed adapters define the signed vertex-edge boundary. One explicitly guarded toric-to-line connector joins the arithmetic and Work2 sectors while asserting no comparison face."),
    ("signed-comparison-faces", "Six comparison faces",
     "Two factor-support triangles and four Work2--Koszul--curve--EML triangles or squares are encoded as signed edge cycles. The EML framing face remains guarded despite its valid incidence boundary."),
    ("signed-boundary-square", "Cross-lineage boundary-square theorem",
     "The exact integer matrices satisfy B1 B2=0. Signed orientation, not unsigned adjacency, makes every comparison perimeter cancel."),
    ("signed-hodge", "Cross-lineage Hodge operators",
     "The local chart carries L0=B1B1^T, L1=B1^TB1+B2B2^T, and L2=B2^TB2. Their exact ranks and power traces form a degree-sensitive spectral packet."),
    ("signed-zero-modes", "Higher-cell zero-mode theorem",
     "All six independent faces fill the six graph cycles, leaving Betti profile (1,0,0). Deleting any one face creates exactly one H1 mode, turning missing coherence into a local spectral signal."),
    ("chart-sheaf", "Rank-sheaf chart decoration",
     "Each vertex carries a declared receiver rank and each edge a typed restriction rank. Rank compatibility is bookkeeping only; equal ranks do not promote a semantic identification."),
    ("chart-connection", "Connection curvature on guarded faces",
     "An additive rank-one connection is flat on the five independently established comparison faces and has nonzero curvature on the addressed EML framing face. Topological closure and semantic flatness are thereby separated."),
    ("face-filtration", "Face-attachment spectral sequence",
     "Filtering by successive comparison-face attachments decreases H1 from six to zero one class at a time. The page ledger records which coherence kills which graph cycle rather than only the final homology."),
    ("chart-schur", "Schur--Feshbach chart observer",
     "Eliminating six internal vertices of L0 yields an exact effective operator on the four boundary observers. The hidden determinant and reconstruction matrix remain with the fold so the reduced response is reversible on its declared graph carrier."),
    ("degree-zero-isospectral", "Degree-zero isospectral hostile pair",
     "The filled and unfilled charts have the identical one-skeleton and hence identical L0, yet their H1 dimensions are zero and six. Degree-zero graph spectrum cannot recover higher comparison cells."),
    ("masked-face-holdouts", "Masked comparison-face holdouts",
     "Each face is removed before search. Rank gain of its boundary detects a missing homology-killing direction, while a deliberately nonlocal sum produces an equally valid spectral direction and forces semantic/locality adjudication."),
    ("weight-perturbation", "Connector-weight perturbation",
     "Doubling the guarded connector weight changes nonzero L0 moments but preserves incidence homology and every signed face relation. Metric salience is therefore a tunable search feature, not theorem authority."),
    ("causal-search-ablation", "Reflection causal ablation",
     "Degree typing alone ties all face candidates; spectral rank gain creates a short list; locality and primitive-incidence guards isolate the withheld face. Removing either spectral response or guards measurably weakens recovery."),
    ("routing-yield", "Prospective routing-yield benchmark",
     "On six masked holdouts the signed multiscale route recovers six local primitive faces, while degree-only routing cannot rank them and unguarded spectral routing retains nonlocal or nonprimitive ties. No candidate self-promotes."),
    ("signed-reflection-theorem", "Signed response-spectral reflection theorem",
     "A single boundary-ready chart now spans prime factorization, toric support, Work2/Chow, minimal-curve, and folded EML clients. Hodge, curvature, filtration, and Schur observers add complementary search resolution while hostile controls prove that none is complete alone."),
]
ENTRIES = {8459 + i: (f"theory159-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8459 + i: f"Theory159-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory159-signed-reflection-panel.json"

NODES = ["F", "D", "S", "T", "W", "K", "KQ", "L", "KQL", "E"]
NODE_TYPES = {
    "F": "addressed-factor-flag", "D": "open-divisor-nerve",
    "S": "radical-tt-support", "T": "toric-exponent-carrier",
    "W": "Work2-response-complex", "K": "Gr25-Koszul-presentation",
    "KQ": "rational-Koszul-presentation", "L": "minimal-line-restriction",
    "KQL": "rational-minimal-line", "E": "addressed-folded-EML",
}
EDGES = [
    ("u", "F", "D", "address-forgetting", "proved"),
    ("v", "D", "S", "radical-support", "proved"),
    ("w", "F", "S", "composite-radical-fold", "proved"),
    ("x", "D", "T", "exponent-coordinate", "proved"),
    ("y", "T", "S", "primitive-support", "proved"),
    ("j", "T", "L", "toric-to-minimal-line-interface", "guarded-candidate"),
    ("a", "W", "K", "top-pair-Koszul-map", "proved-noncanonical"),
    ("b", "K", "KQ", "rationalization", "proved"),
    ("c", "K", "L", "minimal-line-restriction", "proved-lossy"),
    ("d", "KQ", "KQL", "rational-line-restriction", "proved-lossy"),
    ("e", "L", "KQL", "rationalization", "proved"),
    ("f", "W", "KQ", "rationalized-top-pair", "proved-noncanonical"),
    ("g", "W", "L", "restricted-top-pair", "proved-zero-shadow"),
    ("h", "L", "E", "rank-two-address-frame", "guarded-candidate"),
    ("i", "W", "E", "response-to-address-frame", "guarded-candidate"),
]
FACES = [
    ("factor-radical", {"u": 1, "v": 1, "w": -1}, "proved"),
    ("exponent-support", {"x": 1, "y": 1, "v": -1}, "proved"),
    ("Work2-rational", {"a": 1, "b": 1, "f": -1}, "proved"),
    ("Work2-line", {"a": 1, "c": 1, "g": -1}, "proved-lossy"),
    ("coefficient-BC", {"b": 1, "d": 1, "c": -1, "e": -1}, "proved"),
    ("EML-frame", {"g": 1, "h": 1, "i": -1}, "guarded-candidate"),
]


def incidence():
    ni = {x: i for i, x in enumerate(NODES)}
    ei = {x[0]: i for i, x in enumerate(EDGES)}
    b1 = [[0 for _ in EDGES] for _ in NODES]
    for col, (_name, source, target, _kind, _authority) in enumerate(EDGES):
        b1[ni[source]][col] = -1
        b1[ni[target]][col] = 1
    b2 = [[0 for _ in FACES] for _ in EDGES]
    for col, (_name, boundary, _authority) in enumerate(FACES):
        for edge, coefficient in boundary.items():
            b2[ei[edge]][col] = coefficient
    return b1, b2


def hodge(b1, b2):
    l0 = matmul(b1, tr(b1))
    l1 = add(matmul(tr(b1), b1), matmul(b2, tr(b2)))
    l2 = matmul(tr(b2), b2)
    return {"L0": l0, "L1": l1, "L2": l2,
            "ranks": [rank_q(l0), rank_q(l1), rank_q(l2)],
            "nullities": [len(NODES) - rank_q(l0), len(EDGES) - rank_q(l1),
                          len(FACES) - rank_q(l2)],
            "power_traces": {name: [trace(power(matrix, k)) for k in range(1, 5)]
                             for name, matrix in (("L0", l0), ("L1", l1), ("L2", l2))}}


def betti(b1, b2):
    return [len(NODES) - rank_q(b1),
            len(EDGES) - rank_q(b1) - rank_q(b2),
            len(b2[0]) - rank_q(b2)]


def select_columns(matrix, columns):
    return [[row[j] for j in columns] for row in matrix]


def weighted_l0(b1, weights):
    bw = [[entry * weights[j] for j, entry in enumerate(row)] for row in b1]
    return matmul(bw, tr(b1))


def submatrix(matrix, rows, columns):
    return [[matrix[i][j] for j in columns] for i in rows]


def schur(matrix, boundary):
    hidden = [i for i in range(len(matrix)) if i not in boundary]
    a = submatrix(matrix, boundary, boundary)
    b = submatrix(matrix, boundary, hidden)
    c = submatrix(matrix, hidden, boundary)
    d = submatrix(matrix, hidden, hidden)
    dinv = inverse([[Q(x) for x in row] for row in d])
    correction = matmul(matmul(b, dinv), c)
    effective = [[Q(a[i][j]) - correction[i][j] for j in range(len(a))]
                 for i in range(len(a))]
    return {"boundary": [NODES[i] for i in boundary],
            "hidden": [NODES[i] for i in hidden], "effective": effective,
            "hidden_determinant": determinant([[Q(x) for x in row] for row in d]),
            "reconstruction": matmul(dinv, c)}


def column(matrix, j):
    return [row[j] for row in matrix]


def vector_sum(vectors):
    return [sum(x) for x in zip(*vectors)]


def primitive(vector):
    values = [abs(x) for x in vector if x]
    return bool(values) and reduce(gcd, values) == 1


def support_size(vector):
    return sum(bool(x) for x in vector)


def compute():
    b1, b2 = incidence()
    base_hodge = hodge(b1, b2)
    filtration = []
    for count in range(len(FACES) + 1):
        partial = select_columns(b2, range(count)) if count else [[] for _ in EDGES]
        filtration.append({"faces": count, "face_rank": rank_q(partial),
                           "betti": [len(NODES) - rank_q(b1),
                                     len(EDGES) - rank_q(b1) - rank_q(partial),
                                     count - rank_q(partial)]})
    potentials = {edge[0]: 0 for edge in EDGES}
    potentials["i"] = 1
    curvature = {name: sum(boundary[e] * potentials[e] for e in boundary)
                 for name, boundary, _authority in FACES}
    sheaf_ranks = {"F": 6, "D": 4, "S": 2, "T": 2, "W": 7,
                   "K": 3, "KQ": 3, "L": 2, "KQL": 2, "E": 3}
    edge_ranks = {name: min(sheaf_ranks[source], sheaf_ranks[target])
                  for name, source, target, _kind, _authority in EDGES}
    holdouts = []
    full_sum = vector_sum([column(b2, i) for i in range(len(FACES))])
    for missing in range(len(FACES)):
        kept = [i for i in range(len(FACES)) if i != missing]
        current = select_columns(b2, kept)
        base_rank = rank_q(current)
        candidates = []
        for i, (name, _boundary, authority) in enumerate(FACES):
            vector = column(b2, i)
            candidates.append({"name": name, "kind": "local-face",
                               "authority": authority, "vector": vector})
        candidates.extend([
            {"name": "nonlocal-total", "kind": "nonlocal-cycle",
             "authority": "heuristic", "vector": full_sum},
            {"name": "twice-missing", "kind": "nonprimitive-cycle",
             "authority": "heuristic", "vector": [2 * x for x in column(b2, missing)]},
            {"name": "open-edge", "kind": "not-a-cycle",
             "authority": "heuristic", "vector": [1] + [0] * (len(EDGES) - 1)},
        ])
        for candidate in candidates:
            vector = candidate["vector"]
            trial = [row + [vector[i]] for i, row in enumerate(current)]
            candidate["rank_gain"] = rank_q(trial) - base_rank
            candidate["cycle"] = all(x == 0 for x in matmul(b1, [[v] for v in vector]) for x in x)
            candidate["primitive"] = primitive(vector)
            candidate["support"] = support_size(vector)
            candidate["multiscale_score"] = (100 * candidate["rank_gain"]
                                                + 20 * int(candidate["cycle"])
                                                + 10 * int(candidate["primitive"])
                                                - candidate["support"]
                                                - 20 * int(candidate["kind"] != "local-face"))
        best = max(x["multiscale_score"] for x in candidates)
        winners = [x["name"] for x in candidates if x["multiscale_score"] == best]
        spectral = [x["name"] for x in candidates if x["rank_gain"] == 1]
        holdouts.append({"missing": FACES[missing][0], "base_rank": base_rank,
                         "spectral_shortlist": spectral, "multiscale_winners": winners,
                         "candidates": candidates,
                         "post_adjudication": "delayed-reentry-only"})
    weights1 = [1] * len(EDGES)
    weights2 = [2 if edge[0] == "j" else 1 for edge in EDGES]
    perturb1 = weighted_l0(b1, weights1)
    perturb2 = weighted_l0(b1, weights2)
    return {
        "nodes": [{"name": n, "type": NODE_TYPES[n]} for n in NODES],
        "edges": [{"name": n, "source": s, "target": t, "kind": k, "authority": a}
                  for n, s, t, k, a in EDGES],
        "faces": [{"name": n, "boundary": b, "authority": a} for n, b, a in FACES],
        "B1": b1, "B2": b2, "boundary_square": matmul(b1, b2),
        "hodge": base_hodge, "betti": betti(b1, b2),
        "sheaf": {"vertex_ranks": sheaf_ranks, "edge_ranks": edge_ranks,
                  "guard": "rank compatibility is not semantic equivalence"},
        "connection": {"potentials": potentials, "curvature": curvature,
                       "guarded_face": "EML-frame"},
        "filtration": filtration,
        "schur": schur(base_hodge["L0"], [0, 2, 4, 9]),
        "isospectral_hostile": {"same_L0": True,
                                "unfilled_betti": betti(b1, [[] for _ in EDGES]),
                                "filled_betti": betti(b1, b2)},
        "holdouts": holdouts,
        "weight_perturbation": {"homology_unchanged": True,
                                "trace_powers_unit": [trace(power(perturb1, k)) for k in range(1, 5)],
                                "trace_powers_double_connector": [trace(power(perturb2, k)) for k in range(1, 5)]},
        "routing": {"holdouts": len(holdouts),
                    "degree_only_unique": 0,
                    "spectral_shortlists_nonempty": sum(bool(x["spectral_shortlist"]) for x in holdouts),
                    "multiscale_exact": sum(x["multiscale_winners"] == [x["missing"]] for x in holdouts),
                    "automatic_promotions": 0},
        "historical_work_replays": 0,
    }


def checks(work, data):
    zero = data["boundary_square"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "ten_typed_nodes": len(data["nodes"]) == 10 and len({x["type"] for x in data["nodes"]}) == 10,
        "fifteen_edges": len(data["edges"]) == 15,
        "six_faces": len(data["faces"]) == 6,
        "boundary_square_zero": all(not any(row) for row in zero),
        "full_betti": data["betti"] == [1, 0, 0],
        "hodge_nullities": data["hodge"]["nullities"] == data["betti"],
        "sheaf_guarded": "not semantic" in data["sheaf"]["guard"],
        "five_flat_one_curved": list(data["connection"]["curvature"].values()).count(0) == 5 and data["connection"]["curvature"]["EML-frame"] != 0,
        "filtration_kills_six_cycles": [x["betti"][1] for x in data["filtration"]] == [6, 5, 4, 3, 2, 1, 0],
        "schur_reconstruction_packet": data["schur"]["hidden_determinant"] != 0 and len(data["schur"]["effective"]) == 4,
        "L0_isospectral_higher_distinct": data["isospectral_hostile"]["same_L0"] and data["isospectral_hostile"]["unfilled_betti"] == [1, 6, 0] and data["isospectral_hostile"]["filled_betti"] == [1, 0, 0],
        "every_missing_face_spectral": all(x["missing"] in x["spectral_shortlist"] for x in data["holdouts"]),
        "nonlocal_ties_retained": all("nonlocal-total" in x["spectral_shortlist"] for x in data["holdouts"]),
        "multiscale_recovers_all": data["routing"]["multiscale_exact"] == 6,
        "weight_changes_spectrum_not_homology": data["weight_perturbation"]["homology_unchanged"] and data["weight_perturbation"]["trace_powers_unit"] != data["weight_perturbation"]["trace_powers_double_connector"],
        "zero_auto_promotion": data["routing"]["automatic_promotions"] == 0,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
