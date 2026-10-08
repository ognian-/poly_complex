"""Integral AW arithmetic on an entered, lifted geometric periodic torus.

The receiver is a bounded explicit family, not an arbitrary complex, a Cech
form transfer or an algebraic cycle producer. Written proofs in the companion
record handle the general claims; integer computations retain their bounds.
"""
from argparse import ArgumentParser
from collections import deque
from copy import deepcopy
from fractions import Fraction
import json

BASELINE = "adfc6bc87ff4f5f90f725eb1194c39f11eb67e85"
SCHEMA = "Theory334LiftedGeometricTorusInput-v1"
MODES = ("torus-cup", "integral-laws", "geometric-intersection")


def integer(value, low, high):
    if type(value) is not int or not low <= value <= high:
        raise ValueError("bounded literal integer required")
    return value


def literal(value):
    if type(value) in (int, str):
        return
    if type(value) is list:
        for entry in value:
            literal(entry)
        return
    if type(value) is dict and all(type(k) is str for k in value):
        for entry in value.values():
            literal(entry)
        return
    raise ValueError("literal integer/string/list/dict only; no bool or float")


def permutation_sign(vertices):
    return (-1)**sum(vertices[i] > vertices[j]
                     for i in range(len(vertices)) for j in range(i+1, len(vertices)))


def triangulation(m, n):
    """Quotient of the diagonal triangulated rectangular lattice in R^2."""
    integer(m, 3, 5)
    integer(n, 3, 5)
    vertices = [[i, j] for j in range(n) for i in range(m)]
    vertex = lambda x, y: (y % n)*m+(x % m)
    triangles, displacements = [], {}
    for j in range(n):
        for i in range(m):
            a, b, c, d = (i, j), (i+1, j), (i+1, j+1), (i, j+1)
            for half, lifts in enumerate(((a, b, c), (a, c, d))):
                oriented = [vertex(*v) for v in lifts]
                ordered = sorted(oriented)
                positions = {v: list(p) for v, p in zip(oriented, lifts)}
                ordered_lifts = [positions[v] for v in ordered]
                for u, v in ((ordered[0], ordered[1]), (ordered[0], ordered[2]),
                             (ordered[1], ordered[2])):
                    delta = [positions[v][k]-positions[u][k] for k in range(2)]
                    if (u, v) in displacements and displacements[u, v] != delta:
                        raise ArithmeticError("edge occurrence has inconsistent lift")
                    displacements[u, v] = delta
                triangles.append({"cell": [i, j], "half": half,
                    "oriented_vertices": oriented, "vertices": ordered,
                    "ordered_lifted_grid": ordered_lifts,
                    "orientation": permutation_sign(oriented)})
    edges = []
    for (u, v), delta in sorted(displacements.items()):
        base = [vertices[v][k]-vertices[u][k] for k in range(2)]
        differences = [delta[k]-base[k] for k in range(2)]
        if differences[0] % m or differences[1] % n:
            raise ArithmeticError("nonintegral deck winding")
        edges.append({"vertices": [u, v], "lift_displacement_grid": delta,
                      "winding": [differences[0]//m, differences[1]//n]})
    index = {tuple(e["vertices"]): k for k, e in enumerate(edges)}
    for triangle in triangles:
        x, y, z = triangle["vertices"]
        triangle["boundary"] = [[index[y, z], 1], [index[x, z], -1], [index[x, y], 1]]
    return {"vertices_grid": vertices, "edges": edges, "triangles": triangles,
            "fundamental_chain": [t["orientation"] for t in triangles]}


def cells(model):
    return [[(v,) for v in range(len(model["vertices_grid"]))],
            [tuple(e["vertices"]) for e in model["edges"]],
            [tuple(t["vertices"]) for t in model["triangles"]]]


def boundary_matrices(model):
    levels = cells(model)
    d1 = [[int(v == e[1])-int(v == e[0]) for e in levels[1]]
          for (v,) in levels[0]]
    d2 = [[0]*len(levels[2]) for _ in levels[1]]
    for t, triangle in enumerate(model["triangles"]):
        for e, sign in triangle["boundary"]:
            d2[e][t] += sign
    return d1, d2


def differential(model, degree, cochain):
    levels = cells(model)
    if degree not in (0, 1, 2) or len(cochain) != len(levels[degree]):
        raise ValueError("entered cochain degree/length mismatch")
    if degree == 2:
        return []
    table = dict(zip(levels[degree], cochain))
    return [sum((-1)**j*table[s[:j]+s[j+1:]] for j in range(len(s)))
            for s in levels[degree+1]]


def cup(model, p, a, q, b):
    """Ordered front/back Alexander-Whitney, with no antisymmetrization."""
    levels = cells(model)
    if p not in (0, 1, 2) or q not in (0, 1, 2):
        raise ValueError("native degrees0,1,2 only")
    if len(a) != len(levels[p]) or len(b) != len(levels[q]):
        raise ValueError("entered cup input length mismatch")
    if p+q > 2:
        return []
    aa, bb = dict(zip(levels[p], a)), dict(zip(levels[q], b))
    return [aa[s[:p+1]]*bb[s[p:]] for s in levels[p+q]]


def evaluate(model, cochain):
    if len(cochain) != len(model["fundamental_chain"]):
        raise ValueError("degree2 fundamental evaluation required")
    return sum(a*b for a, b in zip(model["fundamental_chain"], cochain))


def oriented_edge(model, u, v):
    edge = (min(u, v), max(u, v))
    index = {tuple(e["vertices"]): k for k, e in enumerate(model["edges"])}
    return index[edge], 1 if u < v else -1


def period_chains(model, m, n):
    def path(vs):
        out = [0]*len(model["edges"])
        for u, v in zip(vs, vs[1:]):
            k, sign = oriented_edge(model, u, v)
            out[k] += sign
        return out
    return path(list(range(m))+[0]), path([j*m for j in range(n)]+[0])


def periods(model, m, n, a):
    return [sum(x*y for x, y in zip(a, chain))
            for chain in period_chains(model, m, n)]


def one_reduction(model, m, n, a):
    """Period projection and an explicit integral zero-period potential."""
    if any(differential(model, 1, a)):
        raise ValueError("integer1-cocycle required")
    ab = periods(model, m, n, a)
    remainder = [v-ab[0]*e["winding"][0]-ab[1]*e["winding"][1]
                 for v, e in zip(a, model["edges"])]
    def step(u, v):
        k, sign = oriented_edge(model, u, v)
        return sign*remainder[k]
    f = [0]*(m*n)
    for i in range(1, m):
        f[i] = f[i-1]+step(i-1, i)
    for i in range(m):
        for j in range(1, n):
            f[j*m+i] = f[(j-1)*m+i]+step((j-1)*m+i, j*m+i)
    if differential(model, 0, f) != remainder:
        raise ArithmeticError("period potential failed on a retained edge")
    return {"periods": ab, "potential_at_vertices": f,
            "base_vertex": 0, "a_minus_period_generators_equals_d_potential": True}


def dual_tree(model):
    """Each edge joins its two oriented triangle occurrences, not labels."""
    _, d2 = boundary_matrices(model)
    orientations = model["fundamental_chain"]
    adjacency = [[] for _ in orientations]
    for e, row in enumerate(d2):
        occurrences = [(t, orientations[t]*v) for t, v in enumerate(row) if v]
        if len(occurrences) != 2 or sorted(v for _, v in occurrences) != [-1, 1]:
            raise ArithmeticError("edge lacks two cancelling oriented occurrences")
        (t, sign), (s, other) = occurrences
        adjacency[t].append((s, e, other))
        adjacency[s].append((t, e, sign))
    parent, order = {0: None}, [0]
    queue = deque([0])
    while queue:
        t = queue.popleft()
        for s, e, child_sign in adjacency[t]:
            if s not in parent:
                parent[s] = (t, e, child_sign)
                order.append(s)
                queue.append(s)
    if len(order) != len(orientations):
        raise ArithmeticError("oriented dual graph disconnected")
    return parent, order


def two_primitive(model, c):
    """Integral tree flow for exactly the kernel of fundamental evaluation."""
    if evaluate(model, c):
        raise ValueError("nonzero fundamental period has no coboundary filler")
    parent, order = dual_tree(model)
    charges = [s*v for s, v in zip(model["fundamental_chain"], c)]
    h = [0]*len(model["edges"])
    for t in reversed(order[1:]):
        p, edge, sign = parent[t]
        h[edge] = sign*charges[t]
        charges[p] += charges[t]
    if charges[0] or differential(model, 1, h) != c:
        raise ArithmeticError("integer dual-tree filler failed")
    return h


def ring_product(p, a, q, b):
    """Actual coefficient map H^p x H^q -> H^(p+q), on Z,Z^2,Z."""
    sizes = (1, 2, 1)
    if p not in (0, 1, 2) or q not in (0, 1, 2):
        raise ValueError("cohomological degree0to2 required")
    if type(a) is not list or type(b) is not list or len(a) != sizes[p] or len(b) != sizes[q]:
        raise ValueError("graded integer coordinate size mismatch")
    if any(type(v) is not int for v in a+b):
        raise ValueError("integer coefficient map only")
    if p+q > 2:
        return []
    if p == 0:
        return [a[0]*v for v in b]
    if q == 0:
        return [v*b[0] for v in a]
    return [a[0]*b[1]-a[1]*b[0]]


def fixture(mode="torus-cup", m=4, n=4):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal torus mode")
    model = triangulation(m, n)
    alpha = [e["winding"][0] for e in model["edges"]]
    beta = [e["winding"][1] for e in model["edges"]]
    if mode == "integral-laws":
        f = [i-2*j for i, j in model["vertices_grid"]]
        g = [j+(i % 2) for i, j in model["vertices_grid"]]
        df, dg = differential(model, 0, f), differential(model, 0, g)
        a = [2*x-3*y+z for x, y, z in zip(alpha, beta, df)]
        b = [x+2*y+z for x, y, z in zip(alpha, beta, dg)]
    else:
        a, b = alpha, beta
    return {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
        "receiver": "entered-periodic-triangulated-R2-mod-Z2-with-deck-lifts",
        "coefficient": "Z", "m": m, "n": n, "model": model,
        "orientation": "dx-wedge-dy", "ordering": "global-vertex-front-back-AW",
        "cochain_a": a, "cochain_b": b,
        "output": "integral-period-cup-and-native-coboundary-arithmetic",
        "authority": "written geometric integral proof plus bounded exact companion",
        "automatic_promotions": 0}


def rational_rank(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    if not rows:
        return 0
    pivot = 0
    for c in range(len(rows[0])):
        chosen = next((r for r in range(pivot, len(rows)) if rows[r][c]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        scalar = rows[pivot][c]
        rows[pivot] = [v/scalar for v in rows[pivot]]
        for r in range(len(rows)):
            if r != pivot and rows[r][c]:
                scalar = rows[r][c]
                rows[r] = [v-scalar*w for v, w in zip(rows[r], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def analyze(packet):
    literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal torus packet required")
    m, n = integer(packet.get("m"), 3, 5), integer(packet.get("n"), 3, 5)
    expected = fixture(packet.get("mode"), m, n)
    variable = {"cochain_a", "cochain_b"}
    if set(packet) != set(expected) or any(packet[k] != v for k, v in expected.items() if k not in variable):
        raise ValueError("changed geometry, incidence, deck lift, orientation, receiver or scope")
    packet = deepcopy(packet)
    model = packet["model"]
    for key in variable:
        if type(packet[key]) is not list or len(packet[key]) != len(model["edges"]):
            raise ValueError("one integer per retained ordered edge required")
        for v in packet[key]:
            integer(v, -64, 64)
    a, b = packet["cochain_a"], packet["cochain_b"]
    ra, rb = one_reduction(model, m, n, a), one_reduction(model, m, n, b)
    alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
    if any(differential(model, 1, alpha)+differential(model, 1, beta)):
        raise ArithmeticError("deck winding is not a cocycle")
    products = {"alpha_beta": cup(model, 1, alpha, 1, beta),
                "beta_alpha": cup(model, 1, beta, 1, alpha),
                "alpha_square": cup(model, 1, alpha, 1, alpha),
                "beta_square": cup(model, 1, beta, 1, beta),
                "a_b": cup(model, 1, a, 1, b), "b_a": cup(model, 1, b, 1, a),
                "a_square": cup(model, 1, a, 1, a), "b_square": cup(model, 1, b, 1, b)}
    primitives = {"commutativity": [-x*y for x, y in zip(a, b)],
                  "a_square": [-x*(x-1)//2 for x in a],
                  "b_square": [-x*(x-1)//2 for x in b]}
    expected_d = {"commutativity": [x+y for x, y in zip(products["a_b"], products["b_a"])],
                  "a_square": products["a_square"], "b_square": products["b_square"]}
    for name, h in primitives.items():
        if differential(model, 1, h) != expected_d[name]:
            raise ArithmeticError("integer pointwise cup primitive identity failed")
    determinant = ring_product(1, ra["periods"], 1, rb["periods"])[0]
    class_difference = [v-determinant*w for v, w in zip(products["a_b"], products["alpha_beta"])]
    if evaluate(model, products["alpha_beta"]) != 1 or evaluate(model, products["a_b"]) != determinant:
        raise ArithmeticError("fundamental cup period differs from geometric determinant")
    primitives["class_reduction"] = two_primitive(model, class_difference)
    A, B = ra["periods"]
    C, D = rb["periods"]
    f, g = ra["potential_at_vertices"], rb["potential_at_vertices"]
    a0 = [A*x+B*y for x, y in zip(alpha, beta)]
    b0 = [C*x+D*y for x, y in zip(alpha, beta)]
    df, dg = differential(model, 0, f), differential(model, 0, g)
    f_b0, a0_g, f_dg = cup(model, 0, f, 1, b0), cup(model, 1, a0, 0, g), cup(model, 0, f, 1, dg)
    formula = [-A*C*x*(x-1)//2-B*D*y*(y-1)//2-B*C*x*y+u-v+w
               for x, y, u, v, w in zip(alpha, beta, f_b0, a0_g, f_dg)]
    if differential(model, 1, formula) != class_difference:
        raise ArithmeticError("signed DGA formula class reduction failed")
    primitives["class_reduction_DGA_formula"] = formula
    route_difference = [x-y for x, y in zip(primitives["class_reduction"], formula)]
    route_reduction = one_reduction(model, m, n, route_difference)
    d1, d2 = boundary_matrices(model)
    if any(sum(d1[v][e]*d2[e][t] for e in range(len(d2)))
           for v in range(len(d1)) for t in range(len(model["triangles"]))):
        raise ArithmeticError("signed boundary squared nonzero")
    if any(sum(row[t]*model["fundamental_chain"][t] for t in range(len(row))) for row in d2):
        raise ArithmeticError("fundamental chain has nonzero boundary")
    parent, order = dual_tree(model)
    hcycle, vcycle = period_chains(model, m, n)
    result = {"profile": packet["mode"], "chain_dimensions": [m*n, 3*m*n, 2*m*n],
        "boundary_matrices_d1_d2": [d1, d2], "boundary_squared_zero": True,
        "fundamental_boundary_zero": True,
        "rational_boundary_ranks_supplemental_only": [rational_rank(d1), rational_rank(d2)],
        "integral_cohomology": {"degrees": [0, 1, 2], "free_ranks": [1, 2, 1],
            "torsion": [[], [], []], "authority": "written integer period potential and dual-tree lattice proof; not rational rank inference"},
        "period_generators": {"alpha": alpha, "beta": beta,
            "horizontal_cycle": hcycle, "vertical_cycle": vcycle, "period_matrix": [[1, 0], [0, 1]]},
        "cochain_reductions": {"a": ra, "b": rb}, "ordered_cup_cochains": products,
        "fundamental_evaluations": {key: evaluate(model, value) for key, value in products.items()},
        "integer_primitives": primitives, "primitive_differentials": expected_d,
        "class_reduction_differential": class_difference,
        "proof_route_comparison": {"difference_tree_minus_DGA": route_difference,
            "closed": True, "periods": route_reduction["periods"],
            "zero_period_remainder_potential": route_reduction["potential_at_vertices"],
            "difference_is_coboundary": not any(route_reduction["periods"]),
            "authority": "actual integer difference and period reduction, not a promoted higher coherence"},
        "dual_tree": {"root": 0, "breadth_first_order": order,
            "parent_edge_child_sign": [[t, *parent[t]] for t in order[1:]]},
        "geometric_intersection": {"PD_alpha": {"x": str(Fraction(1, 3*m)), "tangent": [0, 1]},
            "PD_beta": {"y": str(Fraction(2, 3*n)), "tangent": [-1, 0]},
            "point": [str(Fraction(1, 3*m)), str(Fraction(2, 3*n))],
            "oriented_base_intersection": 1, "period_pair_intersection": determinant,
            "scope": "actual transverse vertical-up/horizontal-left circles and bilinear signed cycle combinations"},
        "graded_cohomology_laws": {"coefficient": "Z", "carrier_ranks_by_degree": [1, 2, 1],
            "one_one_map": "(A,B),(C,D) -> A*D-B*C",
            "unit": [1], "alpha_square": 0, "beta_square": 0,
            "alpha_beta": 1, "beta_alpha": -1,
            "chain_degree": "0,1,2", "ambient_real_dimension": 2,
            "law_arity": 2, "proof_degree_commutativity_primitive": 1,
            "unrelated_atlas_relative_address_rank_identified": False},
        "arbitrary_Cech_form_transfer": False, "all_arity_A_infinity_morphism": False,
        "algebraic_cycle_or_Hodge_adapter": False, "standing_hard_gate_discharged": False,
        "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "automatic_promotions": 0, "standing_hard_gate_discharged": False}


receive_packet = analyze


def certificate():
    modes = {mode: analyze(fixture(mode)) for mode in MODES}
    bounded = []
    for m in range(3, 6):
        for n in range(3, 6):
            r = analyze(fixture("integral-laws", m, n))["analysis"]["result"]
            bounded.append({"m": m, "n": n, "chain_dimensions": r["chain_dimensions"],
                "rational_boundary_ranks_supplemental_only": r["rational_boundary_ranks_supplemental_only"],
                "alpha_beta": r["fundamental_evaluations"]["alpha_beta"],
                "a_b": r["fundamental_evaluations"]["a_b"], "exact_checks_pass": True})
    return {"schema": "Theory334IntegralGeometricCupEvidence-v1", "baseline": BASELINE,
        "modes": modes, "bounded_grid_checks": bounded,
        "general_proof_authority": "written receiver-local argument, separate from finite execution",
        "reused_thread": True, "independent_fresh_agent_sample": False,
        "automatic_promotions": 0}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
