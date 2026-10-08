"""Supplied-input exact finite receivers; no search, atlas access, or promotion.

All matrices are row-major. Filtration bases are lists of ambient vectors.
Only malformed-input GuardError becomes rejection; failed postconditions escape.
"""
from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
import json

from theory258_constructors import (
    Q, GuardError, Matrix, columns, fields, identity, integer, inverse, matrix,
    rational, require, rref, sequence, zero,
)
from theory259_receivers import graph_modular_homology


SCHEMA = "Theory260FiniteReceivers-v1"


def transpose(a):
    return Matrix(a.cols, a.rows, tuple(tuple(a.data[i][j] for i in range(a.rows))
                                      for j in range(a.cols)))


def fingerprint(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def vector(raw, n):
    sequence(raw)
    require(len(raw) == n, "ambient vector dimension mismatch")
    return tuple(rational(x) for x in raw)


def basis_coordinates(basis):
    """Return coordinates and annihilator for an independent column matrix."""
    n, k = basis.rows, basis.cols
    require(len(rref(basis)[1]) == k, "supplied basis vectors must be independent")
    full = [basis.column(j) for j in range(k)]
    for j in range(n):
        v = identity(n).column(j)
        if len(rref(columns(full + [v], n))[1]) > len(full):
            full.append(v)
    inv = inverse(columns(full, n))
    coordinates = Matrix(k, n, inv.data[:k])
    annihilator = Matrix(n-k, n, inv.data[k:])
    assert coordinates * basis == identity(k)
    assert annihilator * basis == zero(n-k, k)
    return coordinates, annihilator


def filtered_space(raw):
    fields(raw, "dimension filtration")
    n = integer(raw["dimension"])
    require(0 <= n <= 64, "finite filtration dimension cap: 0 through 64")
    levels = sequence(raw["filtration"])
    require(0 < len(levels) <= 64, "supply 1 through 64 filtration levels")
    adapted, previous_index, parsed = [], None, []
    for level in levels:
        fields(level, "index basis")
        index = integer(level["index"])
        require(previous_index is None or previous_index < index,
                "filtration indices must be strictly increasing")
        supplied = columns([vector(v, n) for v in sequence(level["basis"])], n)
        _, annihilator = basis_coordinates(supplied)
        old = columns(adapted, n)
        require(annihilator * old == zero(n-supplied.cols, old.cols),
                "supplied filtration is not increasing")
        old_rank = len(adapted)
        for j in range(supplied.cols):
            v = supplied.column(j)
            if len(rref(columns(adapted + [v], n))[1]) > len(adapted):
                adapted.append(v)
        current = columns(adapted, n)
        coords, ann = basis_coordinates(current)
        assert current.cols == supplied.cols
        parsed.append({"index": index, "basis": current, "previous": old,
                       "new": columns(adapted[old_rank:], n),
                       "coordinates": coords, "annihilator": ann})
        previous_index = index
    require(len(adapted) == n, "last displayed filtration must exhaust the ambient space")
    return n, parsed


def filtered_associated_graded(payload):
    fields(payload, "coefficient source target map")
    require(payload["coefficient"] == "Q", "filtered linear receiver requires Q")
    n, source = filtered_space(payload["source"])
    m, target = filtered_space(payload["target"])
    require([x["index"] for x in source] == [x["index"] for x in target],
            "source and target must display the same filtration indices")
    f = matrix(payload["map"], m, n)
    ports = {"input": {"type": "filtered_Q_vector_space", "object": deepcopy(payload["source"])},
             "output": {"type": "filtered_Q_vector_space", "object": deepcopy(payload["target"])},
             "map_type": "filtration_preserving_Q_linear_map"}
    for s, t in zip(source, target):
        images = f * s["basis"]
        defects = t["annihilator"] * images
        for i in range(defects.rows):
            for j in range(defects.cols):
                if defects.data[i][j]:
                    return {"status": "obstructed", "coefficient": "Q", "interfaces": ports,
                            "filtration_preserved": False, "associated_graded": None,
                            "obstruction": {"kind": "filtration-factorization-defect",
                                "index": s["index"],
                                "source_representative": [str(x) for x in s["basis"].column(j)],
                                "image": [str(x) for x in images.column(j)],
                                "target_filtration_annihilator": [str(x) for x in t["annihilator"].data[i]],
                                "nonzero_value": str(defects.data[i][j])}}
    grades = []
    for s, t in zip(source, target):
        sp, tp = s["previous"].cols, t["previous"].cols
        coordinates = t["coordinates"] * f * s["new"]
        lower = Matrix(tp, s["new"].cols, coordinates.data[:tp])
        induced = Matrix(t["new"].cols, s["new"].cols, coordinates.data[tp:])
        assert f * s["new"] == t["previous"] * lower + t["new"] * induced
        source_projection = Matrix(s["new"].cols, n, s["coordinates"].data[sp:])
        target_projection = Matrix(t["new"].cols, m, t["coordinates"].data[tp:])
        assert target_projection * f * s["basis"] == induced * source_projection * s["basis"]
        grades.append({"index": s["index"], "source_rank": s["new"].cols,
            "target_rank": t["new"].cols, "map": induced.encoded(),
            "source_representatives": s["new"].encoded(),
            "target_representatives": t["new"].encoded(),
            "source_previous_basis": s["previous"].encoded(),
            "target_previous_basis": t["previous"].encoded(),
            "source_quotient_projection_on_filtration": source_projection.encoded(),
            "target_quotient_projection_on_filtration": target_projection.encoded(),
            "lower_filtration_coefficients": lower.encoded(),
            "factorization_identity": "f*S_new = T_new*gr(f) + T_previous*lower"})
    return {"status": "constructed", "coefficient": "Q", "interfaces": ports,
            "filtration_preserved": True, "associated_graded": grades,
            "native_map": deepcopy(payload), "obstruction": None,
            "basis_canonical": False, "induced_quotient_map_canonical": True,
            "scope": "finite exhaustive increasing filtrations; zero below the first displayed index"}


def filtered_map_composition(payload):
    fields(payload, "first second")
    first, second = payload["first"], payload["second"]
    a, b = filtered_associated_graded(first), filtered_associated_graded(second)
    require(a["status"] == b["status"] == "constructed", "both supplied maps must preserve filtration")
    require(first["target"] == second["source"], "composition requires identical supplied middle filtration")
    n, k, m = first["source"]["dimension"], first["target"]["dimension"], second["target"]["dimension"]
    composite = matrix(second["map"], m, k) * matrix(first["map"], k, n)
    out = filtered_associated_graded({"coefficient": "Q", "source": first["source"],
        "target": second["target"], "map": composite.encoded()})
    for x, y, z in zip(a["associated_graded"], b["associated_graded"], out["associated_graded"]):
        assert matrix(z["map"], z["target_rank"], z["source_rank"]) == (
            matrix(y["map"], y["target_rank"], y["source_rank"]) *
            matrix(x["map"], x["target_rank"], x["source_rank"]))
    return {**out, "composition_order": "second after first", "graded_composition_verified": True}


def series_multiply(a, b, order):
    return [sum((a[i] * b[k-i] for i in range(k+1)
                 if i < len(a) and k-i < len(b)), Q(0)) for k in range(order+1)]


def series_powers(a, degree, order):
    powers = [[Q(1)] + [Q(0)] * order]
    for _ in range(degree):
        powers.append(series_multiply(powers[-1], a, order))
    return powers


def polynomial_series(terms, x, y, order):
    xp = series_powers(x, max((i for i, _, _ in terms), default=0), order)
    yp = series_powers(y, max((j for _, j, _ in terms), default=0), order)
    result = [Q(0)] * (order+1)
    for i, j, c in terms:
        term = series_multiply(xp[i], yp[j], order)
        result = [a+c*b for a, b in zip(result, term)]
    return result


def implicit_polynomial_jet(payload):
    fields(payload, "coefficient terms basepoint order")
    require(payload["coefficient"] == "Q", "formal polynomial jet receiver requires Q")
    order = integer(payload["order"])
    require(0 <= order <= 32, "finite formal-jet order cap: 0 through 32")
    raw_terms = sequence(payload["terms"])
    require(len(raw_terms) <= 256, "finite polynomial term cap: 256")
    terms = []
    for term in raw_terms:
        sequence(term)
        require(len(term) == 3, "polynomial terms must be [x_degree,y_degree,coefficient]")
        i, j = integer(term[0]), integer(term[1])
        require(0 <= i <= 64 and 0 <= j <= 64, "finite polynomial degree cap: 64 per variable")
        terms.append((i, j, rational(term[2])))
    x0, y0 = vector(payload["basepoint"], 2)
    constant = sum((c*x0**i*y0**j for i, j, c in terms), Q(0))
    require(constant == 0, "supplied basepoint is not a polynomial root")
    derivative = sum((c*j*x0**i*y0**(j-1) for i, j, c in terms if j), Q(0))
    require(derivative != 0, "nonzero partial derivative in y required; singular root has no unique-jet certificate")
    coefficients, recurrence = [y0] + [Q(0)] * order, []
    for k in range(1, order+1):
        residual = polynomial_series(terms, [x0, Q(1)], coefficients, k)[k]
        coefficients[k] = -residual / derivative
        checked = polynomial_series(terms, [x0, Q(1)], coefficients, k)
        assert all(c == 0 for c in checked)
        recurrence.append({"order": k, "residual_with_new_coefficient_zero": str(residual),
                           "new_coefficient": str(coefficients[k]), "linear_coefficient": str(derivative)})
    residual = polynomial_series(terms, [x0, Q(1)], coefficients, order)
    assert all(c == 0 for c in residual)
    return {"status": "constructed", "coefficient": "Q", "receiver": "simple-root formal jet",
            "basepoint": [str(x0), str(y0)], "parameter": "t=x-x0", "order": order,
            "coefficients": [str(c) for c in coefficients], "partial_y": str(derivative),
            "residual_coefficients": [str(c) for c in residual], "recurrence": recurrence,
            "unique_with_supplied_constant_term": True,
            "interfaces": {"output": {"type": "truncated_Q_formal_series", "order": order,
                "coefficients": [str(c) for c in coefficients]},
                "composition_guard": "reparameterization has zero constant term; truncate to shared order"},
            "analytic_convergence_claim": False, "global_branch_claim": False,
            "scope": "unique rational solution modulo t^(order+1) at the supplied nonsingular root"}


def formal_jet_reparameterization(payload):
    fields(payload, "coefficient coefficients parameter order")
    require(payload["coefficient"] == "Q", "formal series receiver requires Q")
    order = integer(payload["order"])
    require(0 <= order <= 32, "finite formal-jet order cap: 0 through 32")
    coefficients = vector(payload["coefficients"], order+1)
    parameter = vector(payload["parameter"], order+1)
    require(parameter[0] == 0, "formal reparameterization must have zero constant term")
    powers = series_powers(parameter, order, order)
    out = [sum((coefficients[j]*powers[j][k] for j in range(order+1)), Q(0))
           for k in range(order+1)]
    return {"status": "constructed", "coefficient": "Q", "order": order,
            "coefficients": [str(c) for c in out],
            "interfaces": {"output": {"type": "truncated_Q_formal_series", "order": order,
                                      "coefficients": [str(c) for c in out]}},
            "scope": "truncated formal substitution only; not an inverse-parameter claim"}


def multiplicative_graph_descent(payload):
    fields(payload, "coefficient vertices edges")
    require(payload["coefficient"] == "Q*", "multiplicative coefficient Q* required; additive Q is a different receiver")
    n = integer(payload["vertices"])
    require(0 <= n <= 128, "finite multiplicative graph vertex cap: 128")
    raw_edges = sequence(payload["edges"])
    require(len(raw_edges) <= 512, "finite multiplicative graph edge cap: 512")
    edges, labels = [], []
    for edge in raw_edges:
        sequence(edge)
        require(len(edge) == 3, "multiplicative edges must be [tail,head,nonzero_label]")
        u, v = integer(edge[0]), integer(edge[1])
        require(0 <= u < n and 0 <= v < n, "multiplicative edge endpoint outside graph")
        label = rational(edge[2])
        require(label != 0, "zero is not an element of the multiplicative group Q*")
        edges.append([u, v])
        labels.append(label)
    contraction = graph_modular_homology({"vertices": n, "edges": edges, "modulus": 2})
    integral = contraction["integral_cochain_witness"]
    paths = matrix(integral["s"], n, len(edges), True)
    cycles = matrix(integral["p1"], len(contraction["chord_edges"]), len(edges), True)

    def monomial(exponents):
        value = Q(1)
        for label, exponent in zip(labels, exponents):
            assert exponent.denominator == 1
            value *= label**int(exponent)
        return value

    potentials = [monomial(row) for row in paths.data]
    normalized = [label*potentials[u]/potentials[v] for (u, v), label in zip(edges, labels)]
    holonomies = [monomial(row) for row in cycles.data]
    assert all(normalized[e] == 1 for e in contraction["forest_edges"])
    assert holonomies == [normalized[e] for e in contraction["chord_edges"]]
    obstruction = next((i for i, value in enumerate(holonomies) if value != 1), None)
    common = {"coefficient": "Q*", "receiver": "ordinary multiplicative graph cocycle descent",
        "components": contraction["components"], "forest_edges": contraction["forest_edges"],
        "chord_edges": contraction["chord_edges"], "forest_potential": [str(x) for x in potentials],
        "normalized_labels": [str(x) for x in normalized],
        "cycle_products": [str(x) for x in holonomies], "cycle_exponents": cycles.encoded(True),
        "is_graph_one_cocycle": True, "graph_has_no_two_cell_relations": True,
        "interfaces": {"input": {"type": "oriented_graph_Qstar_edge_labels", "vertices": n,
                                   "edges": deepcopy(payload["edges"])},
            "cohomology": {"type": "Qstar_power", "rank": len(holonomies),
                            "coordinates": [str(x) for x in holonomies]}},
        "scope": "ordinary untwisted finite graph; reverse orientation inverts a label, never negates it",
        "additive_logarithms_used": False, "higher_cech_descent_claim": False}
    if obstruction is not None:
        return {**common, "status": "obstructed", "is_coboundary": False, "potential": None,
                "obstruction": {"kind": "nontrivial-multiplicative-cycle-product",
                    "chord_edge": contraction["chord_edges"][obstruction],
                    "edge_exponents": cycles.encoded(True)[obstruction],
                    "cycle_product": str(holonomies[obstruction])}}
    assert all(labels[e] == potentials[v]/potentials[u] for e, (u, v) in enumerate(edges))
    return {**common, "status": "constructed", "is_coboundary": True,
            "potential": [str(x) for x in potentials], "obstruction": None,
            "all_potentials": "forest_potential[v] * arbitrary nonzero component constant",
            "normalization": "one at the least vertex of each component", "potential_canonical": False}


def multiplicative_cocycle_product(payload):
    fields(payload, "first second")
    first, second = payload["first"], payload["second"]
    a, b = multiplicative_graph_descent(first), multiplicative_graph_descent(second)
    require(first["vertices"] == second["vertices"] and
            [e[:2] for e in first["edges"]] == [e[:2] for e in second["edges"]],
            "pointwise cocycle product requires identical supplied oriented graphs")
    result = multiplicative_graph_descent({"coefficient": "Q*", "vertices": first["vertices"],
        "edges": [[x[0], x[1], str(rational(x[2])*rational(y[2]))]
                  for x, y in zip(first["edges"], second["edges"])]})
    assert [rational(x)*rational(y) for x, y in zip(a["cycle_products"], b["cycle_products"])] == [
        rational(x) for x in result["cycle_products"]]
    return {**result, "pointwise_product_and_cycle_coordinates_verified": True}


def graph_contraction(raw):
    fields(raw, "vertices edges")
    n = integer(raw["vertices"])
    require(0 <= n <= 128 and len(sequence(raw["edges"])) <= 512,
            "finite graph contraction cap: 128 vertices and 512 edges")
    out = graph_modular_homology({**raw, "modulus": 2})
    e, (c, b) = len(raw["edges"]), out["free_module_ranks"]
    shapes = {"d": (e, n), "i0": (n, c), "p0": (c, n), "i1": (e, b), "p1": (b, e), "s": (n, e)}
    return {k: matrix(out["integral_cochain_witness"][k], *shape, True) for k, shape in shapes.items()}


def graph_cochain_transfer(payload):
    """Integral transfer of an ACTUAL supplied cochain map, with all defects."""
    fields(payload, "coefficient source target degree0 degree1")
    require(payload["coefficient"] == "Z", "coefficient-natural graph transfer requires integral matrices")
    a, b = graph_contraction(payload["source"]), graph_contraction(payload["target"])
    f0 = matrix(payload["degree0"], b["d"].cols, a["d"].cols, True)
    f1 = matrix(payload["degree1"], b["d"].rows, a["d"].rows, True)
    commutator = b["d"]*f0 + -(f1*a["d"])
    if commutator != zero(b["d"].rows, a["d"].cols):
        return {"status": "obstructed", "coefficient": "Z", "obstruction": {
            "kind": "cochain-square-does-not-commute", "d_target_f0_minus_f1_d_source": commutator.encoded(True)}}
    h0, h1 = b["p0"]*f0*a["i0"], b["p1"]*f1*a["i1"]
    lift0, lift1 = b["i0"]*h0*a["p0"], b["i1"]*h1*a["p1"]
    homotopy = b["s"]*f1 + b["i0"]*b["p0"]*f0*a["s"]
    assert f0 + -lift0 == homotopy*a["d"]
    assert f1 + -lift1 == b["d"]*homotopy
    defects = {"inclusion_degree0": f0*a["i0"] + -(b["i0"]*h0),
        "inclusion_degree1": f1*a["i1"] + -(b["i1"]*h1),
        "projection_degree0": b["p0"]*f0 + -(h0*a["p0"]),
        "projection_degree1": b["p1"]*f1 + -(h1*a["p1"]),
        "homotopy": b["s"]*f1 + -(f0*a["s"])}
    compatible = all(v == zero(v.rows, v.cols) for v in defects.values())
    return {"status": "constructed", "coefficient": "Z",
        "receiver": "supplied graph cochain-map contraction transfer",
        "native_cochain_map": deepcopy(payload),
        "source_homology_ranks": [a["i0"].cols, a["i1"].cols],
        "target_homology_ranks": [b["i0"].cols, b["i1"].cols],
        "source_contraction": {k: v.encoded(True) for k, v in a.items()},
        "target_contraction": {k: v.encoded(True) for k, v in b.items()},
        "cochain_homology_map": [h0.encoded(True), h1.encoded(True)],
        "cochain_homotopy_to_split_map": homotopy.encoded(True),
        "split_cochain_map": [lift0.encoded(True), lift1.encoded(True)],
        "strict_forest_compatible": compatible,
        "strict_forest_compatibility_defects": {k: v.encoded(True) for k, v in defects.items()},
        "chain_map_opposite_direction": [transpose(f0).encoded(True), transpose(f1).encoded(True)],
        "chain_homology_map_opposite_direction": [transpose(h0).encoded(True), transpose(h1).encoded(True)],
        "chain_homotopy_opposite_direction": transpose(homotopy).encoded(True),
        "coefficient_natural_for_all_abelian_groups": True,
        "interfaces": {"input": {"type": "integral_graph_cochains", "graph": deepcopy(payload["source"])},
            "output": {"type": "integral_graph_cochains", "graph": deepcopy(payload["target"])},
            "variance": "covariant in supplied cochain map; transpose chain map reverses direction"},
        "ordinary_limit_equivalence_requires_strict_tower_compatibility": True,
        "automatic_graph_map_or_tower_compatibility_claim": False}


def graph_transfer_composition(payload):
    fields(payload, "first second")
    first, second = payload["first"], payload["second"]
    a, b = graph_cochain_transfer(first), graph_cochain_transfer(second)
    require(a["status"] == b["status"] == "constructed", "both supplied maps must be cochain maps")
    require(first["target"] == second["source"], "cochain composition requires the same middle graph")
    sr = [first["source"]["vertices"], len(first["source"]["edges"])]
    mr = [first["target"]["vertices"], len(first["target"]["edges"])]
    tr = [second["target"]["vertices"], len(second["target"]["edges"])]
    maps = [matrix(second["degree"+str(d)], tr[d], mr[d], True) *
            matrix(first["degree"+str(d)], mr[d], sr[d], True) for d in (0, 1)]
    result = graph_cochain_transfer({"coefficient": "Z", "source": first["source"],
        "target": second["target"], "degree0": maps[0].encoded(True), "degree1": maps[1].encoded(True)})
    for d in (0, 1):
        p, q, r = a["source_homology_ranks"][d], a["target_homology_ranks"][d], b["target_homology_ranks"][d]
        assert matrix(result["cochain_homology_map"][d], r, p, True) == (
            matrix(b["cochain_homology_map"][d], r, q, True) * matrix(a["cochain_homology_map"][d], q, p, True))
    return {**result, "transfer_composition_verified": True,
            "scope": "transferred maps compose strictly even when chosen contraction witnesses do not"}


CONSTRUCTORS = {
    "filtered_associated_graded": filtered_associated_graded,
    "filtered_map_composition": filtered_map_composition,
    "implicit_polynomial_jet": implicit_polynomial_jet,
    "formal_jet_reparameterization": formal_jet_reparameterization,
    "multiplicative_graph_descent": multiplicative_graph_descent,
    "multiplicative_cocycle_product": multiplicative_cocycle_product,
    "graph_cochain_transfer": graph_cochain_transfer,
    "graph_transfer_composition": graph_transfer_composition,
}


def construct(kind, payload):
    try:
        require(type(kind) is str and kind in CONSTRUCTORS, "unknown Theory260 finite receiver")
        result = CONSTRUCTORS[kind](payload)
    except GuardError as error:
        result = {"status": "rejected", "reason": str(error)}
    return {**result, "constructor": kind, "schema": SCHEMA,
            "input_digest": fingerprint(payload), "automatic_promotions": 0,
            "authority": "exact supplied-input finite construction only"}
