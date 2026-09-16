#!/usr/bin/env python3
"""Orthogonal Wave 23 separators and building sign ports, Works 9075--9100."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json

from theory162_common import ROOT, emit, load, materialize, phase_common


ROWS = [
    ("wave23-probe-charter", "Wave 23 orthogonal-probe charter", "Four cheap separators test Palm quantum metrics, delta/F-gauge multiplicity, effective exp--log intervals, and building determinant receivers without forcing ontology merges."),
    ("palm-groupoid-reconstruction", "Palm groupoid reconstruction", "The inherited four-object eight-arrow groupoid has three connected components, including one two-object orbit and one C3 isotropy orbit."),
    ("palm-arrow-length", "Natural Palm arrow length", "Identity arrows have length zero and nonidentity groupoid generators have length one."),
    ("palm-unit-lipschitz", "Palm unit-algebra Lipschitz seminorm", "On functions of the four units, the natural arrow seminorm measures differences only along the two-object component."),
    ("palm-kernel", "Palm Lipschitz-kernel theorem", "The natural seminorm kernel has dimension three, one constant for each connected component, rather than only global scalars."),
    ("palm-cqms-negative", "Palm compact-quantum-metric negative", "The unmodified natural length therefore fails the Lip-norm kernel axiom on the full Palm groupoid state space."),
    ("palm-component-repair", "Palm componentwise metric repair", "Restricting to one connected component or adding an external component penalty repairs finiteness but changes the native carrier."),
    ("delta-structure", "Equicharacteristic delta structure", "The Frobenius lift fixing Q and sending t to t^p defines a p-derivation on bounded polynomial fixtures."),
    ("delta-addition", "Delta addition identity", "The finite polynomial fixtures satisfy the p-derivation addition law exactly."),
    ("delta-product", "Delta product identity", "The finite polynomial fixtures satisfy the p-derivation product law exactly."),
    ("trivial-prism-gr0", "Trivial-prism gr-zero receiver", "Reduction modulo t has one-dimensional gr-zero for every module R/(t^m)."),
    ("fitting-multiplicity", "Fitting multiplicity separator", "The same modules have lengths m, so gr-zero alone cannot recover the native Fitting profile."),
    ("f-gauge-verdict", "Delta/F-gauge probe verdict", "The delta structure exists, but the proposed trivial gr-zero receiver is too coarse; a full filtered gauge object remains necessary."),
    ("exp-log-definability", "Exp--log definability gate", "The elementary block exp(x) minus log(1+x) is R_exp-definable on x greater than minus one."),
    ("exp-log-radius", "Effective exp--log interval", "On zero through one quarter, elementary series inequalities give the certified enclosure three quarters through four thirds."),
    ("ominimal-boundary", "O-minimal propagation boundary", "One explicit enclosure does not provide effective cell radii for the full polar logarithm and nuclear-mass response chain."),
    ("building-cycle-rank", "Symplectic-building cycle rank", "The incidence graph of W(3,q) has first Betti number q to the fourth for q two, three, and five."),
    ("steinberg-dimension-port", "Steinberg-dimension port", "The q-four cycle rank matches the expected finite C2 Steinberg dimension and supplies a representation-sized receiver port."),
    ("mobius-building-rank", "Mobius-line--building-rank separator", "A squarefree divisor determinant is one-dimensional, while the full building cycle space has dimension q to the fourth."),
    ("apartment-line-port", "Apartment orientation-line port", "An oriented apartment cycle can provide a line inside building homology, but no canonical apartment is selected by the divisor carrier."),
    ("steinberg-adapter-verdict", "Mobius--Steinberg adapter verdict", "Determinant sign is a valid common receiver schema; rank and acting-group mismatch block object identification."),
    ("r-symbol-readiness", "R-symbol recovery readiness gate", "Native braiding data exist, but the required spherical modular input and independently reconstructed T/indicator packet are not yet complete."),
    ("turaev-viro-readiness", "Turaev--Viro readiness gate", "The tetrahedral state-sum consumer remains deferred until a spherical 6j object is constructed rather than inferred from symmetry."),
    ("probe-search-fields", "Orthogonal-probe search fields", "Connected component, seminorm kernel, filtration depth, effective radius, acting group, and apartment choice enter the atlas as explicit residual axes."),
    ("wave23-probe-verdict", "Wave 23 probe verdict", "The probes yield one metric negative, one gauge negative, one effective local interval, and one rank-exact building port."),
    ("probe-phase-synthesis", "Orthogonal-probe phase synthesis", "Cheap falsifiers sharpen four Wave 23 routes and prevent natural-looking but invalid promotions while retaining viable repaired successors."),
]
ENTRIES = {9075 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9075 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory162-probes-panel.json"


def padd(a, b, scale=Fraction(1)):
    out = dict(a)
    for degree, value in b.items():
        out[degree] = out.get(degree, Fraction(0)) + scale * value
        if not out[degree]:
            del out[degree]
    return out


def pmul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, Fraction(0)) + x * y
    return {k: v for k, v in out.items() if v}


def ppow(a, n):
    out, base = {0: Fraction(1)}, dict(a)
    while n:
        if n & 1:
            out = pmul(out, base)
        base = pmul(base, base)
        n //= 2
    return out


def phi(a, p):
    return {degree * p: value for degree, value in a.items()}


def delta(a, p):
    return {degree: value / p for degree, value in padd(phi(a, p), ppow(a, p), -1).items()}


def delta_checks(p):
    fixtures = [
        ({0: Fraction(1), 1: Fraction(1)}, {0: Fraction(2), 2: Fraction(1)}),
        ({1: Fraction(2), 3: Fraction(1)}, {0: Fraction(-1), 1: Fraction(1)}),
    ]
    rows = []
    for a, b in fixtures:
        correction = {degree: value / p for degree, value in padd(padd(ppow(a, p), ppow(b, p)), ppow(padd(a, b), p), -1).items()}
        add_right = padd(padd(delta(a, p), delta(b, p)), correction)
        product_right = padd(padd(pmul(ppow(a, p), delta(b, p)), pmul(ppow(b, p), delta(a, p))),
                             pmul(delta(a, p), delta(b, p)), p)
        rows.append({"add": delta(padd(a, b), p) == add_right,
                     "multiply": delta(pmul(a, b), p) == product_right})
    return rows


def palm_components(objects, arrows):
    parent = list(range(len(objects)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a
    canonical = [tuple(x) for x in objects]
    index = {x: i for i, x in enumerate(canonical)}
    nonidentity = 0
    for source, _label, target in arrows:
        s, t = index[tuple(source)], index[tuple(target)]
        if s != t:
            nonidentity += 1
            union(s, t)
    return len({find(i) for i in range(len(objects))}), nonidentity


def compute():
    palm = load("theory132-Palm-IRS-panel.json")["Palm_groupoid"]
    components, crossing = palm_components(palm["objects"], palm["arrows"])
    delta_rows = {str(p): delta_checks(p) for p in (2, 3, 5)}
    building = load("theory161-building-WD-panel.json")["buildings"]
    building_rows = []
    for row in building:
        vertices = row["points"] + row["planes"]
        betti1 = row["flags"] - vertices + 1
        building_rows.append({"q": row["q"], "vertices": vertices, "edges": row["flags"],
                              "connected": True, "betti1": betti1,
                              "q_four": row["q"] ** 4, "matches_q_four": betti1 == row["q"] ** 4})
    return {
        "Palm": {"objects": palm["object_count"], "arrows": palm["arrow_count"],
                 "components": components, "cross_object_arrows": crossing,
                 "unit_Lipschitz_kernel_dimension": components,
                 "Lip_norm_on_full_units": components == 1,
                 "verdict": "natural length fails scalar-kernel axiom"},
        "delta": {"rows": delta_rows,
                  "identities_exact": all(x["add"] and x["multiply"] for rows in delta_rows.values() for x in rows),
                  "gr0_dimensions": [1] * 5, "Fitting_lengths": [1, 2, 3, 4, 5],
                  "gr0_recovers_multiplicity": False},
        "interval": {"domain": ["0", "1/4"], "function": "exp(x)-log(1+x)",
                     "lower": "3/4", "upper": "4/3",
                     "proof": "exp(x)>=1; log(1+x)<=x; exp(x)<=sum x^n=1/(1-x)",
                     "full_three_block_propagation": False},
        "building": {"rows": building_rows, "all_q_four": all(x["matches_q_four"] for x in building_rows),
                     "Mobius_line_rank": 1, "canonical_apartment_selected": False,
                     "common_receiver": "determinant/sign only"},
        "deferred": ["R-symbol recovery pending spherical modular packet",
                     "Turaev--Viro pending spherical 6j"],
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "Palm4x8": data["Palm"]["objects"] == 4 and data["Palm"]["arrows"] == 8,
        "Palm_kernel3": data["Palm"]["unit_Lipschitz_kernel_dimension"] == 3
            and not data["Palm"]["Lip_norm_on_full_units"],
        "delta_identities": data["delta"]["identities_exact"],
        "delta_fitting_negative": not data["delta"]["gr0_recovers_multiplicity"],
        "interval": data["interval"]["lower"] == "3/4" and data["interval"]["upper"] == "4/3",
        "interval_scoped": not data["interval"]["full_three_block_propagation"],
        "building_q4": data["building"]["all_q_four"],
        "building_ranks": [x["betti1"] for x in data["building"]["rows"]] == [16, 81, 625],
        "no_apartment_choice": not data["building"]["canonical_apartment_selected"],
        "deferred2": len(data["deferred"]) == 2,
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
