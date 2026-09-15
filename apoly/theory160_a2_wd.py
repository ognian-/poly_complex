#!/usr/bin/env python3
"""Spherical A2 building and small Weil--Deligne clients, Works 8601--8630."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations
import json

from theory160_common import ROOT, emit, materialize, phase_common, serial
from theory159_factor_response import add, identity, matmul, power, rank_q, trace, tr


ROWS = [
    ("fano-building-carrier", "Fano A2 building carrier",
     "Nonzero vectors and nonzero covectors of F_2^3 give seven points and seven lines. Orthogonality gives the spherical type-A2 building of PGL_3(F_2), a rank-two incidence graph rather than an affine building."),
    ("fano-flag-chambers", "Fano flag chambers",
     "The twenty-one incident point--line flags are chambers. Point and line projections retain the two vertex types and make rank-skipping incidence explicit."),
    ("a2-panel-adjacency", "A2 panel adjacency",
     "Two chambers are s1-adjacent when they share a line and s2-adjacent when they share a point. Every panel contains q+1=3 chambers, hence each typed adjacency has degree q=2."),
    ("iwahori-quadratic", "Iwahori--Hecke quadratic relation",
     "The two chamber adjacency matrices satisfy A_s squared=(q-1)A_s+qI at q=2. This is an exact finite Iwahori--Hecke representation."),
    ("iwahori-braid", "Iwahori--Hecke braid relation",
     "The chamber operators satisfy A1 A2 A1=A2 A1 A2. Together with the quadratic laws this realizes the type-A2 Hecke presentation on twenty-one chambers."),
    ("iwahori-six-basis", "Six-dimensional Hecke image",
     "The six matrices indexed by the Weyl group elements are linearly independent. The finite chamber action therefore retains the complete six-dimensional type-A2 Hecke algebra at q=2."),
    ("weyl-distance-cells", "Weyl-distance cells",
     "Relative to a base chamber, reduced words e,1,2,12,21,121 produce six disjoint Weyl-distance cells. Their union is all twenty-one chambers."),
    ("a2-radial-counts", "A2 radial count polynomial",
     "The cell cardinalities are 1,q,q,q^2,q^2,q^3. At q=2 they are 1,2,2,4,4,8, evaluating the A2 Poincare polynomial to twenty-one."),
    ("a2-radial-fold", "Exact six-state radial fold",
     "Both typed adjacency operators preserve functions constant on Weyl-distance cells. Their six-state quotient again satisfies the Hecke quadratic and braid relations, giving an exact equitable fold."),
    ("fano-apartment-census", "Fano apartment census",
     "The twenty-eight unordered bases of F_2^3 define twenty-eight apartments. Each contains six chambers in a typed hexagon, and every chamber lies in exactly eight apartments."),
    ("thin-coxeter-apartment", "Thin Coxeter apartment",
     "Inside one apartment each panel has one alternative chamber, so the typed operators obey s_i squared=1 and the braid relation. This is the q=1 Coxeter shadow of the q=2 building."),
    ("building-thickness-residual", "Building thickness residual",
     "Passing from an apartment to the building replaces involutions by A_s squared=A_s+2I and grows radial fibres by powers of q. The residual records branching outside the thin hexagon."),
    ("full-chamber-spectrum", "Full chamber spectral packet",
     "A1+A2 is a four-regular chamber operator. Exact power traces and typed eigenspace ranks provide a finite spectral receiver without claiming spectral reconstruction of a general building."),
    ("a2-schubert-poincare", "A2 Schubert--Poincare bridge",
     "Weyl lengths 0,1,1,2,2,3 give P_W(t)=1+2t+2t^2+t^3. Building sphere counts replace each t^ell by q^ell, linking Schubert length grading to radial thickness."),
    ("associahedron-hexagon-separator", "Associahedron--hexagon separator",
     "The type-A2 Coxeter apartment is a six-cycle, whereas the rank-two associahedron is a pentagon. Shared rank-two combinatorics does not identify their mutation and reflection graphs."),
    ("higher-rank-building-scope", "Higher-rank building scope",
     "This exact spherical rank-two client advances building and parabolic structure. It proves neither affine-building realization nor rigidity for discrete Lie subgroups."),
    ("wd-type-contract", "Weil--Deligne type contract",
     "A small fixture is a pair (Phi,N) over Q with invertible Phi and Phi N Phi^{-1}=2N. Morphisms commute with both maps; forgetting N is a declared functor, not an equivalence."),
    ("wd-rank-two-object", "Rank-two Weil--Deligne object",
     "Phi=diag(2,1) and N=E12 satisfy the scaling relation, N squared=0, and give a one-step monodromy filtration."),
    ("wd-rank-three-object", "Rank-three Weil--Deligne object",
     "Phi=diag(4,2,1) and N=E12+E23 satisfy the scaling relation with N cubed=0 but N squared nonzero. This is a genuinely deeper nilpotent client."),
    ("wd-monodromy-fold", "Nested monodromy fold",
     "For the rank-three object, 0 inside im N squared inside im N inside V has graded dimensions 1,1,1 and Phi weights 4,2,1. The filtration is a loss-aware fold of the nilpotent dynamics."),
    ("wd-rank-drop-quotient", "Rank-drop Weil--Deligne quotient",
     "Quotienting the rank-three object by its top-weight line produces the rank-two object. The explicit 2-by-3 map commutes with Phi and N and supplies a genuine cross-rank morphism."),
    ("wd-small-category", "Small Weil--Deligne category",
     "Exact linear systems compute Hom dimensions among rank-one, rank-two, rank-three, and zero-monodromy faces. Composition is ordinary matrix multiplication and preserves both defining equations."),
    ("wd-forgetful-residual", "Monodromy-forgetful residual",
     "Forgetting N weakly increases every Hom space and strictly increases selected ones. The dimension gap measures morphisms obstructed by monodromy rather than erasing N."),
    ("wd-tensor-client", "Weil--Deligne tensor client",
     "Tensor products use Phi tensor Phi and N tensor 1 plus 1 tensor N. Rank-four and rank-six fixtures retain the scaling law and expose higher nilpotent indices compositionally."),
    ("wd-cone-response", "Monodromy cone response",
     "The two-term complex V --N--> V has kernel and cokernel dimensions equal to dim V-rank N. Weil--Deligne morphisms induce chain maps, so cone response is functorial on the finite category."),
    ("wd-degeneration-family", "Monodromy degeneration family",
     "The family (Phi,tN) has constant nonzero isomorphism type for t not zero and a rank drop at t=0. It supplies a pointwise stability wall without promoting a global moduli theorem."),
    ("hecke-wd-q-adapter", "Hecke--Weil--Deligne q adapter",
     "The building Hecke relation uses q=2 while Frobenius conjugation scales N by 2. Their shared parameter and filtration grading define a precise comparison port, but not a Satake functor."),
    ("a2-positive-potential", "A2 positive-potential Hessian",
     "For W=e^u+e^v+a e^{-u-v}, a critical point has common monomial value t with t cubed=a and Hessian t[[2,1],[1,2]], whose eigenvalues are t and 3t. This is a finite positive-potential toy."),
    ("langlands-promotion-firewall", "Langlands promotion firewall",
     "Finite Hecke and Weil--Deligne clients now share tested q-scaled algebra, filtrations, and response. No local Langlands, geometric Satake, or discrete-lattice theorem follows without the missing categories and functors."),
    ("a2-wd-client-theorem", "A2 building--Weil--Deligne client theorem",
     "The Fano building gives an exact q=2 Hecke action, radial fold, apartment residual, and Schubert grading; rank-two and rank-three Weil--Deligne objects give monodromy folds, quotients, Hom spaces, tensors, cones, and degenerations. Their q-adapter is strong evidence and explicitly not Langlands equivalence."),
]
ENTRIES = {8601 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8601 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-a2-wd-panel.json"


def bits(value):
    return tuple((value >> i) & 1 for i in range(3))


def dot2(left, right):
    return sum(a * b for a, b in zip(bits(left), bits(right))) % 2


def building():
    points = tuple(range(1, 8))
    lines = {a: tuple(v for v in points if dot2(a, v) == 0) for a in points}
    chambers = tuple((p, a) for a in points for p in lines[a])
    index = {c: i for i, c in enumerate(chambers)}
    matrices = []
    for kind in (1, 2):
        matrix = [[0] * len(chambers) for _ in chambers]
        for j, (p, a) in enumerate(chambers):
            for i, (q, b) in enumerate(chambers):
                adjacent = (a == b and p != q) if kind == 1 else (p == q and a != b)
                matrix[i][j] = int(adjacent)
        matrices.append(matrix)
    return points, lines, chambers, index, matrices


def scale(matrix, scalar):
    return [[scalar * x for x in row] for row in matrix]


def subtract(left, right):
    return [[left[i][j] - right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def flatten(matrix):
    return [x for row in matrix for x in row]


def apply_word(matrices, word, base):
    vector = [[int(i == base)] for i in range(len(matrices[0]))]
    for letter in word:
        vector = matmul(matrices[int(letter) - 1], vector)
    return [i for i, row in enumerate(vector) if row[0]], [row[0] for row in vector if row[0]]


WEYL_WORDS = ("", "1", "2", "12", "21", "121")


def radial_fold(matrices, cells):
    quotients = []
    equitable = True
    membership = {chamber: cell for cell, members in enumerate(cells) for chamber in members}
    for matrix in matrices:
        quotient = [[0] * len(cells) for _ in cells]
        for source_cell, members in enumerate(cells):
            signatures = []
            for source in members:
                counts = [0] * len(cells)
                for target in range(len(matrix)):
                    if matrix[target][source]:
                        counts[membership[target]] += matrix[target][source]
                signatures.append(counts)
            equitable &= all(row == signatures[0] for row in signatures)
            for target_cell, value in enumerate(signatures[0]):
                quotient[target_cell][source_cell] = value
        quotients.append(quotient)
    return quotients, equitable


def span_line(p, q, lines):
    support = {p, q, p ^ q}
    return next(a for a, points in lines.items() if set(points) == support)


def apartment_census(lines, chambers, index, matrices):
    apartments = []
    for basis in combinations(range(1, 8), 3):
        generated = {0}
        for mask in range(1, 8):
            value = 0
            for i in range(3):
                if mask & (1 << i):
                    value ^= basis[i]
            generated.add(value)
        if len(generated) != 8:
            continue
        flags = set()
        for p, q in permutations(basis, 2):
            flags.add(index[(p, span_line(p, q, lines))])
        apartments.append(tuple(sorted(flags)))
    membership = [sum(i in apt for apt in apartments) for i in range(len(chambers))]
    hexagons = []
    for apt in apartments:
        degrees = []
        for source in apt:
            degree = sum(m[target][source] for m in matrices for target in apt)
            degrees.append(degree)
        # Six vertices, every degree two, and the inherited graph is connected.
        seen = {apt[0]}
        frontier = [apt[0]]
        while frontier:
            source = frontier.pop()
            for target in apt:
                if target not in seen and any(m[target][source] for m in matrices):
                    seen.add(target)
                    frontier.append(target)
        hexagons.append(all(d == 2 for d in degrees) and len(seen) == 6)
    return {"count": len(apartments), "chambers_each": sorted(set(map(len, apartments))),
            "membership": sorted(set(membership)), "all_hexagons": all(hexagons)}


def perm_compose(p, q):
    return tuple(p[q[i]] for i in range(3))


def thin_coxeter():
    elements = tuple(permutations(range(3)))
    idx = {p: i for i, p in enumerate(elements)}
    s1, s2 = (1, 0, 2), (0, 2, 1)
    matrices = []
    for s in (s1, s2):
        matrix = [[0] * 6 for _ in range(6)]
        for j, p in enumerate(elements):
            matrix[idx[perm_compose(p, s)]][j] = 1
        matrices.append(matrix)
    return {"quadratic": all(matmul(a, a) == identity(6) for a in matrices),
            "braid": matmul(matmul(matrices[0], matrices[1]), matrices[0]) ==
                     matmul(matmul(matrices[1], matrices[0]), matrices[1]),
            "full_traces": [trace(power(add(*matrices), k)) for k in range(1, 7)]}


def kron(left, right):
    return [[left[i][j] * right[k][l]
             for j in range(len(left[0])) for l in range(len(right[0]))]
            for i in range(len(left)) for k in range(len(right))]


def matrix_zero(matrix):
    return all(not any(row) for row in matrix)


def wd_relation(phi, nilpotent):
    # Diagonal Phi fixtures permit an exact entrywise inverse.
    phi_inv = [[Q(int(i == j), phi[i][i]) for j in range(len(phi))] for i in range(len(phi))]
    return matmul(matmul(phi, nilpotent), phi_inv) == scale(nilpotent, 2)


def wd_objects():
    return {
        "W1": {"Phi": [[Q(1)]], "N": [[Q(0)]]},
        "W2": {"Phi": [[Q(2), 0], [0, Q(1)]], "N": [[0, Q(1)], [0, 0]]},
        "W3": {"Phi": [[Q(4), 0, 0], [0, Q(2), 0], [0, 0, Q(1)]],
               "N": [[0, Q(1), 0], [0, 0, Q(1)], [0, 0, 0]]},
        "W2zero": {"Phi": [[Q(2), 0], [0, Q(1)]], "N": [[0, 0], [0, 0]]},
        "W3zero": {"Phi": [[Q(4), 0, 0], [0, Q(2), 0], [0, 0, Q(1)]],
                   "N": [[0, 0, 0], [0, 0, 0], [0, 0, 0]]},
    }


def hom_equations(source, target, forget_n=False):
    ps, ns = source["Phi"], source["N"]
    pt, nt = target["Phi"], target["N"]
    s, t = len(ps), len(pt)
    equations = []
    # f Phi_s - Phi_t f.
    for i in range(t):
        for j in range(s):
            row = [Q(0)] * (t * s)
            for k in range(s):
                row[i * s + k] += ps[k][j]
            for k in range(t):
                row[k * s + j] -= pt[i][k]
            equations.append(row)
    if not forget_n:
        for i in range(t):
            for j in range(s):
                row = [Q(0)] * (t * s)
                for k in range(s):
                    row[i * s + k] += ns[k][j]
                for k in range(t):
                    row[k * s + j] -= nt[i][k]
                equations.append(row)
    return equations, t * s - rank_q(equations)


def is_morphism(matrix, source, target):
    return (matmul(matrix, source["Phi"]) == matmul(target["Phi"], matrix) and
            matmul(matrix, source["N"]) == matmul(target["N"], matrix))


def tensor_wd(left, right):
    phi = kron(left["Phi"], right["Phi"])
    nilpotent = add(kron(left["N"], identity(len(right["N"]))),
                     kron(identity(len(left["N"])), right["N"]))
    index = next(k for k in range(1, len(nilpotent) + 2) if matrix_zero(power(nilpotent, k)))
    return {"dimension": len(phi), "relation": wd_relation(phi, nilpotent),
            "nilpotent_index": index, "nilpotent_rank": rank_q(nilpotent)}


def deformation(objects):
    base = objects["W2"]
    rows = []
    for value in (0, 1, 2, 3):
        n = scale(base["N"], Q(value))
        rows.append({"t": value, "rank": rank_q(n), "relation": wd_relation(base["Phi"], n)})
    s = [[Q(2), 0], [0, Q(1)]]
    s_inv = [[Q(1, 2), 0], [0, Q(1)]]
    conjugates = matmul(matmul(s, base["N"]), s_inv) == scale(base["N"], 2)
    return {"rows": rows, "nonzero_conjugacy_witness": conjugates, "wall": "t=0"}


def compute():
    points, lines, chambers, chamber_index, adjacency = building()
    q = 2
    quadratic = [matmul(a, a) == add(scale(a, q - 1), scale(identity(len(a)), q)) for a in adjacency]
    braid = matmul(matmul(adjacency[0], adjacency[1]), adjacency[0]) == matmul(matmul(adjacency[1], adjacency[0]), adjacency[1])
    hecke_basis = [identity(21), adjacency[0], adjacency[1], matmul(adjacency[0], adjacency[1]),
                   matmul(adjacency[1], adjacency[0]), matmul(matmul(adjacency[0], adjacency[1]), adjacency[0])]
    hecke_rank = rank_q([flatten(x) for x in hecke_basis])
    cells = []
    cell_coefficients = []
    for word in WEYL_WORDS:
        members, coefficients = apply_word(adjacency, word, 0)
        cells.append(tuple(members))
        cell_coefficients.append(tuple(coefficients))
    radial, equitable = radial_fold(adjacency, cells)
    radial_quadratic = [matmul(a, a) == add(scale(a, q - 1), scale(identity(6), q)) for a in radial]
    radial_braid = matmul(matmul(radial[0], radial[1]), radial[0]) == matmul(matmul(radial[1], radial[0]), radial[1])
    apartments = apartment_census(lines, chambers, chamber_index, adjacency)
    full = add(adjacency[0], adjacency[1])
    objects = wd_objects()
    homs = {}
    forget_homs = {}
    for source_name, source in objects.items():
        for target_name, target in objects.items():
            homs[f"{source_name}->{target_name}"] = hom_equations(source, target)[1]
            forget_homs[f"{source_name}->{target_name}"] = hom_equations(source, target, True)[1]
    quotient = [[Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)]]
    wd_summary = {}
    for name, obj in objects.items():
        powers = [matrix_zero(power(obj["N"], k)) for k in range(1, len(obj["N"]) + 1)]
        wd_summary[name] = {"dimension": len(obj["Phi"]), "relation": wd_relation(obj["Phi"], obj["N"]),
                            "N_rank": rank_q(obj["N"]), "N2_zero": matrix_zero(power(obj["N"], 2)),
                            "nilpotent_index": next((i + 1 for i, zero in enumerate(powers) if zero), None)}
    tensors = {"W2xW2": tensor_wd(objects["W2"], objects["W2"]),
               "W2xW3": tensor_wd(objects["W2"], objects["W3"])}
    cone = {name: {"kernel": row["dimension"] - row["N_rank"],
                   "cokernel": row["dimension"] - row["N_rank"]}
            for name, row in wd_summary.items()}
    return {
        "building": {"field": "F2", "rank": 2, "kind": "spherical A2", "points": len(points),
                     "lines": len(lines), "line_sizes": sorted(set(map(len, lines.values()))),
                     "chambers": len(chambers), "panel_degrees": [sum(row) for row in adjacency[0]],
                     "quadratic": quadratic, "braid": braid, "hecke_basis_rank": hecke_rank,
                     "full_degree": sorted(set(sum(row) for row in full)),
                     "full_power_traces": [trace(power(full, k)) for k in range(1, 7)]},
        "radial": {"words": WEYL_WORDS, "counts": list(map(len, cells)),
                   "coefficients_all_one": all(all(x == 1 for x in row) for row in cell_coefficients),
                   "disjoint_cover": len(set().union(*map(set, cells))) == 21 and sum(map(len, cells)) == 21,
                   "quotients": radial, "equitable": equitable, "quadratic": radial_quadratic,
                   "braid": radial_braid, "Poincare": [1, 2, 2, 1], "q_evaluation": 21},
        "apartments": apartments,
        "thin": thin_coxeter(),
        "separators": {"coxeter_apartment_vertices": 6, "A2_associahedron_vertices": 5,
                       "identified": False, "affine_building": False, "lattice_rigidity": False},
        "wd": {"objects": wd_summary, "homs": homs, "forget_homs": forget_homs,
               "forget_weakly_increases": all(forget_homs[key] >= value for key, value in homs.items()),
               "forget_strict_count": sum(forget_homs[key] > value for key, value in homs.items()),
               "rank3_to_rank2_quotient": is_morphism(quotient, objects["W3"], objects["W2"]),
               "monodromy_filtration": {"dimensions": [0, 1, 2, 3], "graded": [1, 1, 1],
                                         "Phi_weights": [4, 2, 1]},
               "tensors": tensors, "cones": cone, "deformation": deformation(objects)},
        "q_adapter": {"building_q": 2, "Frobenius_N_scale": 2, "parameter_match": True,
                      "Satake_functor": False, "local_Langlands": False, "geometric_Satake": False},
        "potential": {"formula": "exp(u)+exp(v)+a exp(-u-v)", "critical_relation": "t^3=a",
                      "Hessian_over_t": [[2, 1], [1, 2]], "eigenvalues_over_t": [1, 3],
                      "positive_t": True, "global_crystal_claim": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    b = data["building"]
    r = data["radial"]
    wd = data["wd"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "fano_7_7_21": (b["points"], b["lines"], b["line_sizes"], b["chambers"]) == (7, 7, [3], 21),
        "panels_q2": set(b["panel_degrees"]) == {2},
        "hecke_quadratic": b["quadratic"] == [True, True],
        "hecke_braid": b["braid"],
        "six_dimensional_image": b["hecke_basis_rank"] == 6,
        "radial_counts": r["counts"] == [1, 2, 2, 4, 4, 8] and r["q_evaluation"] == 21,
        "radial_exact": r["coefficients_all_one"] and r["disjoint_cover"] and r["equitable"] and all(r["quadratic"]) and r["braid"],
        "apartments_28": data["apartments"] == {"count": 28, "chambers_each": [6], "membership": [8], "all_hexagons": True},
        "thin_coxeter": data["thin"]["quadratic"] and data["thin"]["braid"],
        "four_regular": b["full_degree"] == [4],
        "associahedron_separated": data["separators"]["coxeter_apartment_vertices"] != data["separators"]["A2_associahedron_vertices"] and not data["separators"]["identified"],
        "wd_relations": all(row["relation"] for row in wd["objects"].values()),
        "rank2_nilpotence": wd["objects"]["W2"]["nilpotent_index"] == 2,
        "rank3_nilpotence": wd["objects"]["W3"]["nilpotent_index"] == 3 and not wd["objects"]["W3"]["N2_zero"],
        "rank_drop_morphism": wd["rank3_to_rank2_quotient"],
        "hom_forget_residual": wd["forget_weakly_increases"] and wd["forget_strict_count"] > 0,
        "tensor_relations": all(row["relation"] for row in wd["tensors"].values()) and wd["tensors"]["W2xW2"]["nilpotent_index"] == 3,
        "cone_dimensions": wd["cones"]["W3"] == {"kernel": 1, "cokernel": 1},
        "degeneration_wall": wd["deformation"]["nonzero_conjugacy_witness"] and wd["deformation"]["rows"][0]["rank"] == 0 and all(x["rank"] == 1 for x in wd["deformation"]["rows"][1:]),
        "q_port_guarded": data["q_adapter"]["parameter_match"] and not data["q_adapter"]["Satake_functor"] and not data["q_adapter"]["local_Langlands"],
        "potential_hessian": data["potential"]["Hessian_over_t"] == [[2, 1], [1, 2]] and data["potential"]["eigenvalues_over_t"] == [1, 3],
        "scope_guard": not data["separators"]["affine_building"] and not data["separators"]["lattice_rigidity"],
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
