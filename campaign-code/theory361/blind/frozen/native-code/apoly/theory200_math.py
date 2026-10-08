#!/usr/bin/env python3
"""Exact and independently reproducible finite mathematics for Theory 200."""
from __future__ import annotations

import cmath
import itertools
import math
from collections import defaultdict
from fractions import Fraction


def Q(numerator, denominator=1):
    return Fraction(numerator, denominator)


# ---------------------------------------------------------------------------
# The line/circle von Neumann spectral client


def circle_laplacian_cdf(lam):
    """Spectral CDF of 2-u-u^{-1} on l2(Z), normalized trace one."""
    if lam <= 0:
        return 0.0
    if lam >= 4:
        return 1.0
    return 2.0 * math.asin(math.sqrt(lam) / 2.0) / math.pi


def circle_laplacian_density(lam):
    if lam <= 0 or lam >= 4:
        return 0.0
    return 1.0 / (math.pi * math.sqrt(lam * (4.0 - lam)))


def bessel_i0(x, terms=80):
    total = 1.0
    term = 1.0
    quarter = (x * x) / 4.0
    for k in range(1, terms):
        term *= quarter / (k * k)
        total += term
        if abs(term) < 1e-16 * abs(total):
            break
    return total


def circle_heat_trace(t):
    return math.exp(-2.0 * t) * bessel_i0(2.0 * t)


def cyclic_spectrum(n):
    return [4.0 * math.sin(math.pi * j / n) ** 2 for j in range(n)]


def empirical_cdf(values, lam):
    return sum(value <= lam + 1e-14 for value in values) / len(values)


def cyclic_cover_packet(ns=(8, 16, 32, 64, 128)):
    rows = []
    grid = [4.0 * i / 400 for i in range(401)]
    for n in ns:
        spectrum = cyclic_spectrum(n)
        positive = [value for value in spectrum if value > 1e-12]
        log_pdet = sum(math.log(value) for value in positive)
        heat = []
        for t in (0.1, 0.5, 1.0, 2.0, 5.0):
            finite = sum(math.exp(-t * value) for value in spectrum) / n
            heat.append({"t": t, "finite": finite, "limit": circle_heat_trace(t),
                         "error": abs(finite - circle_heat_trace(t))})
        rows.append({
            "n": n,
            "normalized_b0": Q(1, n),
            "normalized_b1": Q(1, n),
            "spectrum": spectrum,
            "cdf_sup_grid_error": max(abs(empirical_cdf(spectrum, x) - circle_laplacian_cdf(x))
                                      for x in grid),
            "heat": heat,
            "log_pseudodeterminant": log_pdet,
            "pseudodeterminant": math.exp(log_pdet),
            "pseudodeterminant_exact": n * n,
            "normalized_log_pseudodeterminant": log_pdet / n,
        })
    return {
        "cover": "Z -> R -> S1 with finite cyclic quotients C_n",
        "laplacian_symbol": "2-u-u^{-1}=4 sin^2(theta/2)",
        "limit_cdf": "N(lambda)=2/pi asin(sqrt(lambda)/2), 0<=lambda<=4",
        "limit_density": "1/(pi sqrt(lambda(4-lambda)))",
        "near_zero": "N(lambda)~sqrt(lambda)/pi",
        "novikov_shubin_convention": "alpha=2 liminf log(N(lambda)-N(0))/log(lambda)=1",
        "heat_trace": "exp(-2t) I_0(2t)",
        "fk_log_determinant_laplacian": 0,
        "l2_torsion": 0,
        "rows": rows,
    }


def circle_quadrature_packet(points=20000):
    # Midpoints avoid the logarithmic singularity and give a transparent check.
    logs = []
    for j in range(points):
        theta = 2.0 * math.pi * (j + 0.5) / points
        logs.append(math.log(4.0 * math.sin(theta / 2.0) ** 2))
    lambdas = [10.0 ** (-power / 2.0) for power in range(1, 49)]
    ratios = []
    for lam in lambdas:
        nval = circle_laplacian_cdf(lam)
        ratios.append({
            "lambda": lam,
            "cdf": nval,
            "cdf_over_sqrt_lambda": nval / math.sqrt(lam),
            "ns_doubled_slope": 2.0 * math.log(nval) / math.log(lam),
        })
    return {
        "midpoint_points": points,
        "numeric_log_moment": sum(logs) / points,
        "exact_log_moment": 0,
        "near_zero_rows": ratios,
        "target_coefficient": 1.0 / math.pi,
        "target_ns": 1.0,
    }


def weak_log_counterexample(ns=(2, 4, 8, 16, 32)):
    rows = []
    for n in ns:
        epsilon = math.exp(-(n ** 2)) if n <= 16 else 0.0
        # Exact log moment is used: floating underflow is not semantic evidence.
        rows.append({
            "n": n,
            "measure": f"(1-1/{n}) delta_1 + (1/{n}) delta_exp(-{n*n})",
            "mass_near_zero": Q(1, n),
            "weak_limit": "delta_1",
            "log_moment": -n,
            "floating_epsilon": epsilon,
        })
    return {
        "family": rows,
        "theorem": "mu_n converges weakly to delta_1 while int log(lambda)dmu_n=-n",
        "consequence": "weak spectral convergence does not imply determinant convergence",
        "required_extra": "uniform logarithmic integrability/determinant-class control",
    }


def addressed_two_vertex_spectrum():
    # Delta=[[1,-1],[-1,1]] has eigenvalues 0,2. Both address projections have
    # spectral weight 1/2 at each eigenvalue; their sum is the global trace.
    return {
        "operator": [[1, -1], [-1, 1]],
        "global_measure": [{"lambda": 0, "weight": 1}, {"lambda": 2, "weight": 1}],
        "local_measures": {
            "v0": [{"lambda": 0, "weight": Q(1, 2)}, {"lambda": 2, "weight": Q(1, 2)}],
            "v1": [{"lambda": 0, "weight": Q(1, 2)}, {"lambda": 2, "weight": Q(1, 2)}],
        },
        "sum_rule": "mu_Delta=sum_e mu_(Delta,e)",
        "address_dependence": "local measures depend on the chosen incidence projections",
        "global_invariance": "the summed trace spectral measure is basis independent",
    }


def hilbert_complex_schema():
    return {
        "schema": "TraceSpectralHilbertComplex-v1",
        "fields": {
            "algebra": "finite von Neumann algebra (M,tau)",
            "chain_modules": "finitely generated Hilbert M-modules C_k",
            "differentials": "closed densely defined M-linear d_k with d_(k-1)d_k=0",
            "laplacians": "Delta_k=d_k^*d_k+d_(k+1)d_(k+1)^*",
            "address_projections": "orthogonal p_(k,e), sum_e p_(k,e)=1 when incidence-resolved",
            "filtration": "optional F_a compatible with domains",
            "local_system": "optional unitary twist omega",
        },
        "observers": {
            "rank": "dim_M C_k",
            "betti": "tau(E_{Delta_k}({0}))",
            "spectral_cdf": "N_k(lambda)=tau(E_[0,lambda](Delta_k))",
            "local_spectral": "N_(k,e)(lambda)=tau(p_(k,e)E_[0,lambda](Delta_k)p_(k,e))",
            "heat": "tau(exp(-t Delta_k))",
            "novikov_shubin": "near-zero asymptotics after subtracting N_k(0)",
            "determinant": "integral_(0,infty) log(lambda) dmu_k when logarithmically integrable",
            "torsion": "guarded alternating determinant combination in an acyclic/determinant-class sector",
        },
        "hard_separations": [
            "integer chain degree versus real trace dimension",
            "zero-frequency Betti mass versus nonzero spectral distribution",
            "global trace measure versus addressed local decomposition",
            "weak spectral convergence versus logarithmic determinant convergence",
            "scalar matrix determinant versus chain Fuglede-Kadison determinant",
        ],
    }


# ---------------------------------------------------------------------------
# Bass--Serre spectral continuation


def biregular_cavity(d_left, d_right, energy, eta=1e-3, iterations=4000):
    z = complex(energy, eta)
    h_left = 1.0 / z
    h_right = 1.0 / z
    for _ in range(iterations):
        raw_left = 1.0 / (z - (d_left - 1) * h_right)
        raw_right = 1.0 / (z - (d_right - 1) * h_left)
        # Damping selects the Herglotz fixed point and prevents the in-spectrum
        # two-cycle of the undamped continued-fraction iteration.
        new_left = 0.5 * h_left + 0.5 * raw_left
        new_right = 0.5 * h_right + 0.5 * raw_right
        if max(abs(new_left - h_left), abs(new_right - h_right)) < 1e-14:
            h_left, h_right = new_left, new_right
            break
        h_left, h_right = new_left, new_right
    g_left = 1.0 / (z - d_left * h_right)
    g_right = 1.0 / (z - d_right * h_left)
    w_left = d_right / (d_left + d_right)
    w_right = d_left / (d_left + d_right)
    g = w_left * g_left + w_right * g_right
    return {
        "energy": energy,
        "eta": eta,
        "left_density": max(0.0, -g_left.imag / math.pi),
        "right_density": max(0.0, -g_right.imag / math.pi),
        "balanced_density": max(0.0, -g.imag / math.pi),
        "cavity_residual": max(abs(h_left - 1.0 / (z - (d_left - 1) * h_right)),
                               abs(h_right - 1.0 / (z - (d_right - 1) * h_left))),
    }


def bass_serre_spectral_packet():
    rows = [biregular_cavity(2, 3, -3.2 + 0.1 * j) for j in range(65)]
    trace_weights = [Q(1, 2), Q(1, 3)]
    normalized = [value / sum(trace_weights) for value in trace_weights]
    return {
        "tree": "(2,3)-biregular Bass-Serre tree of C2*C3",
        "operator": "adjacency; this is not silently identified with the chain Laplacian",
        "cavity_equations": ["h_2=1/(z-h_3)", "h_3=1/(z-2h_2)"],
        "unimodular_type_weights": [Q(3, 5), Q(2, 5)],
        "normalized_stabilizer_trace_weights": normalized,
        "weights_agree": normalized == [Q(3, 5), Q(2, 5)],
        "interpretation": "reciprocal stabilizer mass selects the canonical balanced root law",
        "samples": rows,
        "status": "exact weight theorem plus numerical resolvent probe",
    }


# ---------------------------------------------------------------------------
# Catalan, associahedral, Temperley--Lieb, braid, and trace calculations


def full_binary_trees(leaves):
    if leaves == 1:
        return ("x",)
    out = []
    for left_leaves in range(1, leaves):
        right_leaves = leaves - left_leaves
        for left in full_binary_trees(left_leaves):
            for right in full_binary_trees(right_leaves):
                out.append((left, right))
    return tuple(out)


def tree_dyck(tree):
    if tree == "x":
        return ""
    left, right = tree
    return "(" + tree_dyck(left) + ")" + tree_dyck(right)


def dyck_pairing(word):
    stack = []
    pairs = []
    for index, symbol in enumerate(word):
        if symbol == "(":
            stack.append(index)
        else:
            pairs.append(tuple(sorted((stack.pop(), index))))
    if stack:
        raise ValueError("unbalanced Dyck word")
    return tuple(sorted(pairs))


def noncrossing_pairings(points):
    if points == 0:
        return ((),)
    out = []
    for partner in range(1, points, 2):
        for inside in noncrossing_pairings(partner - 1):
            for outside in noncrossing_pairings(points - partner - 1):
                pairs = [(0, partner)]
                pairs.extend((a + 1, b + 1) for a, b in inside)
                pairs.extend((a + partner + 1, b + partner + 1) for a, b in outside)
                out.append(tuple(sorted(tuple(sorted(pair)) for pair in pairs)))
    return tuple(out)


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def _position_label(n, position):
    if position < n:
        return ("T", position)
    return ("B", 2 * n - 1 - position)


def _label_position(n, label):
    side, index = label
    return index if side == "T" else 2 * n - 1 - index


def identity_pairing(n):
    return tuple(sorted(tuple(sorted((_label_position(n, ("T", i)),
                                      _label_position(n, ("B", i))))) for i in range(n)))


def tl_generator_pairing(n, index):
    pairs = [((_label_position(n, ("T", index))), _label_position(n, ("T", index + 1))),
             ((_label_position(n, ("B", index))), _label_position(n, ("B", index + 1)))]
    for i in range(n):
        if i not in (index, index + 1):
            pairs.append((_label_position(n, ("T", i)), _label_position(n, ("B", i))))
    return tuple(sorted(tuple(sorted(pair)) for pair in pairs))


class UnionFind:
    def __init__(self):
        self.parent = {}

    def add(self, item):
        self.parent.setdefault(item, item)

    def find(self, item):
        parent = self.parent[item]
        if parent != item:
            self.parent[item] = self.find(parent)
        return self.parent[item]

    def union(self, left, right):
        self.add(left)
        self.add(right)
        left, right = self.find(left), self.find(right)
        if left != right:
            self.parent[right] = left


def tl_multiply(n, upper, lower):
    uf = UnionFind()

    def node(layer, label):
        side, index = _position_label(n, label)
        if layer == 0:
            return ("top", index) if side == "T" else ("mid", index)
        return ("mid", index) if side == "T" else ("bottom", index)

    for a, b in upper:
        uf.union(node(0, a), node(0, b))
    for a, b in lower:
        uf.union(node(1, a), node(1, b))
    components = defaultdict(list)
    for item in uf.parent:
        components[uf.find(item)].append(item)
    result = []
    loops = 0
    for members in components.values():
        outer = [item for item in members if item[0] in ("top", "bottom")]
        if not outer:
            loops += 1
            continue
        if len(outer) != 2:
            raise AssertionError((members, outer))
        labels = []
        for side, index in outer:
            labels.append(_label_position(n, ("T" if side == "top" else "B", index)))
        result.append(tuple(sorted(labels)))
    return loops, tuple(sorted(result))


def tl_closure_loops(n, diagram):
    uf = UnionFind()
    for a, b in diagram:
        uf.union(_position_label(n, a), _position_label(n, b))
    for i in range(n):
        uf.union(("T", i), ("B", i))
    return len({uf.find(item) for item in uf.parent})


def tl_packet(max_n=6):
    counts = []
    checks = []
    for n in range(1, max_n + 1):
        basis = noncrossing_pairings(2 * n)
        counts.append({"n": n, "basis_count": len(basis), "catalan": catalan(n)})
        checks.append(len(basis) == catalan(n))
    n = 4
    identity = identity_pairing(n)
    generators = [tl_generator_pairing(n, i) for i in range(n - 1)]
    generator_squares = [tl_multiply(n, generator, generator) for generator in generators]
    distant_commute = tl_multiply(n, generators[0], generators[2]) == tl_multiply(n, generators[2], generators[0])
    left = tl_multiply(n, tl_multiply(n, generators[0], generators[1])[1], generators[0])
    right = (0, generators[0])
    trace_collides = tl_closure_loops(n, generators[0]) == tl_closure_loops(n, generators[1])
    return {
        "basis_counts": counts,
        "counts_exact": all(checks),
        "tl4_identity": identity,
        "tl4_generators": generators,
        "relations": {
            "e_i_squared": generator_squares,
            "square_has_one_loop_and_same_diagram": all(loops == 1 and diagram == generators[i]
                                                              for i, (loops, diagram) in enumerate(generator_squares)),
            "distant_commute": distant_commute,
            "e0e1e0_equals_e0": left == right,
        },
        "markov_trace_collision": {
            "left": "e0", "right": "e1", "distinct": generators[0] != generators[1],
            "closure_loops": tl_closure_loops(n, generators[0]), "same_trace": trace_collides,
        },
    }


def k7_tl_bijection_packet():
    trees = full_binary_trees(7)
    words = [tree_dyck(tree) for tree in trees]
    pairings = [dyck_pairing(word) for word in words]
    tl6 = noncrossing_pairings(12)
    diagonals = []
    for i in range(8):
        for j in range(i + 1, 8):
            if j == i + 1 or (i == 0 and j == 7):
                continue
            diagonals.append((i, j))
    return {
        "k7_vertices": len(trees),
        "tl6_basis": len(tl6),
        "catalan_6": catalan(6),
        "dyck_words_unique": len(set(words)),
        "pairings_unique": len(set(pairings)),
        "same_pairing_set": set(pairings) == set(tl6),
        "bijection": "seven-leaf binary tree -> Dyck word -> noncrossing pairing on 12 boundary points",
        "k7_facets_as_octagon_diagonals": diagonals,
        "facet_count": len(diagonals),
        "guard": "the vertex-set bijection does not identify K7 face incidence with TL6 multiplication",
        "first_ten": [{"tree": repr(tree), "dyck": word, "pairing": pairing}
                      for tree, word, pairing in zip(trees[:10], words[:10], pairings[:10])],
    }


def _pclean(poly):
    return {power: coefficient for power, coefficient in poly.items() if coefficient}


def padd(left, right):
    result = defaultdict(int, left)
    for power, coefficient in right.items():
        result[power] += coefficient
    return _pclean(dict(result))


def pmul(left, right):
    result = defaultdict(int)
    for lp, lc in left.items():
        for rp, rc in right.items():
            result[lp + rp] += lc * rc
    return _pclean(dict(result))


def ppow(poly, exponent):
    result = {0: 1}
    for _ in range(exponent):
        result = pmul(result, poly)
    return result


def lc_add(left, right):
    result = dict(left)
    for diagram, coefficient in right.items():
        result[diagram] = padd(result.get(diagram, {}), coefficient)
        if not result[diagram]:
            del result[diagram]
    return result


def lc_mul(n, left, right, delta):
    result = {}
    for ldiagram, lcoefficient in left.items():
        for rdiagram, rcoefficient in right.items():
            loops, diagram = tl_multiply(n, ldiagram, rdiagram)
            coefficient = pmul(pmul(lcoefficient, rcoefficient), ppow(delta, loops))
            result = lc_add(result, {diagram: coefficient})
    return result


def braid_tl_packet():
    n = 3
    identity = identity_pairing(n)
    e0, e1 = (tl_generator_pairing(n, i) for i in range(2))
    delta = {2: -1, -2: -1}
    b0 = {identity: {1: 1}, e0: {-1: 1}}
    b1 = {identity: {1: 1}, e1: {-1: 1}}
    left = lc_mul(n, lc_mul(n, b0, b1, delta), b0, delta)
    right = lc_mul(n, lc_mul(n, b1, b0, delta), b1, delta)
    return {
        "representation": "sigma_i -> A*1 + A^(-1)e_i",
        "loop_parameter": "delta=-A^2-A^(-2)",
        "braid_relation_exact": left == right,
        "left_terms": len(left),
        "right_terms": len(right),
        "pipeline": ["colored braid groupoid", "Hecke/Kauffman bracket quotient", "Temperley-Lieb",
                     "closure fold", "Markov trace", "Jones polynomial"],
        "losses": ["closure forgets open boundary", "trace forgets diagram address",
                   "polynomial is not the standard invariant"],
    }


# ---------------------------------------------------------------------------
# Subfactor standard-invariant and common L2 framework


def tlj_beta0(n):
    if n == math.inf:
        return {"exact": "0", "numeric": 0.0}
    if n == 3:
        return {"exact": "1/2", "numeric": 0.5}
    if n == 4:
        return {"exact": "(5-sqrt(5))/10", "numeric": (5.0 - math.sqrt(5.0)) / 10.0}
    value = 4.0 * math.sin(math.pi / (n + 1)) ** 2 / (n + 1)
    return {"exact": f"4 sin^2(pi/{n+1})/{n+1}", "numeric": value}


def fuss_beta1(n, m):
    left, right = tlj_beta0(n), tlj_beta0(m)
    value = 1.0 - left["numeric"] - right["numeric"]
    exact = f"1-({left['exact']})-({right['exact']})"
    if n == 3 and m == 3:
        exact = "0"
    elif n == 4 and m == 4:
        exact = "1/sqrt(5)"
    elif n == math.inf and m == math.inf:
        exact = "1"
    return {"n": "infinity" if n == math.inf else n,
            "m": "infinity" if m == math.inf else m,
            "exact": exact, "numeric": value}


def subfactor_l2_packet():
    controls = [
        {"kind": "TLJ", "parameter": "A_infinity/delta=2", "beta0": tlj_beta0(math.inf),
         "higher": 0, "role": "amenable vanishing control"},
        {"kind": "Fuss-Catalan", **fuss_beta1(3, 3), "role": "zero boundary control"},
        {"kind": "Fuss-Catalan", **fuss_beta1(4, 4), "role": "positive algebraic control"},
        {"kind": "Fuss-Catalan", **fuss_beta1(math.inf, math.inf), "role": "unit positive control"},
    ]
    return {
        "common_receiver": "tube algebra / quasi-regular symmetric enveloping inclusion",
        "recoveries": ["countable group cohomology", "measured equivalence-relation L2 theory",
                       "subfactor standard-invariant L2 theory"],
        "source_authorized_formula": {
            "TLJ": "beta_k=0 for k>=1; beta0(A_n)=4 sin^2(pi/(n+1))/(n+1), beta0(A_infinity)=0",
            "free_product": "beta1(X*Y)=beta1(X)+beta1(Y)+1-beta0(X)-beta0(Y)",
            "Fuss_Catalan": "only beta1 can be nonzero in the stated controls",
        },
        "controls": controls,
        "group_control": {
            "object": "C2*C3", "beta0_factors": [Q(1, 2), Q(1, 3)],
            "beta1_factors": [0, 0], "beta1_free_product": Q(1, 6),
        },
        "bridge_theorem": "the same free-product defect 1-beta0(X)-beta0(Y) yields group and subfactor witnesses",
        "authority": "formula transported from Popa-Shlyakhtenko-Vaes; evaluations checked natively",
    }


def planar_standard_invariant_schema():
    return {
        "schema": "PlanarStandardInvariantPsRDIC-v1",
        "objects_per_dimension": {
            "0": "II_1 factors/algebra objects and sectors",
            "1": "finite-index bimodules/correspondences",
            "2": "intertwiners between bimodule words",
            "3+": "associators, planar isotopies, exchange relations, and proof/coherence cells",
        },
        "independent_gradings": {
            "chain_degree": "bar/homological degree",
            "box_degree": "number of boundary pairs in P_(n,+/-)",
            "tower_depth": "Jones basic-construction level",
            "word_length": "tube/bar tensor length",
            "categorical_dimension": "positive real trace dimension",
            "spectral_scale": "lambda or heat time",
        },
        "operations": [
            "planar tangle insertion", "horizontal tensor product", "vertical composition",
            "rotation/star", "cup/cap", "conditional expectation", "Jones projection",
            "tube multiplication", "bar boundary", "closure/Markov trace",
        ],
        "carriers": [
            "Jones tower", "planar box spaces", "bimodule tensor category", "principal graph shadow",
            "symmetric enveloping inclusion", "tube algebra", "graphical bar complex",
        ],
        "guards": [
            "principal graph is not the full standard invariant",
            "positivity and sphericality are not inferred from combinatorics",
            "higher proof cells are not asserted to be native higher intertwiners",
            "Jones polynomial is a lossy scalar observer after closure",
        ],
    }


def graphical_bar_schema():
    return {
        "schema": "GraphicalTubeBarComplex-v1",
        "degree_n": "balanced tensor products of n tube-algebra arrows over the base algebra",
        "faces": "multiply adjacent arrows; endpoint faces use augmentations/modules",
        "degeneracies": "insert local identity tubes",
        "boundary": "alternating sum of face maps",
        "boundary_square": "zero by simplicial identities where domains are defined",
        "trace_rank": "von Neumann dimension over the symmetric enveloping inclusion",
        "laplacian": "requires a chosen Hilbert completion and adjointable closed boundary",
        "addressing": "retain box colors, sector words, tangle occurrence, and bar position",
        "status": "typed construction contract; analytic completion remains source/receiver guarded",
    }


def free_product_defect_family():
    rows = []
    for left, right in ((Q(1, 2), Q(1, 3)), (Q(1, 2), Q(1, 2)), (Q(0), Q(0))):
        rows.append({"beta0_left": left, "beta0_right": right,
                     "beta1_factors": [0, 0], "defect": 1 - left - right})
    return {
        "formula": "beta1(X*Y)=beta1(X)+beta1(Y)+1-beta0(X)-beta0(Y)",
        "finite_group_client": rows[0],
        "boundary_client": rows[1],
        "diffuse_client": rows[2],
        "rows": rows,
        "interpretation": "free composition creates one loop, corrected by connected zero-degree masses",
    }


__all__ = [name for name in globals() if not name.startswith("_")]
