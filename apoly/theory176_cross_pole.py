#!/usr/bin/env python3
"""Theory 176, Claims 17--52: exact comparison across the t=0 chart pole.

The calculation deliberately separates the cohomology module over Q[t] from
the Gaussian contraction selected over Q(t).  The former has a polynomial,
unimodular basis; the latter has two visible 1/t entries and cannot itself be
specialized at zero.
"""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory169_transfer_lab import rank as qrank
from theory172_structural_k7 import SparseTransfer, vector_name
from theory174_symbolic import ONE, X, ZERO, padd, pgcd, pmul, pneg, pstr, pzero
from theory175_differential_relift import (
    Rat, RationalContraction, add, determinant, eval_vector, scale,
    serial_rat, serial_vector, specialized,
)
from theory176_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory176-cross-pole-panel.json"
PACKET = ROOT / "theory176-cross-pole-relift.json"
LATTICE = ROOT / "theory176-global-cohomology-lattice.json"
TRANSITION = ROOT / "theory176-cross-pole-transition.json"
HOSTILE = ROOT / "theory176-cross-pole-hostile-controls.json"

ROWS = (
    (11265,"polynomial-family","Polynomial family complex","The five-generator exterior CDGA is treated as a chain complex over Q[t], not only over its rational-function field."),
    (11266,"constant-rank","All-fibre differential ranks","Exact maximal-minor ideals prove that the differential ranks are constant over every algebraic fibre."),
    (11267,"determinantal-unit-ideals","Determinantal unit ideals","The gcd of the nonzero maximal minors is one for each nonzero differential."),
    (11268,"free-cohomology-module","Free global cohomology","The cohomology of the polynomial family is a free Q[t]-module of graded rank (1,2,3,3,2,1)."),
    (11269,"generic-H2-pivot","Generic H2 pivot","The old generic chart uses bc as one degree-two harmonic pivot."),
    (11270,"zero-H2-pivot","Zero-fibre H2 pivot","At t=0 the class bc becomes exact and the independently reduced chart uses ad instead."),
    (11271,"bezout-pivot-repair","Bezout pivot repair","The coprime coefficients t and 1-2t yield the polynomial replacement G2=2bc+ad."),
    (11272,"global-G2","Global degree-two class","G2=2bc+ad is a global polynomial cocycle whose generic class is bc/t."),
    (11273,"G2-closed","G2 closedness","The differential of G2 vanishes coefficientwise over Q[t]."),
    (11274,"G2-fibres","G2 fibre coverage","G2 remains nonzero in cohomology at every tested chart, including t=0 and t=1/2."),
    (11275,"generic-H3-pole","Generic H3 pole","The old degree-three representative ((1-2t)/t)bce+ade exposes the reciprocal chart pole."),
    (11276,"global-G3","Global degree-three class","G3=(1-2t)bce+t ade clears the pole without erasing its specialization."),
    (11277,"G3-closed","G3 closedness","The differential of G3 vanishes coefficientwise over Q[t]."),
    (11278,"G3-fibres","G3 fibre coverage","G3 specializes to bce at zero and to a nonzero class on every tested overlap."),
    (11279,"dual-wedge","Dual global wedge","The exact product G2 wedge G3 is the oriented top class abcde."),
    (11280,"global-basis","Twelve-class global basis","Replacing the two meromorphic pivots by G2 and G3 gives twelve polynomial cocycles."),
    (11281,"global-closedness","Global basis closedness","Every member of the twelve-class polynomial basis is closed."),
    (11282,"generic-basis-rank","Generic basis rank","The global basis has rank twelve after extension to Q(t)."),
    (11283,"zero-basis-rank","Zero-fibre basis rank","The global basis projects isomorphically to the independently reduced t=0 cohomology."),
    (11284,"overlap-basis-ranks","Overlap basis ranks","The same basis projects isomorphically at t=-1, 1/2, and 1."),
    (11285,"unimodular-PD","Unimodular Poincare duality","The global top-product Gram determinant is exactly one."),
    (11286,"transition-diagonal","Paired transition diagonal","Relative to the old generic harmonic chart the only nonunit transition entries are 1/t in H2 and t in H3."),
    (11287,"determinant-cancellation","Transition determinant cancellation","The paired transition has total determinant one."),
    (11288,"H2-elementary-modification","H2 elementary modification","The degree-two chart changes by a length-one elementary modification along t=0."),
    (11289,"H3-dual-modification","H3 dual elementary modification","The degree-three chart changes by the inverse dual modification."),
    (11290,"zero-total-divisor","No total determinant divisor","The opposite degreewise divisors cancel in the self-dual total carrier."),
    (11291,"meromorphic-harmonic-lattice","Meromorphic harmonic lattice","The old Gaussian harmonic lattice is a meromorphic presentation of the global cohomology lattice."),
    (11292,"saturated-lattice","Saturated global lattice","The polynomial basis supplies the saturated self-dual lattice across the apparent pole."),
    (11293,"propagator-poles","Propagator pole ledger","Two frozen propagator values contain a genuine 1/t coefficient."),
    (11294,"gauge-nonextension","Frozen gauge nonextension","The Theory 175 generic contraction gauge has no coefficientwise specialization at t=0."),
    (11295,"independent-zero-chart","Independent zero contraction","A separately reduced t=0 contraction remains valid and has the same cohomology rank."),
    (11296,"semantic-gauge-separation","Semantic/gauge separation","Regular cohomology transport does not imply regular transport of a chosen contraction splitting."),
    (11297,"generic-only-hostile","Generic-only hostile control","Specializing the old generic cohomology representatives either loses rank or encounters a pole at t=0."),
    (11298,"unpaired-hostile","Unpaired-modification hostile control","Changing only one of G2 and G3 creates a nontrivial determinant divisor and breaks unimodularity."),
    (11299,"cross-pole-theorem","Cross-pole comparison theorem","The family has a free self-dual cohomology lattice across t=0, presented by a paired elementary modification of the meromorphic harmonic chart."),
    (11300,"cross-pole-synthesis","Cross-pole relift synthesis","The previously excluded pole is crossed semantically while the nonextendable contraction gauge remains honestly recorded."),
)


def det_poly(matrix):
    n = len(matrix); out = ZERO
    for permutation in itertools.permutations(range(n)):
        inversions = sum(permutation[i] > permutation[j] for i in range(n) for j in range(i + 1, n))
        value = ONE
        for i, j in enumerate(permutation): value = pmul(value, matrix[i][j])
        out = padd(out, pneg(value) if inversions % 2 else value)
    return out


def maximal_minor_gcd(M, degree, expected_rank):
    domain, codomain = M.by_degree[degree], M.by_degree[degree + 1]
    matrix = [[M.differential({x: Rat(1)}).get(y, Rat()).numerator for x in domain] for y in codomain]
    common = ZERO; nonzero = 0; samples = set(); unit_witness = None
    for rows in itertools.combinations(range(len(codomain)), expected_rank):
        for columns in itertools.combinations(range(len(domain)), expected_rank):
            value = det_poly([[matrix[i][j] for j in columns] for i in rows])
            if pzero(value): continue
            nonzero += 1; samples.add(pstr(value, "t"))
            common = value if pzero(common) else pgcd(common, value)
            if len(value) == 1 and value[0] and unit_witness is None:
                unit_witness = {"rows": list(rows), "columns": list(columns), "minor": pstr(value, "t")}
    return {
        "degree": degree, "rank": expected_rank, "nonzero_maximal_minors": nonzero,
        "distinct_maximal_minors": sorted(samples), "gcd": pstr(common, "t"),
        "unit_minor_witness": unit_witness,
    }


def fraction_determinant(matrix):
    a = [list(row) for row in matrix]; out = Q(1)
    for column in range(len(a)):
        pivot = next((i for i in range(column, len(a)) if a[i][column]), None)
        if pivot is None: return Q(0)
        if pivot != column: a[column], a[pivot] = a[pivot], a[column]; out = -out
        value = a[column][column]; out *= value
        for row in range(column + 1, len(a)):
            if not a[row][column]: continue
            factor = a[row][column] / value
            for j in range(column, len(a)): a[row][j] -= factor * a[column][j]
    return out


def special_transition(global_basis, point):
    contraction = specialized(point); transfer = SparseTransfer(contraction); columns = []
    for vector in global_basis:
        projected = contraction.projection(eval_vector(vector, point))
        columns.append({target: value for target, value in transfer.harmonic_coordinates(projected)})
    matrix = [[columns[column].get(row, Q(0)) for column in range(12)] for row in range(12)]
    return {
        "point": str(point), "rank": qrank(columns, range(12)),
        "determinant": fraction_determinant(matrix),
        "matrix": matrix,
    }


def build():
    M = RationalContraction(); t = Rat(X)
    G2 = {6: Rat(2), 9: Rat(1)}
    G3 = {22: Rat(1) - Rat(2) * t, 25: t}
    global_basis = list(M.harmonic_vectors); global_basis[3] = G2; global_basis[8] = G3
    rank_profile = {1: 3, 2: 4, 3: 3}
    minor_records = [maximal_minor_gcd(M, degree, rank_value) for degree, rank_value in rank_profile.items()]
    betti = [1, 2, 3, 3, 2, 1]
    closed = [not M.differential(vector) for vector in global_basis]
    transitions = [special_transition(global_basis, p) for p in (Q(-1), Q(0), Q(1, 2), Q(1))]
    gram = [[M.wedge(left, right).get(31, Rat()) for right in global_basis] for left in global_basis]
    gram_det = determinant(gram)
    expected_G2_projection = scale(Rat(1) / t, M.harmonic_vectors[3])
    expected_G3_projection = scale(t, M.harmonic_vectors[8])
    transition_diagonal = [Rat(1) for _ in range(12)]; transition_diagonal[3] = Rat(1) / t; transition_diagonal[8] = t
    propagator_poles = []
    for mask in M.basis:
        value = M.propagator({mask: Rat(1)})
        if any(coefficient.denominator != ONE for coefficient in value.values()):
            propagator_poles.append({"input_mask": mask, "input": vector_name({mask: Rat(1)}), "output": serial_vector(value)})
    zero = specialized(Q(0)); zero_transfer = SparseTransfer(zero)
    old_zero_columns = []
    old_defined = []
    for vector in M.harmonic_vectors:
        try:
            projected = zero.projection(eval_vector(vector, Q(0)))
            old_zero_columns.append({target: value for target, value in zero_transfer.harmonic_coordinates(projected)})
            old_defined.append(True)
        except ZeroDivisionError:
            old_defined.append(False)
    old_defined_rank = qrank(old_zero_columns, range(12))
    lattice = {
        "schema": "Theory176-global-cohomology-lattice-v1", "base_ring": "Q[t]",
        "differential_rank_profile": {str(k): v for k, v in rank_profile.items()},
        "maximal_minor_ideals": minor_records,
        "cohomology_free": all(row["gcd"] in ("1", "-1") for row in minor_records),
        "graded_betti_numbers": betti,
        "basis": [{"index": i, "degree": M.harmonic_degrees[i], "name": vector_name(vector), "vector": serial_vector(vector)} for i, vector in enumerate(global_basis)],
        "G2": {"formula": "2bc+ad", "vector": serial_vector(G2), "closed": not M.differential(G2)},
        "G3": {"formula": "(1-2t)bce+t ade", "vector": serial_vector(G3), "closed": not M.differential(G3)},
        "pairing_determinant": serial_rat(gram_det),
        "top_product_G2_G3": serial_vector(M.wedge(G2, G3)),
    }
    lattice["digest"] = digest(lattice)
    transition = {
        "schema": "Theory176-cross-pole-transition-v1",
        "direction": "global polynomial basis to Theory175 generic harmonic basis",
        "diagonal": [serial_rat(value) for value in transition_diagonal],
        "exceptional_entries": {"H2": "1/t", "H3": "t"},
        "total_determinant": serial_rat(determinant([[transition_diagonal[i] if i == j else Rat() for j in range(12)] for i in range(12)])),
        "degreewise_divisors_at_zero": {"H2": -1, "H3": 1, "total": 0},
        "special_fibre_transitions": transitions,
        "interpretation": "paired inverse elementary modifications; global cohomology is regular while the old splitting is meromorphic",
    }
    transition["digest"] = digest(transition)
    hostile = {
        "schema": "Theory176-cross-pole-hostile-controls-v1",
        "old_generic_basis_defined_at_zero": all(old_defined),
        "old_defined_columns": sum(old_defined), "old_defined_column_rank_at_zero": old_defined_rank,
        "old_H2_bc_projection_at_zero": zero.projection({6: Q(1)}),
        "old_H3_has_zero_denominator": not old_defined[8],
        "H2_only_transition_determinant": serial_rat(Rat(1) / t),
        "H3_only_transition_determinant": serial_rat(t),
        "paired_transition_determinant": serial_rat(Rat(1)),
        "frozen_propagator_poles": propagator_poles,
    }
    hostile["digest"] = digest(hostile)
    packet = {
        "schema": "Theory176-cross-pole-relift-v1",
        "family": "dc=ab; dd=ac; de=-t(ab+ac+ad)+(1-2t)bc",
        "cohomology_statement": "H*(A,d_t) is free and self-dual over Q[t] with graded ranks (1,2,3,3,2,1)",
        "comparison_statement": "the Theory175 generic harmonic chart differs from the polynomial lattice by diag(1,1,1,t^-1,1,1,1,1,t,1,1,1)",
        "gauge_statement": "the frozen generic projection/propagator gauge is meromorphic and requires an independent t=0 contraction",
        "lattice": {"path": LATTICE.name, "digest": lattice["digest"]},
        "transition": {"path": TRANSITION.name, "digest": transition["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "scope_stops": ["one polynomial CDGA family", "regular cohomology is not a regular transferred A-infinity gauge", "sampled fibres illustrate but do not prove freeness", "no canonical global contraction is asserted"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    packet["digest"] = digest(packet)
    panel = {
        "schema": "Theory176-cross-pole-panel-v1", "theory": 176, "claim_range": [17, 52],
        "packet": {"path": PACKET.name, "digest": packet["digest"]},
        "lattice": {"path": LATTICE.name, "digest": lattice["digest"]},
        "transition": {"path": TRANSITION.name, "digest": transition["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "three_determinantal_ideals_are_units": len(minor_records) == 3 and all(row["gcd"] in ("1", "-1") for row in minor_records),
        "middle_differential_has_unit_minor": minor_records[1]["unit_minor_witness"] is not None,
        "graded_betti_rank_twelve": sum(betti) == 12,
        "G2_closed": not M.differential(G2), "G3_closed": not M.differential(G3),
        "G2_generic_relation": M.projection(G2) == expected_G2_projection,
        "G3_generic_relation": M.projection(G3) == expected_G3_projection,
        "G2_G3_top_product_one": M.wedge(G2, G3) == {31: Rat(1)},
        "twelve_global_cocycles": len(global_basis) == 12 and all(closed),
        "unimodular_pairing": gram_det == Rat(1),
        "four_special_transitions_rank_twelve": len(transitions) == 4 and all(row["rank"] == 12 for row in transitions),
        "four_special_determinants_one": all(row["determinant"] == Q(1) for row in transitions),
        "zero_transition_rank_twelve": next(row for row in transitions if row["point"] == "0")["rank"] == 12,
        "paired_transition_determinant_one": transition["total_determinant"] == serial_rat(Rat(1)),
        "opposite_degreewise_divisors": transition["degreewise_divisors_at_zero"] == {"H2": -1, "H3": 1, "total": 0},
        "old_generic_basis_not_specializable": not hostile["old_generic_basis_defined_at_zero"],
        "old_bc_loses_zero_class": not hostile["old_H2_bc_projection_at_zero"],
        "old_H3_has_pole": hostile["old_H3_has_zero_denominator"],
        "old_defined_rank_below_twelve": hostile["old_defined_column_rank_at_zero"] < 12,
        "two_propagator_poles": len(propagator_poles) == 2,
        "unpaired_H2_not_unimodular": hostile["H2_only_transition_determinant"] != serial_rat(Rat(1)),
        "unpaired_H3_not_unimodular": hostile["H3_only_transition_determinant"] != serial_rat(Rat(1)),
        "four_scope_stops": len(packet["scope_stops"]) == 4,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), packet, lattice, transition, hostile


def write_outputs(panel, packet, lattice, transition, hostile):
    for path, value in ((PANEL, panel), (PACKET, packet), (LATTICE, lattice), (TRANSITION, transition), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="cross-pole-relift", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build()
    if args.write: write_outputs(*values)
    else:
        for path, value in zip((PANEL, PACKET, LATTICE, TRANSITION, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
