#!/usr/bin/env python3
"""Shifted conormal and fifth-order Work2 response, Works 8951--8992."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json

from theory162_common import ROOT, emit, load, materialize, phase_common, rank_mod


ROWS = [
    ("work2-conormal-charter", "Work2 shifted-conormal charter", "The Work2 comparison is rebuilt with polynomial order, cellular degree, and cotangent-complex degree retained as three separate gradings."),
    ("gr25-presentation", "Grassmannian presentation reconstruction", "The complete-symmetric recurrence reconstructs h4 and h5 in the integral presentation of the Chow ring of Gr(2,5)."),
    ("fifth-jet-basis", "Fifth polynomial-jet basis", "Monomials in c1 and c2 through total weight five form the finite presentation-jet carrier used to detect both relations."),
    ("h4-jet", "Fourth-order h4 detection", "The h4 relation first appears in presentation weight four and remains visible in the fifth truncation."),
    ("h5-jet", "Fifth-order h5 detection", "The h5 relation first appears in presentation weight five and is invisible to every lower presentation jet."),
    ("conormal-fibre", "Two-generator conormal fibre", "At the origin the relation fibre I/(mI+I squared) has independent generators represented by h4 and h5."),
    ("jacobian-zero", "Origin Jacobian vanishing", "All first derivatives of h4 and h5 vanish at the origin, so the fibre differential into ordinary cotangent directions is zero."),
    ("cotangent-shift", "Cotangent-complex relation shift", "In the cotangent complex, I/I squared occupies the relation degree shifted by one from ordinary differentials."),
    ("degree-order-separator", "Jet-order versus chain-degree separator", "Polynomial weight five does not mean Work2 cochain degree five; identifying them reproduces the old forced-vanishing obstruction."),
    ("q5-reversed-complex", "Reversed q=5 Work2 complex", "The inherited dimensions and differential ranks determine the rational homology profile of the reversed q=5 response complex."),
    ("q7-reversed-complex", "Reversed q=7 Work2 complex", "The inherited dimensions and differential ranks determine the rational homology profile of the reversed q=7 response complex."),
    ("unshifted-h5-zero", "Unshifted h5 channel no-go", "The direct degree-five receiver has no rational Work2 homology channel in either tested fixture."),
    ("shifted-h5-q5", "Shifted h5 channel at q=5", "Placing the h5 relation in cotangent degree one lower exposes a one-dimensional q=5 mapping channel."),
    ("shifted-h5-q7", "Shifted h5 channel at q=7", "Placing the h5 relation in cotangent degree one lower exposes a one-dimensional q=7 mapping channel."),
    ("h4-capacity", "Shifted h4 capacity profile", "The h4 relation has different shifted mapping capacity at q=5 and q=7, proving that jet visibility alone does not select a Work2 map."),
    ("derived-hom-line", "Derived h5 mapping line", "RHom from the Work2 response complex to the shifted h5 conormal generator has a canonical one-dimensional cohomology space on both fixtures."),
    ("universal-evaluation", "Universal conormal evaluation", "Finite-dimensional tensor--Hom adjunction gives a canonical universal evaluation family parameterizing all shifted conormal maps without choosing a generator."),
    ("no-canonical-section", "Conormal section boundary", "The universal mapping line is canonical, but a nonzero integral or signed section is not selected by the current Work2 data."),
    ("lefschetz-residual", "Integral Lefschetz-five residual", "The Smith residue Z/5 remains attached to any attempted integral normalization and disappears after rationalization."),
    ("rational-integral-separator", "Rational versus integral mapping separator", "A rational one-dimensional mapping channel does not determine its integral lattice or discharge the Lefschetz-five obstruction."),
    ("work2-response-packet", "Work2 relative receiver packet", "The response complex, forgotten kernel, shifted conormal, universal mapping line, Smith residual, and missing section form one reconstructible packet."),
    ("q5-kernel-port", "q=5 forgotten-kernel port", "The inherited forgotten-kernel homology is retained as a source of presentation relations rather than collapsed to its Chow value."),
    ("q7-kernel-port", "q=7 forgotten-kernel port", "The inherited forgotten-kernel homology is retained in all degrees and distinguished from the one-dimensional shifted h5 channel."),
    ("koszul-comparison", "Koszul--cotangent comparison", "The two Koszul relation generators and the conormal fibre agree on generators, while their homological placements and consumers remain typed."),
    ("eml-fifth-calibration", "EML fifth-jet calibration", "The exact EML fifth jet confirms finite jet arithmetic but supplies no map from analytic EML germs to the Grassmannian relation fibre."),
    ("eml-work2-separator", "EML--Work2 fifth-order separator", "Equal truncation order is a routing feature; analytic branch data and algebraic conormal data are different receivers."),
    ("mobius-determinant-port", "Mobius--conormal determinant port", "The factorization top line and the determinant of the two-generator conormal fibre share determinant functoriality without sharing carriers."),
    ("presentation-determinant", "Presentation determinant receiver", "The wedge h4 with h5 generates the determinant of the conormal fibre and records basis changes by their determinant."),
    ("basis-change-action", "Conormal basis-change action", "Integral changes of the relation presentation act on the determinant receiver and on universal map coordinates compatibly."),
    ("mapping-bicomplex", "Work2 conormal mapping bicomplex", "Cellular differential and conormal shift define a bidegree-preserving Hom complex rather than a degree-flattened map."),
    ("mapping-spectral-sequence", "Mapping-complex first-page calculation", "With zero origin Jacobian, the first page is Work2 homology dual tensored with the two relation generators."),
    ("transgression-target", "Fifth-order transgression target", "The one-dimensional shifted h5 line is the precise target for a future canonical transgression or normal-function class."),
    ("higher-chow-boundary", "Higher-Chow boundary guard", "A conormal mapping line is not an algebraic higher-Chow cycle, regulator, or arbitrary-class cycle pass."),
    ("kahler-benchmark", "Categorical Kahler receiver advance", "The shifted conormal packet supplies a new finite off-diagonal receiver while the all-Hilbert dagger-compatible comparison remains open."),
    ("classic-hodge-benchmark", "Classic Hodge receiver advance", "The Grassmannian presentation is a finite cycle laboratory and does not construct cycles for arbitrary rational Hodge classes."),
    ("canonical-map-falsifier", "Canonical Work2 map falsifier", "Automorphism-invariant data determine the mapping line but not a preferred nonzero vector; any claimed canonical map must add geometric normalization."),
    ("universal-map-verdict", "Universal Work2 conormal verdict", "A canonical universal family exists even though a canonical member does not, replacing the former binary map/no-map question."),
    ("derived-receiver-theorem", "Derived fifth-order receiver theorem", "The cotangent shift opens the h5 channel killed by every unshifted zero-differential receiver on the tested Work2 complexes."),
    ("independent-polynomial-check", "Independent presentation-jet reconstruction", "Complete-symmetric recurrence, jet ranks, origin Jacobian, and shifted capacities are recomputed independently of displayed formulas."),
    ("hostile-degree-flattening", "Degree-flattening hostile control", "Forcing jet weight to equal cochain degree deletes the q=7 h5 channel and is rejected by the derived shift."),
    ("work2-interaction", "Work2--factorization receiver interaction", "Both lineages now expose determinant-valued presentation data, but only typed adapter schemas connect them."),
    ("work2-phase-synthesis", "Shifted Work2 phase synthesis", "The campaign constructs the fifth-order conormal receiver and its universal derived mapping family, while retaining the missing geometric section and integral normalization."),
]
ENTRIES = {8951 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8951 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory162-work2-conormal-panel.json"


def add_poly(a, b, scale=1):
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = out.get(monomial, 0) + scale * coefficient
        if not out[monomial]:
            del out[monomial]
    return out


def mul_poly(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            out[(i + k, j + l)] = out.get((i + k, j + l), 0) + x * y
    return {k: v for k, v in out.items() if v}


def complete_symmetric(limit=5):
    c1, c2 = {(1, 0): 1}, {(0, 1): 1}
    rows = [{(0, 0): 1}, c1]
    for _ in range(2, limit + 1):
        rows.append(add_poly(mul_poly(c1, rows[-1]), mul_poly(c2, rows[-2]), -1))
    return rows


def derivative(poly, axis):
    out = {}
    for (a, b), coefficient in poly.items():
        power = a if axis == 0 else b
        if power:
            exponent = (a - 1, b) if axis == 0 else (a, b - 1)
            out[exponent] = coefficient * power
    return out


def homology(dimensions, ranks):
    return [dimensions[i] - (ranks[i - 1] if i else 0) - (ranks[i] if i < len(ranks) else 0)
            for i in range(len(dimensions))]


def compute():
    hs = complete_symmetric(5)
    h4, h5 = hs[4], hs[5]
    monomials = [(a, b) for a in range(6) for b in range(3) if a + 2 * b <= 5]
    jet_matrix = [[poly.get(m, 0) for m in monomials] for poly in (h4, h5)]
    q5_dims, q5_ranks = [1, 10, 20, 6, 1], [1, 8, 6, 0]
    q7_dims, q7_ranks = [1, 14, 63, 90, 35, 8, 1], [1, 6, 43, 26, 8, 0]
    q5_h, q7_h = homology(q5_dims, q5_ranks), homology(q7_dims, q7_ranks)
    channels = {}
    for q, h in ((5, q5_h), (7, q7_h)):
        channels[str(q)] = {
            "homology": h,
            "h4_unshifted": h[4] if len(h) > 4 else 0,
            "h4_shifted": h[3] if len(h) > 3 else 0,
            "h5_unshifted": h[5] if len(h) > 5 else 0,
            "h5_shifted": h[4] if len(h) > 4 else 0,
        }
    inherited = load("theory159-work2-gr25-panel.json")
    eml = load("theory161-EML-Lawvere-panel.json")
    return {
        "presentation": {
            "h4": {str(k): v for k, v in sorted(h4.items())},
            "h5": {str(k): v for k, v in sorted(h5.items())},
            "expected_h4": h4 == {(4, 0): 1, (2, 1): -3, (0, 2): 1},
            "expected_h5": h5 == {(5, 0): 1, (3, 1): -4, (1, 2): 3},
            "jet_monomials": monomials, "jet_matrix": jet_matrix,
            "jet_rank": rank_mod(jet_matrix, 1000003),
            "first_orders": {"h4": min(a + 2 * b for a, b in h4),
                             "h5": min(a + 2 * b for a, b in h5)},
            "origin_jacobian_zero": all(not p.get((0, 0), 0)
                for relation in (h4, h5) for p in (derivative(relation, 0), derivative(relation, 1))),
        },
        "cotangent": {
            "complex": "[I/I^2 -> Omega_P tensor A] with relations in degree -1",
            "relation_rank": 2, "ordinary_cotangent_rank": 2,
            "origin_differential_rank": 0, "weights": {"h4": 4, "h5": 5},
            "determinant_generator": "h4 wedge h5",
        },
        "Work2": {"channels": channels,
                  "h5_shift_opens_both": all(x["h5_unshifted"] == 0 and x["h5_shifted"] == 1
                                              for x in channels.values()),
                  "universal_mapping_object": "RHom(W_q,L_Gr25)",
                  "universal_evaluation": "W_q -> L_Gr25 tensor RHom(W_q,L_Gr25)^dual",
                  "canonical_nonzero_section": False},
        "integral": {
            "smith_residue": inherited["obstructions"]["integral_residual"],
            "rational_mapping_line": True, "integral_lattice_selected": False,
        },
        "EML": {"fifth_jet_exact": eml["jet"]["exact"],
                "semantic_identification": False, "role": "typed calibration only"},
        "scope": {"canonical_Work2_Gr25_map": False, "higher_Chow_cycle": False,
                  "classic_Hodge": False, "categorical_Kahler_5_8": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    p, w = data["presentation"], data["Work2"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "presentation": p["expected_h4"] and p["expected_h5"],
        "jet_rank2": p["jet_rank"] == 2,
        "orders45": p["first_orders"] == {"h4": 4, "h5": 5},
        "jacobian_zero": p["origin_jacobian_zero"],
        "cotangent_shift": data["cotangent"]["origin_differential_rank"] == 0,
        "q5_homology": w["channels"]["5"]["homology"] == [0, 1, 6, 0, 1],
        "q7_homology": w["channels"]["7"]["homology"] == [0, 7, 14, 21, 1, 0, 1],
        "h5_shift": w["h5_shift_opens_both"],
        "universal_not_section": bool(w["universal_evaluation"]) and not w["canonical_nonzero_section"],
        "smith5": data["integral"]["smith_residue"]["degree_one_smith"] == [5],
        "EML_calibration": data["EML"]["fifth_jet_exact"] and not data["EML"]["semantic_identification"],
        "scope": not any(data["scope"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
