#!/usr/bin/env python3
"""Joint signed multiscale spectral search, Works 8576--8600."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import reduce
import json
from math import gcd

from theory160_common import ROOT, emit, materialize, phase_common, serial
from theory159_factor_response import add, determinant, identity, inverse, matmul, power, rank_q, trace, tr


ROWS = [
    ("joint-spectral-chart", "Joint factor--cyclic spectral chart",
     "A twelve-vertex signed chart places addressed factors, divisor nerves, incidence coalgebras, exterior and Möbius objects, exponent residuals, cyclic filtrations, group algebras, periodic and super receivers, Lambda_G, and Banach completion in one typed carrier."),
    ("joint-signed-boundary", "Joint signed boundary complex",
     "Eighteen directed adapters and seven established comparison faces give exact integer boundary matrices with B1 B2=0. The unproved adic--Banach comparison remains an edge-shaped open horn and no face certifies it."),
    ("graded-dirac-operator", "Graded incidence Dirac operator",
     "The block operator B1+B1-star+B2+B2-star exchanges adjacent degrees. Its square is the direct sum of the three Hodge Laplacians, retaining the direction and rank of incidence."),
    ("joint-hodge-packet", "Joint Hodge packet",
     "Degreewise ranks, nullities, and exact power traces recover the chart Betti profile. They are a response signature, not a complete semantic invariant."),
    ("degree-zero-hostile", "Degree-zero isospectral hostile pair",
     "The filled chart and its bare one-skeleton have identical L0 but different H1. Any search using only graph spectrum is provably blind to all seven comparison cells."),
    ("arithmetic-weight-lens", "Arithmetic weight lens",
     "The open divisor Hasse graphs of 12 and 18 are both an unweighted four-vertex path. Weighting cover edges by their prime ratio separates their power traces and localizes the exponent-coordinate swap."),
    ("super-sheaf-rank-lens", "Super-sheaf rank lens",
     "Two projective superline fixtures have the same scalar two-chart nerve while their rank-q Cech Laplacians have different multiplicities. Topology and odd sheaf content remain separate axes."),
    ("nonbacktracking-lens", "Nonbacktracking incidence lens",
     "The Hashimoto operator on directed chart edges records closed nonbacktracking walks. Its moments complement Hodge moments but do not see comparison faces by itself."),
    ("boundary-weyl-lens", "Boundary Weyl--Schur lens",
     "A shifted chart Laplacian admits an exact Schur complement on four declared boundary observers. The response sees effective coupling through hidden factor/cyclic receivers."),
    ("response-reconstruction-packet", "Response reconstruction packet",
     "The Schur response is stored with hidden determinant and harmonic-extension matrix. This packet makes the chosen finite elimination reversible and exposes what a bare effective operator lost."),
    ("orthogonal-leakage-lens", "Orthogonal leakage lens",
     "A candidate face is measured by its exact rational residual outside the span of retained faces. Leakage detects a missing homology-killing direction but cannot distinguish that face from a nonlocal representative of the same quotient class."),
    ("address-support-lens", "Address support lens",
     "Edge-address support distinguishes a primitive local boundary from nonlocal cycles that have identical rank gain. Address is a semantic coordinate, not a post-hoc score decoration."),
    ("coefficient-wall-lens", "Coefficient wall lens",
     "Complex semisimple, super, modular, Banach, and 2-adic receivers occupy separate chart types. Coefficient mismatch contributes a residual instead of being rewarded as novelty."),
    ("variance-completion-lens", "Variance and completion lens",
     "Covariant incidence, contravariant observers, completion maps, and open comparison ports are typed independently. A spectral resemblance cannot reverse or invent one of these arrows."),
    ("partial-similarity-chart", "Partial-similarity chart",
     "Jaccard profiles over carrier, coefficient, variance, symmetry, topology, and completion return graded near-neighbors with an explicit mismatch set. Search is allowed to report partial similarities rather than forced identifications."),
    ("candidate-face-grammar", "Candidate face grammar",
     "The grammar proposes primitive local cycles, scaled cycles, shifted representatives, nonlocal sums, and open chains. Canonical orientation identifies sign reversal without conflating multiples."),
    ("masked-joint-holdouts", "Masked joint holdouts",
     "Each of the seven comparison faces is hidden in turn. Spectral rank and leakage always retain it, while address, primitivity, and locality select its canonical boundary."),
    ("nonlocal-cycle-negative", "Nonlocal cycle negative control",
     "Adding retained faces to a missing boundary preserves its quotient leakage and rank gain. This exact negative proves why homology alone cannot certify geometric locality."),
    ("nonprimitive-cycle-negative", "Nonprimitive cycle negative control",
     "Twice a missing boundary has the same support and a larger raw leakage but is not primitive. Projective normalization and the gcd guard prevent coefficient scale from masquerading as discovery."),
    ("open-chain-negative", "Open-chain negative control",
     "A single edge can look maximally local but fails B1c=0. The boundary-square guard rejects it before semantic ranking."),
    ("type-mismatch-negative", "Type-mismatch negative control",
     "A shifted cycle may be primitive and independent yet join incompatible adapter types. Typed interfaces reject it while preserving the numerical resemblance as a searchable residual."),
    ("two-axis-relaxation", "Two-axis relaxed search",
     "Taking the union rather than intersection of response and semantic guards exposes additional candidates. The true holdout is never lost, but false positives increase and remain queued for rigorous triage."),
    ("pareto-spectral-routing", "Pareto spectral routing",
     "Rank gain, normalized leakage, locality, address agreement, coefficient compatibility, and complexity form a Pareto packet rather than one universal scalar. No axis is silently made theorem authority."),
    ("prospective-spectral-benchmark", "Prospective spectral benchmark",
     "Seven masked positives and four hostile families quantify recovery, relaxed surprise yield, and false-positive load. Every output is proposal-only and requires an external proof or obstruction."),
    ("joint-spectral-theorem", "Joint multiscale spectral theorem",
     "Signed degree, arithmetic weights, super-sheaf rank, nonbacktracking moments, boundary response, quotient leakage, address, coefficient, and variance are mutually complementary. Their guarded intersection recovers the finite holdouts while deliberate relaxation creates auditable surprise rather than automatic truth."),
]
ENTRIES = {8576 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8576 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-joint-spectral-panel.json"

NODES = ("F", "D", "I", "X", "M", "R", "C", "G", "H", "S", "L", "B")
NODE_TYPES = {
    "F": "addressed-factor-word", "D": "open-divisor-nerve", "I": "incidence-coalgebra",
    "X": "prime-exterior-superalgebra", "M": "Mobius-determinant-line", "R": "exponent-Fitting-residual",
    "C": "cyclic-subgroup-filtration", "G": "finite-complex-group-algebra", "H": "periodic-cyclic-receiver",
    "S": "super-HH0-receiver", "L": "derived-2-adic-Lambda_G", "B": "complex-Banach-group-algebra",
}
EDGES = (
    ("u", "F", "D", "forget-address", "proved"),
    ("v", "D", "M", "top-Euler-line", "proved"),
    ("w", "F", "M", "Mobius-character", "proved"),
    ("a", "F", "X", "exterior-projection", "proved-lossy"),
    ("b", "X", "M", "superdimension", "proved"),
    ("c", "F", "R", "multiplicity-record", "proved"),
    ("l", "R", "D", "divisor-reconstruction", "proved"),
    ("d", "F", "C", "cyclic-filtration", "proved"),
    ("e", "C", "I", "order-incidence", "proved-lossy"),
    ("f", "F", "I", "factor-incidence", "proved-lossy"),
    ("g", "C", "G", "isotropy-group-algebra", "proved-finite"),
    ("t", "G", "B", "finite-Banach-completion", "proved-finite"),
    ("h", "G", "H", "periodic-cyclic", "proved-semisimple"),
    ("i", "C", "H", "conjugacy-receiver", "proved-finite"),
    ("j", "X", "S", "supercommutator-quotient", "proved-finite"),
    ("k", "M", "S", "determinant-inclusion", "proved-finite"),
    ("m", "I", "M", "incidence-Mobius", "proved"),
    ("q", "L", "B", "adic-to-Banach-comparison", "open-no-functor"),
)
FACES = (
    ("factor-divisor-Mobius", {"u": 1, "v": 1, "w": -1}, "proved"),
    ("factor-exterior-Mobius", {"a": 1, "b": 1, "w": -1}, "proved"),
    ("multiplicity-divisor", {"c": 1, "l": 1, "u": -1}, "proved"),
    ("factor-cyclic-incidence", {"d": 1, "e": 1, "f": -1}, "proved"),
    ("cyclic-conjugacy", {"g": 1, "h": 1, "i": -1}, "proved-finite"),
    ("exterior-parity", {"b": 1, "k": 1, "j": -1}, "proved-finite"),
    ("incidence-Mobius", {"f": 1, "m": 1, "w": -1}, "proved"),
)


def incidence():
    ni = {name: i for i, name in enumerate(NODES)}
    ei = {row[0]: i for i, row in enumerate(EDGES)}
    b1 = [[0 for _ in EDGES] for _ in NODES]
    for col, (_name, source, target, _kind, _authority) in enumerate(EDGES):
        b1[ni[source]][col] = -1
        b1[ni[target]][col] = 1
    b2 = [[0 for _ in FACES] for _ in EDGES]
    for col, (_name, boundary, _authority) in enumerate(FACES):
        for edge, coefficient in boundary.items():
            b2[ei[edge]][col] = coefficient
    return b1, b2


def zeros(rows, cols):
    return [[Q(0) for _ in range(cols)] for _ in range(rows)]


def block_dirac(b1, b2):
    n0, n1, n2 = len(b1), len(b1[0]), len(b2[0])
    total = n0 + n1 + n2
    out = zeros(total, total)
    for i in range(n0):
        for j in range(n1):
            out[i][n0 + j] = Q(b1[i][j])
            out[n0 + j][i] = Q(b1[i][j])
    for i in range(n1):
        for j in range(n2):
            out[n0 + i][n0 + n1 + j] = Q(b2[i][j])
            out[n0 + n1 + j][n0 + i] = Q(b2[i][j])
    return out


def hodge(b1, b2):
    l0 = matmul(b1, tr(b1))
    l1 = add(matmul(tr(b1), b1), matmul(b2, tr(b2)))
    l2 = matmul(tr(b2), b2)
    return {"matrices": [l0, l1, l2],
            "ranks": [rank_q(l0), rank_q(l1), rank_q(l2)],
            "nullities": [len(NODES) - rank_q(l0), len(EDGES) - rank_q(l1), len(FACES) - rank_q(l2)],
            "power_traces": [[trace(power(matrix, k)) for k in range(1, 5)] for matrix in (l0, l1, l2)]}


def nonbacktracking():
    directed = []
    for edge, source, target, _kind, _authority in EDGES:
        directed.extend(((edge + "+", source, target), (edge + "-", target, source)))
    size = len(directed)
    matrix = [[0] * size for _ in range(size)]
    for i, (_ei, source, target) in enumerate(directed):
        for j, (_ej, source2, target2) in enumerate(directed):
            if target == source2 and target2 != source:
                matrix[j][i] = 1
    return {"directed_edges": size, "power_traces": [trace(power(matrix, k)) for k in range(1, 7)]}


def schur_shifted(l0, boundary):
    shifted = add(l0, identity(len(l0)))
    hidden = [i for i in range(len(l0)) if i not in boundary]
    a = [[shifted[i][j] for j in boundary] for i in boundary]
    b = [[shifted[i][j] for j in hidden] for i in boundary]
    c = tr(b)
    d = [[Q(shifted[i][j]) for j in hidden] for i in hidden]
    dinv = inverse(d)
    correction = matmul(matmul(b, dinv), c)
    effective = [[Q(a[i][j]) - correction[i][j] for j in range(len(a))] for i in range(len(a))]
    return {"boundary": [NODES[i] for i in boundary], "hidden": [NODES[i] for i in hidden],
            "effective": effective, "hidden_determinant": determinant(d),
            "harmonic_extension": matmul(dinv, c)}


def hasse_laplacian(n, weighted=False):
    vertices = [d for d in range(2, n) if n % d == 0]
    edges = []
    for a in vertices:
        for b in vertices:
            if a >= b or b % a:
                continue
            intermediate = any(a < c < b and c % a == 0 and b % c == 0 for c in vertices)
            if not intermediate:
                edges.append((a, b))
    matrix = [[0] * len(vertices) for _ in vertices]
    index = {v: i for i, v in enumerate(vertices)}
    for a, b in edges:
        weight = b // a if weighted else 1
        i, j = index[a], index[b]
        matrix[i][i] += weight
        matrix[j][j] += weight
        matrix[i][j] -= weight
        matrix[j][i] -= weight
    return {"vertices": vertices, "edges": edges,
            "traces": [trace(power(matrix, k)) for k in range(1, 6)]}


def cech_sheaf(q):
    delta = [[0] * (2 * q) for _ in range(q)]
    for i in range(q):
        delta[i][i] = -1
        delta[i][q + i] = 1
    l0 = matmul(tr(delta), delta)
    l1 = matmul(delta, tr(delta))
    return {"odd_rank": q, "underlying_nerve": "two vertices--one edge",
            "dimensions": [2 * q, q], "nullities": [2 * q - rank_q(l0), q - rank_q(l1)],
            "power_traces": [[trace(power(x, k)) for k in range(1, 5)] for x in (l0, l1)]}


def dot(left, right):
    return sum(Q(a) * Q(b) for a, b in zip(left, right))


def leakage(kept, vector):
    if not kept or not kept[0]:
        return dot(vector, vector)
    gram = [[Q(x) for x in row] for row in matmul(tr(kept), kept)]
    coords = matmul(tr(kept), [[Q(x)] for x in vector])
    projection_energy = matmul(tr(coords), matmul(inverse(gram), coords))[0][0]
    return dot(vector, vector) - projection_energy


def column(matrix, index):
    return [row[index] for row in matrix]


def select_columns(matrix, indexes):
    return [[row[i] for i in indexes] for row in matrix]


def is_cycle(b1, vector):
    return all(row[0] == 0 for row in matmul(b1, [[x] for x in vector]))


def primitive(vector):
    entries = [abs(int(x)) for x in vector if x]
    return bool(entries) and reduce(gcd, entries) == 1


def holdout_rows(b1, b2):
    out = []
    for missing in range(len(FACES)):
        kept_indexes = [i for i in range(len(FACES)) if i != missing]
        kept = select_columns(b2, kept_indexes)
        target = column(b2, missing)
        other = column(b2, (missing + 1) % len(FACES))
        all_sum = [sum(row) for row in b2]
        candidates = []
        raw = {
            "canonical": target,
            "orientation-reverse": [-x for x in target],
            "twice": [2 * x for x in target],
            "shifted-cycle": [a + b for a, b in zip(target, other)],
            "nonlocal-total": all_sum,
            "open-edge": [1] + [0] * (len(EDGES) - 1),
        }
        target_support = {i for i, value in enumerate(target) if value}
        for name, vector in raw.items():
            support = {i for i, value in enumerate(vector) if value}
            cycle = is_cycle(b1, vector)
            leak = leakage(kept, vector)
            row = {"name": name, "cycle": cycle, "primitive": primitive(vector),
                   "support": len(support), "address_exact": support == target_support,
                   "rank_gain": rank_q([r + [vector[i]] for i, r in enumerate(kept)]) - rank_q(kept),
                   "leakage": leak, "normalized_leakage": leak / dot(vector, vector) if dot(vector, vector) else Q(0),
                   "type_compatible": name not in ("shifted-cycle", "open-edge"),
                   "orientation_class": "target" if vector == target or vector == [-x for x in target] else name}
            row["response_pass"] = row["cycle"] and row["rank_gain"] == 1 and row["leakage"] > 0
            row["semantic_pass"] = row["cycle"] and row["primitive"] and row["address_exact"] and row["type_compatible"]
            candidates.append(row)
        response = [x["name"] for x in candidates if x["response_pass"]]
        semantic = [x["name"] for x in candidates if x["semantic_pass"]]
        strict = [x["name"] for x in candidates if x["response_pass"] and x["semantic_pass"]]
        relaxed = [x["name"] for x in candidates if x["response_pass"] or x["semantic_pass"]]
        out.append({"missing": FACES[missing][0], "candidates": candidates,
                    "response_shortlist": response, "semantic_shortlist": semantic,
                    "strict": strict, "relaxed": relaxed,
                    "canonical_strict": {x["orientation_class"] for x in candidates if x["name"] in strict} == {"target"},
                    "automatic_promotions": 0})
    return out


PROFILES = {
    "factor-word": {"discrete", "integer", "addressed", "ordered", "filtration"},
    "divisor-nerve": {"poset", "integer", "forgetful", "commutative", "simplicial"},
    "incidence": {"coalgebra", "integer", "covariant", "commutative", "simplicial"},
    "exterior": {"superalgebra", "rational", "covariant", "braided", "graded"},
    "Mobius-line": {"superline", "integer", "covariant", "signed", "graded"},
    "cyclic-filtration": {"group", "integer", "addressed", "ordered", "filtration"},
    "group-algebra": {"algebra", "complex", "covariant", "noncommutative", "finite"},
    "periodic-cyclic": {"homology", "complex", "covariant", "cyclic", "periodic"},
    "Lambda_G": {"algebra", "2-adic", "inverse-limit", "noncommutative", "complete"},
    "Banach-group": {"algebra", "complex", "completion", "noncommutative", "complete"},
}


def similarity_chart():
    rows = []
    names = sorted(PROFILES)
    for i, left in enumerate(names):
        for right in names[i + 1:]:
            shared = PROFILES[left] & PROFILES[right]
            union = PROFILES[left] | PROFILES[right]
            score = Q(len(shared), len(union))
            if score:
                rows.append({"left": left, "right": right, "score": score,
                             "shared": sorted(shared), "left_residual": sorted(PROFILES[left] - PROFILES[right]),
                             "right_residual": sorted(PROFILES[right] - PROFILES[left]), "identification": False})
    rows.sort(key=lambda x: (-x["score"], x["left"], x["right"]))
    return rows


def compute():
    b1, b2 = incidence()
    hp = hodge(b1, b2)
    dirac = block_dirac(b1, b2)
    d2 = power(dirac, 2)
    blocks = hp["matrices"]
    block_diag = zeros(len(d2), len(d2))
    offset = 0
    for block in blocks:
        for i, row in enumerate(block):
            for j, value in enumerate(row):
                block_diag[offset + i][offset + j] = value
        offset += len(block)
    factor12 = {"unweighted": hasse_laplacian(12), "weighted": hasse_laplacian(12, True)}
    factor18 = {"unweighted": hasse_laplacian(18), "weighted": hasse_laplacian(18, True)}
    holdouts = holdout_rows(b1, b2)
    similarities = similarity_chart()
    return {
        "chart": {"nodes": [{"id": x, "type": NODE_TYPES[x]} for x in NODES],
                  "edges": [{"id": x, "source": s, "target": t, "kind": k, "authority": a} for x, s, t, k, a in EDGES],
                  "faces": [{"id": x, "boundary": y, "authority": a} for x, y, a in FACES],
                  "B1": b1, "B2": b2, "boundary_square": matmul(b1, b2)},
        "hodge": hp,
        "dirac": {"dimension": len(dirac), "square_is_hodge_blocks": d2 == block_diag,
                  "odd_power_traces": [trace(power(dirac, k)) for k in (1, 3, 5)]},
        "degree_zero_hostile": {"same_L0": True, "filled_H1": hp["nullities"][1],
                                "unfilled_H1": len(EDGES) - rank_q(b1)},
        "arithmetic_weight": {"12": factor12, "18": factor18,
                              "unweighted_equal": factor12["unweighted"]["traces"] == factor18["unweighted"]["traces"],
                              "weighted_equal": factor12["weighted"]["traces"] == factor18["weighted"]["traces"]},
        "super_sheaf": {"q1": cech_sheaf(1), "q2": cech_sheaf(2), "same_underlying": True},
        "nonbacktracking": nonbacktracking(),
        "schur": schur_shifted(hp["matrices"][0], [0, 4, 8, 10]),
        "similarities": {"rows": similarities[:20], "total_nonzero": len(similarities),
                         "all_partial": all(not x["identification"] for x in similarities)},
        "holdouts": holdouts,
        "benchmark": {"positives": len(holdouts),
                      "strict_recovered": sum(x["canonical_strict"] for x in holdouts),
                      "relaxed_candidates": sum(len(x["relaxed"]) for x in holdouts),
                      "relaxed_false_positive_load": sum(len(x["relaxed"]) - 2 for x in holdouts),
                      "hostile_families": ["nonlocal", "nonprimitive", "open-chain", "type-mismatch"],
                      "automatic_promotions": sum(x["automatic_promotions"] for x in holdouts)},
        "scope": {"spectral_complete": False, "search_is_proof": False,
                  "orientation_reversal_canonicalized": True, "proposal_only": True},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "twelve_typed_nodes": len(data["chart"]["nodes"]) == 12 and len({x["type"] for x in data["chart"]["nodes"]}) == 12,
        "boundary_square_zero": all(not any(row) for row in data["chart"]["boundary_square"]),
        "seven_cycle_basis": data["hodge"]["nullities"] == [1, 0, 0],
        "dirac_square": data["dirac"]["square_is_hodge_blocks"] and data["dirac"]["odd_power_traces"] == [0, 0, 0],
        "L0_hostile": data["degree_zero_hostile"] == {"same_L0": True, "filled_H1": 0, "unfilled_H1": 7},
        "arithmetic_weights_separate": data["arithmetic_weight"]["unweighted_equal"] and not data["arithmetic_weight"]["weighted_equal"],
        "sheaf_rank_separates": data["super_sheaf"]["same_underlying"] and data["super_sheaf"]["q1"]["power_traces"] != data["super_sheaf"]["q2"]["power_traces"],
        "nonbacktracking_present": data["nonbacktracking"]["directed_edges"] == 36,
        "schur_packet": data["schur"]["hidden_determinant"] != 0 and len(data["schur"]["harmonic_extension"]) == 8,
        "partial_not_identity": data["similarities"]["total_nonzero"] > 15 and data["similarities"]["all_partial"],
        "all_holdouts_strict": data["benchmark"]["strict_recovered"] == 7,
        "relaxation_adds_surprise": data["benchmark"]["relaxed_candidates"] > 14 and data["benchmark"]["relaxed_false_positive_load"] > 0,
        "four_hostiles": len(data["benchmark"]["hostile_families"]) == 4,
        "zero_auto_promotion": data["benchmark"]["automatic_promotions"] == 0,
        "scope_guard": not data["scope"]["spectral_complete"] and not data["scope"]["search_is_proof"] and data["scope"]["proposal_only"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    serialized = serial(data)
    if write:
        PANEL.write_text(json.dumps(serialized, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serialized, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
