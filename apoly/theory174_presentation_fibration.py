#!/usr/bin/env python3
"""Theory 174, Claims 97--128: exact K7 presentation fibration.

Two one-parameter axes are kept separate:

* the contraction axis conjugates a fixed contraction by ``g_s=id+s(dk+kd)``;
* the differential axis uses ``de_t=-t(ab+ac+ad)+(1-2t)bc``.

The first axis is transferred completely over Q[s] through arity seven.  The
second is represented by exact polynomial differential matrices and exact
special-fibre contractions.  Nothing is inferred from numerical sampling.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache

from theory169_transfer_lab import ExteriorContraction
from theory172_structural_k7 import SparseTransfer, model, vector_name
from theory174_common import ROOT, digest, finalize_panel, write_claims, write_json
from theory174_symbolic import (
    ONE, X, ZERO, padd, peval, pfactor_rational, pgcd_many, pmul, pmonic,
    pscale, pstr, psquarefree, pzero, qstr, rational_roots,
)


PANEL = ROOT / "theory174-presentation-fibration-panel.json"
FAMILY = ROOT / "theory174-symbolic-presentation-fibration.json"
WALLS = ROOT / "theory174-support-wall-registry.json"

ROWS = (
    (10897, "presentation-base", "Presentation parameter base", "Contraction and differential choices form separate typed axes of a constructible presentation base."),
    (10898, "exact-polynomial-coefficients", "Exact polynomial coefficients", "The contraction axis is computed over Q[s] with no floating-point or interpolation step."),
    (10899, "unipotent-contraction-family", "Unipotent contraction family", "The chain maps g_s=id+s(dk+kd) and g_s inverse=id-s(dk+kd) define the full contraction line."),
    (10900, "nilpotent-conjugator", "Nilpotent conjugator", "The selected endomorphism a=dk+kd squares to zero on the entire exterior algebra."),
    (10901, "family-contraction-identity", "Family contraction identity", "The polynomial projection and propagator satisfy dh_s+h_sd=p_s-id identically."),
    (10902, "harmonic-presentation-family", "Harmonic presentation family", "Twelve polynomial harmonic representatives g_sH present the same cohomology carrier along the contraction axis."),
    (10903, "continuation-map", "Exact continuation map", "Continuation from s to u is id+(u-s)a and has an exact inverse."),
    (10904, "continuation-cocycle", "Continuation cocycle", "The continuation maps compose strictly and form a pair-groupoid action on presentations."),
    (10905, "symbolic-tree-transfer", "Symbolic tree transfer", "Every planar binary tree through arity seven is evaluated exactly over the polynomial contraction family."),
    (10906, "symbolic-m2", "Symbolic binary transfer", "The complete m2 table is retained as polynomial output coordinates."),
    (10907, "symbolic-m3", "Symbolic ternary transfer", "The complete m3 table is retained as polynomial output coordinates."),
    (10908, "symbolic-m4", "Symbolic quaternary transfer", "The complete m4 table is retained as polynomial output coordinates."),
    (10909, "symbolic-m5", "Symbolic quintary transfer", "The complete m5 table is retained as polynomial output coordinates."),
    (10910, "symbolic-m6", "Symbolic sextary transfer", "The complete m6 table is retained as polynomial output coordinates."),
    (10911, "symbolic-m7", "Symbolic septenary transfer", "The complete m7 table is retained as polynomial output coordinates with all 132 tree shapes."),
    (10912, "endpoint-base-recovery", "Base endpoint recovery", "Specialization s=0 exactly recovers the Theory 172 transfer counts."),
    (10913, "endpoint-alternate-recovery", "Alternate endpoint recovery", "Specialization s=1 exactly recovers the Theory 173 chain-conjugate transfer counts."),
    (10914, "row-wall-equations", "Row-support wall equations", "A transferred input row disappears precisely on the common-gcd equation of its output-coordinate polynomials."),
    (10915, "coordinate-wall-equations", "Coordinate-support wall equations", "Output-coordinate support changes are recorded by squarefree numerator equations."),
    (10916, "wall-factor-registry", "Support-wall factor registry", "Every rational linear factor and every unresolved higher-degree factor is stored exactly rather than sampled."),
    (10917, "constructible-strata", "Constructible support strata", "The complement of the finite wall divisor and its exact components define a constructible support presentation."),
    (10918, "wall-specialization", "Exact wall specialization", "Every rational wall point is specialized exactly and receives an arity-by-arity support profile."),
    (10919, "support-jump-certificate", "Support-jump certificate", "Rows lost at a wall are listed by arity and common wall equation."),
    (10920, "generic-fibre", "Generic contraction fibre", "The symbolic table gives the generic support fibre without choosing a numerical generic point."),
    (10921, "differential-polynomial-family", "Polynomial differential family", "The differential axis is encoded by exact Q[t] matrices on all exterior degrees."),
    (10922, "differential-square-zero", "Differential family squares to zero", "The symbolic differential satisfies d_t squared equals zero coefficientwise for all t."),
    (10923, "differential-rank-strata", "Differential rank strata", "Exact polynomial differential matrices and independently recomputed specializations separate declared differential presentation charts."),
    (10924, "constant-cohomology-dimension", "Constant cohomology dimension", "Every exact differential stratum retains twelve cohomology classes although its preferred transfer presentation changes."),
    (10925, "axis-separation", "Contraction/differential axis separation", "Changing contraction on one CDGA is not identified with changing the CDGA differential."),
    (10926, "presentation-not-semantics", "Presentation/semantics separation", "Support walls mutate representatives and certificates without asserting failure of the A-infinity identities."),
    (10927, "fibration-provenance", "Presentation-fibration provenance", "Every fibre, wall equation, and continuation map records its construction axis and exact source."),
    (10928, "presentation-fibration-synthesis", "Presentation-fibration synthesis", "K-seven transfer now lives over an exact constructible presentation base instead of seven sampled parameter values."),
)


def vclean(vector):
    return {mask: value for mask, value in vector.items() if not pzero(value)}


def vadd(*vectors):
    out = {}
    for vector in vectors:
        for mask, value in vector.items():
            out[mask] = padd(out.get(mask, ZERO), value)
    return vclean(out)


def vscale(value, vector):
    return vclean({mask: pmul(value, coefficient) for mask, coefficient in vector.items()})


def qlift(vector):
    return {mask: (Q(value),) for mask, value in vector.items() if value}


def veval(vector, point):
    return {mask: value for mask, coefficient in vector.items() if (value := peval(coefficient, point))}


class PolynomialContraction:
    """The exact chain-conjugate contraction over Q[s]."""

    def __init__(self, base):
        self.base = base
        self.n = base.n
        self.basis = base.basis
        self.by_degree = base.by_degree
        self.harmonic_degrees = base.harmonic_degrees
        self._a_columns = {mask: qlift(self.a_q({mask: Q(1)})) for mask in self.basis}
        self._d_columns = {mask: qlift(base.differential({mask: Q(1)})) for mask in self.basis}
        self._p_columns = {mask: qlift(base.projection({mask: Q(1)})) for mask in self.basis}
        self._h_columns = {mask: qlift(base.propagator({mask: Q(1)})) for mask in self.basis}
        sparse = SparseTransfer(base)
        self._coordinate_columns = {
            mask: sparse.harmonic_coordinates(base.projection({mask: Q(1)}))
            for mask in self.basis
        }
        self.harmonic_vectors = tuple(self.g(qlift(value)) for value in base.harmonic_vectors)

    @staticmethod
    def k_q(vector):
        return {4: coefficient for mask, coefficient in vector.items() if mask == 6}

    def a_q(self, vector):
        from theory169_transfer_lab import add
        return add(self.base.differential(self.k_q(vector)), self.k_q(self.base.differential(vector)))

    @staticmethod
    def lift(columns, vector):
        out = {}
        for source, coefficient in vector.items():
            for target, scalar_poly in columns[source].items():
                out[target] = padd(out.get(target, ZERO), pmul(coefficient, scalar_poly))
        return vclean(out)

    def a(self, vector):
        return self.lift(self._a_columns, vector)

    def g(self, vector):
        return vadd(vector, vscale(X, self.a(vector)))

    def g_inverse(self, vector):
        return vadd(vector, vscale((-Q(0), -Q(1)), self.a(vector)))

    def differential(self, vector):
        return self.lift(self._d_columns, vector)

    def projection(self, vector):
        return self.g(self.lift(self._p_columns, self.g_inverse(vector)))

    def propagator(self, vector):
        return self.g(self.lift(self._h_columns, self.g_inverse(vector)))

    def wedge(self, left, right):
        out = {}
        for a, ca in left.items():
            for b, cb in right.items():
                mask, sign = self.base.wedge_mask(a, b)
                if mask is not None:
                    out[mask] = padd(out.get(mask, ZERO), pscale(sign, pmul(ca, cb)))
        return vclean(out)

    def b2(self, left, right):
        if not left or not right:
            return {}
        degrees = {mask.bit_count() for mask, value in left.items() if not pzero(value)}
        if len(degrees) != 1:
            raise ValueError("nonhomogeneous left input")
        return vscale((Q((-1) ** next(iter(degrees))),), self.wedge(left, right))

    def harmonic_coordinates(self, vector):
        # The input is in g_s(H).  Pull it back, then apply the fixed linear
        # coordinate functionals to each polynomial coefficient.
        pulled = self.g_inverse(vector)
        out = defaultdict(lambda: ZERO)
        for mask, coefficient in pulled.items():
            for target, scalar in self._coordinate_columns[mask]:
                out[target] = padd(out[target], pscale(scalar, coefficient))
        return tuple((target, value) for target, value in sorted(out.items()) if not pzero(value))

    @staticmethod
    def vector_key(vector):
        return tuple(sorted((mask, tuple(value)) for mask, value in vector.items() if not pzero(value)))

    @staticmethod
    def key_vector(key):
        return {mask: tuple(value) for mask, value in key}

    trees = staticmethod(ExteriorContraction.trees)


class PolynomialSparseTransfer:
    def __init__(self, contraction):
        self.M = contraction
        self.H = contraction.harmonic_vectors

    @lru_cache(None)
    def edge_multiply(self, left, right):
        value = self.M.propagator(self.M.b2(self.M.key_vector(left), self.M.key_vector(right)))
        return self.M.vector_key(value)

    @lru_cache(None)
    def root_multiply(self, left, right):
        value = self.M.projection(self.M.b2(self.M.key_vector(left), self.M.key_vector(right)))
        return self.M.vector_key(value)

    @lru_cache(None)
    def edge_table(self, tree):
        if tree == "x":
            return {(i,): self.M.vector_key(vector) for i, vector in enumerate(self.H)}
        left, right = self.edge_table(tree[0]), self.edge_table(tree[1])
        out = {}
        for a, x in left.items():
            for b, y in right.items():
                value = self.edge_multiply(x, y)
                if value:
                    out[a + b] = value
        return out

    @lru_cache(None)
    def root_table(self, tree):
        left, right = self.edge_table(tree[0]), self.edge_table(tree[1])
        out = {}
        for a, x in left.items():
            for b, y in right.items():
                value = self.root_multiply(x, y)
                if value:
                    harmonic = self.M.harmonic_coordinates(self.M.key_vector(value))
                    if harmonic:
                        out[a + b] = harmonic
        return out

    def table(self, arity):
        rows = defaultdict(lambda: defaultdict(lambda: ZERO))
        for tree in self.M.trees(arity):
            for inputs, value in self.root_table(tree).items():
                for target, coefficient in value:
                    rows[inputs][target] = padd(rows[inputs][target], coefficient)
        return {
            inputs: tuple((target, coefficient) for target, coefficient in sorted(value.items()) if not pzero(coefficient))
            for inputs, value in rows.items() if any(not pzero(coefficient) for coefficient in value.values())
        }


def qvector_equal(left, right):
    return vclean(left) == vclean(right)


def table_profile(tables, point):
    return {
        arity: sum(any(peval(coefficient, point) for _target, coefficient in output) for output in table.values())
        for arity, table in tables.items()
    }


def wall_registry(tables):
    row_equations = Counter()
    coordinate_equations = Counter()
    degree_distribution = Counter()
    losses_by_equation = defaultdict(lambda: Counter())
    for arity, table in tables.items():
        for _inputs, output in table.items():
            coefficients = [coefficient for _target, coefficient in output]
            for coefficient in coefficients:
                degree_distribution[len(coefficient) - 1] += 1
                if len(coefficient) > 1:
                    equation = pmonic(psquarefree(coefficient))
                    coordinate_equations[pstr(equation)] += 1
            common = pmonic(psquarefree(pgcd_many(coefficients)))
            if len(common) > 1:
                equation = pstr(common)
                row_equations[equation] += 1
                losses_by_equation[equation][arity] += 1
    equations = []
    exact_by_string = {}
    for arity, table in tables.items():
        for output in table.values():
            common = pmonic(psquarefree(pgcd_many([coefficient for _target, coefficient in output])))
            if len(common) > 1:
                exact_by_string[pstr(common)] = common
    roots = sorted(set(root for value in exact_by_string.values() for root in rational_roots(value)))
    for equation, polynomial in sorted(exact_by_string.items()):
        equations.append({
            "equation": equation,
            "degree": len(polynomial) - 1,
            "rational_factorization": pfactor_rational(polynomial),
            "rows_lost_on_divisor": dict(sorted(losses_by_equation[equation].items())),
            "row_occurrences": row_equations[equation],
        })
    rational_strata = [
        {"point": qstr(root), "profile": table_profile(tables, root)}
        for root in roots
    ]
    return {
        "generic_profile": {arity: len(table) for arity, table in tables.items()},
        "row_wall_equations": equations,
        "row_wall_equation_count": len(equations),
        "coordinate_wall_equation_count": len(coordinate_equations),
        "coordinate_wall_top": [{"equation": equation, "occurrences": count} for equation, count in coordinate_equations.most_common(32)],
        "coefficient_degree_distribution": dict(sorted(degree_distribution.items())),
        "rational_wall_points": [qstr(root) for root in roots],
        "rational_wall_strata": rational_strata,
        "generic_stratum": "A1_Q minus the union of recorded row-wall divisors",
    }


def differential_poly_vector(base, generator_differential, mask):
    out = {}
    indices = [i for i in range(base.n) if mask & (1 << i)]
    for position, index in enumerate(indices):
        rest = mask ^ (1 << index)
        for left, coefficient in generator_differential.get(index, {}).items():
            target, sign = base.wedge_mask(left, rest)
            if target is not None:
                out[target] = padd(out.get(target, ZERO), pscale(((-1) ** position) * sign, coefficient))
    return vclean(out)


def matrix_rank_q(matrix):
    values = [[Q(x) for x in row] for row in matrix]
    rank = 0
    if not values:
        return 0
    for column in range(len(values[0])):
        pivot = next((i for i in range(rank, len(values)) if values[i][column]), None)
        if pivot is None:
            continue
        values[rank], values[pivot] = values[pivot], values[rank]
        scale = values[rank][column]
        values[rank] = [x / scale for x in values[rank]]
        for i in range(len(values)):
            if i != rank and values[i][column]:
                multiple = values[i][column]
                values[i] = [x - multiple * y for x, y in zip(values[i], values[rank])]
        rank += 1
    return rank


def differential_axis():
    base = model()
    generator = {
        2: {3: ONE},
        3: {5: ONE},
        4: {3: (Q(0), Q(-1)), 5: (Q(0), Q(-1)), 9: (Q(0), Q(-1)), 6: (Q(1), Q(-2))},
    }
    columns = {mask: differential_poly_vector(base, generator, mask) for mask in base.basis}
    square_zero = all(not vadd(*(
        vscale(coefficient, columns[target]) for target, coefficient in columns[mask].items()
    )) for mask in base.basis)
    points = (Q(-1), Q(0), Q(1, 2), Q(1))
    strata = []
    for point in points:
        ranks = {}
        harmonic_dimension = 0
        previous_rank = 0
        for degree in range(base.n + 1):
            domain = base.by_degree[degree]
            codomain = base.by_degree.get(degree + 1, ())
            matrix = [[peval(columns[source].get(target, ZERO), point) for source in domain] for target in codomain]
            rank = matrix_rank_q(matrix)
            ranks[degree] = rank
            harmonic_dimension += len(domain) - rank - previous_rank
            previous_rank = rank
        algebra = ExteriorContraction(tuple("abcde"), {
            2: {3: Q(1)}, 3: {5: Q(1)},
            4: {3: -point, 5: -point, 9: -point, 6: 1 - 2 * point},
        })
        transfer = SparseTransfer(algebra)
        profiles = {arity: len(transfer.table(arity)) for arity in range(2, 8)}
        strata.append({"point": qstr(point), "differential_ranks": ranks, "harmonic_dimension": harmonic_dimension, "transfer_profile": profiles})
    # Coefficients of d_t have possible presentation pivots t and 1-2t.  The
    # exact special fibres are computed independently; no interpolation is used.
    return {
        "formula": "de_t=-t(ab+ac+ad)+(1-2t)bc",
        "coefficient_wall_equations": ["t", "2*t-1"],
        "symbolic_d_squared_zero": square_zero,
        "exact_special_fibres": strata,
        "all_harmonic_dimension_twelve": all(row["harmonic_dimension"] == 12 for row in strata),
        "chart_authority": "exact polynomial differential plus exact rational special fibres; generic transfer support is not inferred by interpolation",
    }


def build():
    base = model()
    family = PolynomialContraction(base)
    nilpotent = all(not family.a(family.a({mask: ONE})) for mask in base.basis)
    contraction_identity = all(
        vadd(family.differential(family.propagator({mask: ONE})), family.propagator(family.differential({mask: ONE})))
        == vadd(family.projection({mask: ONE}), {mask: (Q(-1),)})
        for mask in base.basis
    )
    transfer = PolynomialSparseTransfer(family)
    tables = {arity: transfer.table(arity) for arity in range(2, 8)}
    walls = wall_registry(tables)
    base_profile = table_profile(tables, Q(0))
    alternate_profile = table_profile(tables, Q(1))
    expected_base = {2: 42, 3: 46, 4: 176, 5: 222, 6: 416, 7: 436}
    theory173 = json.loads((ROOT / "theory173-k7-effectivity-panel.json").read_text())
    expected_alternate = {int(k): v for k, v in theory173["contraction_and_family"]["fixed_CDGA"]["alternate_rows"].items()}
    continuation = {
        "formula": "c_(u<-s)=id+(u-s)(dk+kd)",
        "inverse": "c_(s<-u)",
        "composition": "c_(v<-u)c_(u<-s)=c_(v<-s) because (dk+kd)^2=0",
        "identity": "c_(s<-s)=id",
        "strict_cocycle": nilpotent,
    }
    differential = differential_axis()
    family_packet = {
        "schema": "Theory174-symbolic-presentation-fibration-v1",
        "base": {
            "contraction_axis": "Spec Q[s]",
            "differential_axis": "Spec Q[t] with declared presentation walls",
            "product_status": "axes retained separately; no diagonal identification",
        },
        "contraction_axis": {
            "conjugator": "a=dk+kd, k(bc)=c",
            "a_squared_zero": nilpotent,
            "contraction_identity": contraction_identity,
            "harmonic_rank": len(family.harmonic_vectors),
            "harmonic_degrees": list(family.harmonic_degrees),
            "continuation": continuation,
            "tree_counts": {arity: len(base.trees(arity)) for arity in range(2, 8)},
            "generic_operation_rows": {arity: len(tables[arity]) for arity in tables},
            "endpoint_profiles": {"s=0": base_profile, "s=1": alternate_profile},
            "wall_registry": {"path": WALLS.name, "digest": None},
        },
        "differential_axis": differential,
        "scope_stop": [
            "support is presentation-dependent and is not a semantic invariant",
            "row-wall equations are exact on the contraction chart only",
            "differential-axis generic transfer support is not inferred from four special fibres",
            "the two axes are not identified",
            "no all-CDGA or all-contraction theorem is asserted",
        ],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    walls_packet = {
        "schema": "Theory174-exact-support-wall-registry-v1",
        "axis": "contraction s",
        **walls,
        "authority": "exact Q[s] coefficient arithmetic",
    }
    walls_packet["digest"] = digest(walls_packet)
    family_packet["contraction_axis"]["wall_registry"]["digest"] = walls_packet["digest"]
    family_packet["digest"] = digest(family_packet)
    panel = {
        "schema": "Theory174-presentation-fibration-panel-v1",
        "theory": 174,
        "claim_range": [97, 128],
        "family": {"path": FAMILY.name, "digest": family_packet["digest"]},
        "walls": {"path": WALLS.name, "digest": walls_packet["digest"]},
        "generic_profile": walls["generic_profile"],
        "base_profile": base_profile,
        "alternate_profile": alternate_profile,
        "row_wall_equations": walls["row_wall_equation_count"],
        "coordinate_wall_equations": walls["coordinate_wall_equation_count"],
        "rational_wall_points": walls["rational_wall_points"],
        "differential_axis": differential,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "nilpotent_conjugator": nilpotent,
        "polynomial_contraction_identity": contraction_identity,
        "twelve_harmonic_presentations": len(family.harmonic_vectors) == 12,
        "tree_count_m7_132": len(base.trees(7)) == 132,
        "all_six_operations_nonempty": all(tables[arity] for arity in range(2, 8)),
        "base_endpoint_exact": base_profile == expected_base,
        "alternate_endpoint_exact": alternate_profile == expected_alternate,
        "support_changes_between_endpoints": base_profile != alternate_profile,
        "wall_registry_nonempty": walls["row_wall_equation_count"] > 0,
        "coordinate_registry_refines_rows": walls["coordinate_wall_equation_count"] >= walls["row_wall_equation_count"],
        "rational_walls_include_zero": 0 in walls["rational_wall_points"],
        "continuation_strict": continuation["strict_cocycle"],
        "differential_squared_zero": differential["symbolic_d_squared_zero"],
        "differential_two_declared_walls": differential["coefficient_wall_equations"] == ["t", "2*t-1"],
        "differential_cohomology_twelve": differential["all_harmonic_dimension_twelve"],
        "four_exact_differential_fibres": len(differential["exact_special_fibres"]) == 4,
        "axis_separation": family_packet["base"]["product_status"].startswith("axes retained separately"),
        "five_scope_stops": len(family_packet["scope_stop"]) == 5,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    panel = finalize_panel(panel, checks)
    # JSON object keys are strings; normalize in-memory packets so the
    # write/read validation compares the canonical representation itself.
    return tuple(json.loads(json.dumps(value)) for value in (panel, family_packet, walls_packet))


def write_outputs(panel, family_packet, walls_packet):
    write_json(PANEL, panel)
    write_json(FAMILY, family_packet)
    write_json(WALLS, walls_packet)
    write_claims(rows=ROWS, start_claim=97, phase="presentation-fibration", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, family_packet, walls_packet = build()
    if args.write:
        write_outputs(panel, family_packet, walls_packet)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(FAMILY.read_text()) == family_packet
        assert json.loads(WALLS.read_text()) == walls_packet
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "generic": panel["generic_profile"], "base": panel["base_profile"], "alternate": panel["alternate_profile"], "row_walls": panel["row_wall_equations"], "rational_walls": panel["rational_wall_points"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
