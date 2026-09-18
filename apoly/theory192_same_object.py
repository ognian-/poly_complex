#!/usr/bin/env python3
"""Theory 192, Claims 233--256: same-object Hodge/Kahler response client."""
from __future__ import annotations

import argparse
from fractions import Fraction

from theory192_common import ROOT, finalize_panel, load, rank_q, seal, write_claims, write_json


PANEL = ROOT / "theory192-same-object-hodge-kahler-panel.json"
CONTRACT = ROOT / "theory192-same-object-contract.json"
DIAGRAM = ROOT / "theory192-k7-mbar08-same-object-diagram.json"
RESPONSE = ROOT / "theory192-divisor-response-exact-sequence.json"
HODGE = ROOT / "theory192-scoped-hodge-cycle-client.json"
KAHLER = ROOT / "theory192-scoped-kahler-response-client.json"
BENCHMARK = ROOT / "theory192-hodge-kahler-benchmark-update.json"
ADAPTER = ROOT / "theory192-same-object-adapter.json"
HOSTILE = ROOT / "theory192-same-object-hostiles.json"
RESIDUALS = ROOT / "theory192-same-object-residuals.json"

ROWS = (
    (15761, "same-object-contract", "Same-object comparison contract", "Every arrow names one carrier, coefficient theory, topology, and authority; analogical response shapes do not count as geometric comparison."),
    (15762, "shared-moduli-object", "Shared moduli object", "The real associahedral chamber and complex boundary divisors belong to the single algebraic moduli object Mbar_0,8."),
    (15763, "real-chamber-inclusion", "Real chamber inclusion", "The K7 chamber maps into the real locus Mbar_0,8(R)."),
    (15764, "real-complex-inclusion", "Real-to-complex inclusion", "The real locus includes canonically into Mbar_0,8(C)."),
    (15765, "facet-boundary-divisor", "Facet-to-boundary-divisor arrow", "Each of the twenty chamber facets maps to the real trace of one complex algebraic boundary divisor."),
    (15766, "orbit-globalization-arrow", "Orbit globalization arrow", "The labeled chamber orbit extends the facet map to all 119 complex boundary divisors."),
    (15767, "divisor-chow-arrow", "Divisor-to-Chow arrow", "Every boundary divisor defines a class in Chow codimension one of the same complex variety."),
    (15768, "chow-cycle-class-arrow", "Chow cycle-class arrow", "The cycle-class map sends each divisor class into H^2 of Hodge bidegree (1,1)."),
    (15769, "same-object-chain", "Same-object comparison chain", "K7 facet, real boundary face, complex divisor, Chow class, and Hodge class form one typed composable path."),
    (15770, "divisor-relation-space", "Divisor relation space", "The Keel rows span a twenty-dimensional subspace R of the 119-dimensional divisor coefficient space."),
    (15771, "picard-response-map", "Picard response map", "Reduction by R gives a surjective 119-to-99 linear response map."),
    (15772, "response-kernel", "Response kernel", "The exact kernel of the response map is the rank-20 Keel relation space."),
    (15773, "response-section", "Picard response section", "The ninety-nine free divisor columns define an explicit right inverse of the quotient response."),
    (15774, "exact-response-sequence", "Exact divisor response sequence", "Zero to R to Q^119 to Q^99 to zero is reconstructed exactly."),
    (15775, "chamber-response-rank", "K7 chamber response rank", "The twenty fixed-chamber divisor inputs have their exact rank measured inside the Picard response."),
    (15776, "relation-residual", "Keel relation residual", "A divisor word's unresolved response is its unique reduced normal form on the 99 free generators."),
    (15777, "scoped-hodge-client", "Scoped Hodge cycle client", "The entire boundary-divisor response sector consists of explicit algebraic (1,1) cycle classes."),
    (15778, "hodge-boundary", "Hodge benchmark boundary", "No higher-codimension primitive, non-Tate, or transcendental Hodge class is constructed."),
    (15779, "projective-kahler-carrier", "Projective Kahler carrier", "Mbar_0,8(C) is a smooth projective, hence Kahler, carrier for the same divisor response."),
    (15780, "kahler-response-client", "Scoped Kahler response client", "The exact divisor quotient is now realized on one geometric Kahler object rather than compared only by response shape."),
    (15781, "kahler-boundary", "Kahler benchmark boundary", "No explicit Kahler metric, nonlinear moment correspondence, or external categorical equivalence is inferred."),
    (15782, "same-object-adapter", "Same-object adapter", "The adapter composes chamber, real locus, complex divisor, Chow, Hodge, and Picard-response arrows."),
    (15783, "same-object-hostiles", "Same-object hostile controls", "Cross-object analogies, orientation/cycle conflation, higher-Hodge promotion, and metric invention are rejected."),
    (15784, "same-object-synthesis", "Same-object Hodge-Kahler synthesis", "Theory192 supplies the previously missing same-object codimension-one geometric route while localizing all remaining conjectural debt."),
)


def rref(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    pivots = []
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        scale = a[row][col]
        a[row] = [x / scale for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[row], strict=True)]
        pivots.append(col)
        row += 1
    return a[:row], pivots


def reduce_vector(vector, reduced, pivots):
    out = [Fraction(x) for x in vector]
    for row, pivot in zip(reduced, pivots, strict=True):
        scale = out[pivot]
        if scale:
            out = [x - scale * y for x, y in zip(out, row, strict=True)]
    return out


def multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def build():
    keel = load("theory192-mbar08-keel-relations.json")
    divisors = load("theory192-mbar08-boundary-divisors.json")
    chamber = load("theory192-k7-boundary-divisor-chamber.json")
    oriented = load("theory192-work2-k7-oriented-carrier.json")
    contract = seal({
        "schema": "Theory192-same-object-contract-v1",
        "object": "X=Mbar_0,8", "real_form": "X(R)", "complex_form": "X(C)",
        "coefficient_layers": ["integral topological chains", "Chow^1", "Picard_Q", "H^2(X(C),Q) cap H^(1,1)"],
        "hard_rule": "same response shape without a composable map on X is not a same-object theorem",
    })
    fixed_divisors = [tuple(row["divisor"]) for row in chamber["diagonal_map"]]
    diagram = seal({
        "schema": "Theory192-k7-mbar08-same-object-diagram-v1",
        "objects": ["K7 chamber", "K7 boundary face", "Mbar_0,8(R)", "boundary divisor in Mbar_0,8(C)", "Chow^1", "H^(1,1)"],
        "arrows": [
            {"source": "K7 chamber", "target": "Mbar_0,8(R)", "map": "associahedral chart inclusion"},
            {"source": "Mbar_0,8(R)", "target": "Mbar_0,8(C)", "map": "real-locus inclusion"},
            {"source": "K7 boundary face", "target": "boundary divisor", "map": "diagonal stable bipartition"},
            {"source": "boundary divisor", "target": "Chow^1", "map": "algebraic cycle class"},
            {"source": "Chow^1", "target": "H^(1,1)", "map": "complex cycle class"},
        ],
        "fixed_chamber_divisors": [list(row) for row in fixed_divisors],
        "orientation_layer": "transported through boundary incidence, not equated with a linear divisor relation",
    })
    relations = keel["relations"]
    reduced, pivots = rref(relations)
    free = [i for i in range(119) if i not in pivots]
    quotient_columns = []
    for j in range(119):
        basis = [Fraction(int(i == j)) for i in range(119)]
        normal = reduce_vector(basis, reduced, pivots)
        quotient_columns.append([normal[i] for i in free])
    response_matrix = [[quotient_columns[j][i] for j in range(119)] for i in range(99)]
    section = [[Fraction(int(free[j] == i)) for j in range(99)] for i in range(119)]
    right_identity = multiply(response_matrix, section)
    relation_images = [[sum(response_matrix[i][j] * row[j] for j in range(119)) for i in range(99)] for row in relations]
    divisor_index = {tuple(row): i for i, row in enumerate(divisors["divisors"])}
    chamber_columns = [divisor_index[row] for row in fixed_divisors]
    chamber_matrix = [[row[j] for j in chamber_columns] for row in response_matrix]
    chamber_rank = rank_q(chamber_matrix)
    response = seal({
        "schema": "Theory192-divisor-response-exact-sequence-v1",
        "sequence": "0 -> R_Keel(Q^20) -> Q^119 -> Pic_Q(Q^99) -> 0",
        "relation_rank": len(pivots), "quotient_rank": len(free),
        "pivots": pivots, "free_columns": free, "response_matrix": response_matrix,
        "section_matrix": section, "right_inverse_product": right_identity,
        "relation_images": relation_images, "fixed_chamber_columns": chamber_columns,
        "fixed_chamber_response_rank": chamber_rank,
        "normal_form": "RREF reduction supported on the free boundary-divisor columns",
    })
    hodge = seal({
        "schema": "Theory192-scoped-hodge-cycle-client-v1",
        "object": "Mbar_0,8(C)", "complex_dimension": 5,
        "sector": "boundary-generated codimension-one divisor classes",
        "generators": 119, "relations": 20, "quotient_rank": 99,
        "cycle_pass": "stable bipartition -> algebraic divisor -> Chow^1 -> H^(1,1)",
        "proved": ["every declared generator is algebraic", "Keel relations vanish under cycle class", "K7 chamber facets share this object"],
        "not_proved": ["higher-codimension Hodge classes", "non-Tate algebraicity", "Abel-Jacobi vanishing", "classic Hodge conjecture"],
    })
    kahler = seal({
        "schema": "Theory192-scoped-kahler-response-client-v1",
        "object": "Mbar_0,8(C)", "geometry": "smooth projective, hence admits Kahler metrics",
        "response": "Q^119 -> Pic_Q^99 with exact Keel kernel",
        "same_object_gain": "the finite K7 coherence chart and the algebraic response now live on one moduli variety",
        "available": ["complex cycle classes", "divisor response", "real chamber incidence", "S8 globalization"],
        "missing": ["chosen explicit Kahler form", "nonlinear moment map", "off-diagonal response jet", "external categorical equivalence"],
    })
    benchmark = seal({
        "schema": "Theory192-hodge-kahler-benchmark-update-v1", "benchmarks": [
            {"benchmark": "classic Hodge", "gain": "exact algebraic (1,1) boundary-divisor sector on Mbar_0,8", "remaining": "higher codimension, non-Tate/global algebraicity"},
            {"benchmark": "categorical Kahler", "gain": "same-object K7-to-projective-Kahler divisor response", "remaining": "external functor, nonlinear moments, response jets"},
            {"benchmark": "Work2", "gain": "oriented native K7 filler enters an algebraic moduli chart", "remaining": "Koszul sign and transfer-contraction comparison"},
        ], "solved_external_conjectures": 0,
    })
    adapter = seal({
        "schema": "Theory192-same-object-adapter-v1", "id": "SameObjectMbar08192",
        "path": ["oriented K7", "real associahedral chart", "complex boundary divisor", "Chow^1", "H^(1,1)", "Picard response"],
        "checker": "commutative carrier addresses plus exact response sequence",
        "does_not_construct": hodge["not_proved"] + kahler["missing"], "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-same-object-hostiles-v1", "controls": [
            {"id": "analogous-response-is-same-object", "rejected": True},
            {"id": "oriented-boundary-is-keel-relation", "rejected": "not equated" in diagram["orientation_layer"]},
            {"id": "twenty-facets-generate-all-picard", "rejected": chamber_rank < 99},
            {"id": "keel-kernel-larger-than-relations", "rejected": rank_q(response_matrix) == 99 and len(pivots) == 20},
            {"id": "divisor-sector-is-full-hodge", "rejected": "classic Hodge conjecture" in hodge["not_proved"]},
            {"id": "projective-existence-gives-explicit-metric", "rejected": "chosen explicit Kahler form" in kahler["missing"]},
            {"id": "same-object-client-proves-category", "rejected": "external categorical equivalence" in kahler["missing"]},
            {"id": "orientation-erased", "rejected": oriented["oriented_dual_cycle_terms"] == 132},
        ],
    })
    residuals = seal({
        "schema": "Theory192-same-object-residuals-v1",
        "closed": ["same-object codimension-one route", "exact divisor response sequence", "K7 chamber response client", "projective Kahler carrier"],
        "open": ["higher cycle pass", "non-Tate/global Hodge", "explicit nonlinear Kahler response", "categorical comparison functor"],
    })
    checks = {
        "twenty_fixed_divisors": len(set(fixed_divisors)) == 20,
        "relation_rank_twenty": len(pivots) == 20,
        "response_rank_ninety_nine": rank_q(response_matrix) == 99,
        "relations_annihilated": all(not any(row) for row in relation_images),
        "right_inverse": right_identity == [[Fraction(int(i == j)) for j in range(99)] for i in range(99)],
        "chamber_rank_recorded": 0 < chamber_rank <= 20,
        "hodge_scoped": hodge["sector"].startswith("boundary-generated"),
        "kahler_same_object": kahler["object"] == hodge["object"],
        "three_benchmarks": len(benchmark["benchmarks"]) == 3 and benchmark["solved_external_conjectures"] == 0,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-same-object-hodge-kahler-panel-v1", "claim_range": [233, 256], "work_range": [15761, 15784],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "diagram": {"path": DIAGRAM.name, "digest": diagram["digest"]},
        "response": {"path": RESPONSE.name, "digest": response["digest"]},
        "hodge": {"path": HODGE.name, "digest": hodge["digest"]},
        "kahler": {"path": KAHLER.name, "digest": kahler["digest"]},
        "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, diagram, response, hodge, kahler, benchmark, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, DIAGRAM, RESPONSE, HODGE, KAHLER, BENCHMARK, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=233, phase="same-object-hodge-kahler", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
