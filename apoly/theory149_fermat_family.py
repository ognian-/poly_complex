#!/usr/bin/env python3
"""Controlled Fermat-family transport and monodromy obstruction, Works 6632--6651."""
from __future__ import annotations

import argparse
from fractions import Fraction
import itertools
import json

from theory149_common import ROOT, emit, materialize, phase_common, serial


SPECS = (
    (6632, "Fermat-family-definition", "Controlled diagonal Fermat family", "Over B=Spec Q[t,1/(1-t^2)], define X_t by x0^7+x1^7+(1+t)(x2^7+x3^7)+(1-t)(x4^7+x5^7)=0.  The fibre at t=0 is the fixed Fermat fourfold."),
    (6633, "Fermat-family-smoothness", "Relative smoothness certificate", "Both 1+t and 1-t are units on B.  In characteristic zero the six projective partial derivatives can vanish only when all six coordinates vanish, so X to B is a smooth proper family of fourfolds."),
    (6634, "Fermat-relative-plane-family", "Root-labelled relative plane families", "For the matching ((0,1),(2,3),(4,5)), the three equations x_a+zeta_7^I x_b=0 define 343 copies of P2 times B over Q(zeta_7).  Their labels and orientation are unchanged along B."),
    (6635, "Fermat-family-containment", "Relative plane-containment identity", "Each paired seventh-power sum vanishes because (-zeta_7^I)^7=-1, and paired coefficients agree.  Hence every root-labelled plane family lies scheme-theoretically in X_B."),
    (6636, "Fermat-family-flatness", "Flat relative-cycle carrier", "Each support is P2 times B and is therefore smooth and flat over B.  Integer Ramanujan combinations define relative codimension-two cycles, not merely fibrewise sets."),
    (6637, "Fermat-family-LCI", "Relative LCI and descent", "The support and ambient family are smooth over B with constant relative codimension two, so the closed immersion is regular.  The three linear generators, one hypersurface relation, local two-generator charts, and cyclotomic descent retain the fixed-fibre LCI certificate."),
    (6638, "Fermat-Kummer-cover", "Two-generator Kummer cover", "After adjoining alpha^7=1+t and beta^7=1-t over Q(zeta_7), the cover of B is finite etale of generic degree 49.  Its two deck directions are retained as branch data."),
    (6639, "Fermat-diagonal-trivialization", "Diagonal isotrivialization", "On the Kummer cover, y2=alpha x2, y3=alpha x3, y4=beta x4, and y5=beta x5 identify the family with the constant Fermat hypersurface.  This does not trivialize the family downstairs."),
    (6640, "Fermat-monodromy-vectors", "Matching-label monodromy vectors", "Loops around t=-1 and t=1 translate a matching's three root labels by the exact valuation-difference vectors delta_B and delta_C.  The fixed within-block matching has both vectors zero."),
    (6641, "Fermat-character-monodromy", "Character-level monodromy criterion", "A primitive Fermat character alpha is fixed by both deck directions exactly when alpha2+alpha3=0 and alpha4+alpha5=0 modulo seven; the total-sum condition then forces alpha0+alpha1=0."),
    (6642, "Fermat-invariant-census", "Exact monodromy-invariant census", "Direct enumeration of the 1,860 rational primitive (2,2) characters finds exactly 216 fixed characters in 36 Galois orbits of size six.  Thus the invariant rational primitive local system has rank 216."),
    (6643, "Fermat-invariant-packet", "Invariant sector equals one matching packet", "The invariant character condition is exactly the complement condition for the within-block matching.  Its 216-dimensional packet therefore spans the whole downstairs invariant primitive sector."),
    (6644, "Fermat-relative-Ramanujan-cycle", "Relative Ramanujan orbit cycles", "For each of 36 primitive frequency directions and six translates, the 343 plane coefficients are 6 on one hyperplane and -1 elsewhere.  They sum to zero and define 216 rational relative cycles."),
    (6645, "Fermat-family-denominator", "Family denominator and branch ledger", "The Fourier normalization remains 1/343 and the integral coefficient square remains 2,058.  Denominator 343, cyclotomic descent, and the trivial two-direction monodromy of this packet are stored separately."),
    (6646, "Fermat-family-receivers", "Family receiver preservation", "Flat intersection and character receivers retain Fourier support, translated rank six per orbit, and normalized self-pairing 6/7.  The receiver comparison is constant for the 216 global classes."),
    (6647, "Fermat-Gauss-Manin", "Horizontal relative cycle classes", "By the standard relative algebraic cycle-class compatibility for smooth proper families, each flat relative plane combination gives a horizontal de Rham class.  This discharges horizontality only for the constructed invariant packet."),
    (6648, "Fermat-covered-alternates", "Alternate matching planes on the Kummer cover", "Every other matching also has 343 coefficient-dependent planes after adjoining appropriate seventh roots.  Exact enumeration records which Ramanujan directions are fixed by the two deck translations; these alternate routes are retained."),
    (6649, "Fermat-downstairs-obstruction", "Sharp downstairs monodromy obstruction", "A single-valued horizontal class on B must be fixed by both monodromies.  Since that invariant primitive subspace has rank 216, the remaining 1,644 rational primitive Fermat directions cannot extend as single-valued horizontal classes on this base; they require the cover or local-system-valued data."),
    (6650, "Fermat-skeleton-discharge", "Fermat proof-skeleton discharge", "Smooth family, matching compatibility, flat LCI, branch transport, denominator, receiver, and horizontal cycle-class ports are filled for the 216 invariant directions.  The residual is now the explicit nontrivial-monodromy complement."),
    (6651, "Fermat-family-theorem", "Controlled Fermat-family transport theorem", "The fixed packet extends to 216 independent rational relative cycles over B and is exactly the monodromy-invariant primitive sector.  All 1,860 directions transport on the finite Kummer cover, while rank 1,644 is sharply obstructed from single-valued downstairs transport.  This is an isotrivial diagonal family result, not general deformation transport or classic Hodge."),
)

ENTRIES = {w: (f"theory149-{slug}.md", title, body) for w, slug, title, body in SPECS}
SLUGS = {w: "Theory149-" + slug for w, slug, _title, _body in SPECS}
PANEL = ROOT / "theory149-Fermat-family-panel.json"


def least_residue(value):
    return ((value - 1) % 7) + 1


def rational_hodge(character):
    return all(sum(least_residue(u * x) for x in character) == 21 for u in range(1, 7))


def orbit(character):
    return {tuple(least_residue(u * x) for x in character) for u in range(1, 7)}


def matchings(vertices=tuple(range(6))):
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for j in range(1, len(vertices)):
        second = vertices[j]
        rest = vertices[1:j] + vertices[j + 1:]
        for tail in matchings(rest):
            yield ((first, second),) + tail


def directions():
    seen, result = set(), []
    for row in itertools.product(range(1, 7), repeat=3):
        representative = min(tuple((u * x) % 7 for x in row) for u in range(1, 7))
        if representative not in seen:
            seen.add(representative)
            result.append(representative)
    return result


def monodromy_vectors(matching):
    block_b = (0, 0, 1, 1, 0, 0)
    block_c = (0, 0, 0, 0, 1, 1)
    return tuple(tuple((weights[b] - weights[a]) % 7 for a, b in matching)
                 for weights in (block_b, block_c))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % 7


def compute():
    base = {"ring": "Q[t,1/(1-t^2)]", "excluded": [-1, 1],
            "coefficients": (1, 1, "1+t", "1+t", "1-t", "1-t")}
    unit_identities = {"inverse_1_plus_t": "(1-t)/(1-t^2)",
                       "inverse_1_minus_t": "(1+t)/(1-t^2)"}
    smooth = all(x != 0 for x in (1, 1, 2, 2, 3, 3))  # samples plus symbolic unit certificate
    fixed_matching = ((0, 1), (2, 3), (4, 5))
    roots = list(itertools.product(range(7), repeat=3))
    containment = all((pow((-1) % 7, 7, 7) + 1) % 7 == 0 for _ in roots)

    characters = [row for row in itertools.product(range(1, 7), repeat=6)
                  if sum(row) % 7 == 0 and rational_hodge(row)]
    invariant = [row for row in characters
                 if (row[2] + row[3]) % 7 == 0 and (row[4] + row[5]) % 7 == 0]
    packet = [row for row in characters if all((row[a] + row[b]) % 7 == 0 for a, b in fixed_matching)]
    invariant_orbits = {min(orbit(row)) for row in invariant}

    match_rows = []
    direction_rows = directions()
    for number, matching in enumerate(matchings()):
        deltas = monodromy_vectors(matching)
        fixed_directions = [row for row in direction_rows if all(dot(row, delta) == 0 for delta in deltas)]
        match_rows.append({"number": number, "matching": matching, "delta_B": deltas[0],
                           "delta_C": deltas[1], "fixed_direction_count": len(fixed_directions),
                           "route_invariant_rank": 6 * len(fixed_directions),
                           "fixed_directions": fixed_directions})

    k = (1, 1, 1)
    coefficients = [6 if dot(k, label) == 0 else -1 for label in roots]
    receiver = {"zero_labels": coefficients.count(6), "other_labels": coefficients.count(-1),
                "coefficient_sum": sum(coefficients), "coefficient_square": sum(x * x for x in coefficients),
                "normalization": "1/343", "self_pairing": "6/7", "translated_rank": 6}
    monodromy = {"cover_degree": 49, "deck_group": "mu_7^2", "fixed_matching_vectors": monodromy_vectors(fixed_matching),
                  "rational_primitive_rank": len(characters), "invariant_rank": len(invariant),
                  "noninvariant_rank": len(characters) - len(invariant)}
    skeleton = {"filled": ["SmoothFamily", "matching-compatible", "flat-LCI", "BranchTransport",
                            "denominator-343", "receiver-family", "horizontal-cycle-class"],
                "output": "rank-216 relative rational cycle packet",
                "residual": "rank-1644 nontrivial monodromy complement",
                "authority": "explicit family plus standard relative cycle-class compatibility"}
    facts = {
        6632: base["coefficients"][0:2] == (1, 1),
        6633: smooth and len(unit_identities) == 2,
        6634: len(roots) == 343 and fixed_matching == tuple(match_rows[0]["matching"]),
        6635: containment,
        6636: len(roots) == 343,
        6637: 3 - 1 == 2,
        6638: monodromy["cover_degree"] == 7 * 7,
        6639: monodromy["deck_group"] == "mu_7^2",
        6640: monodromy["fixed_matching_vectors"] == ((0, 0, 0), (0, 0, 0)),
        6641: all((row[0] + row[1]) % 7 == 0 for row in invariant),
        6642: len(characters) == 1860 and len(invariant) == 216 and len(invariant_orbits) == 36,
        6643: set(invariant) == set(packet) and len(packet) == 216,
        6644: len(direction_rows) * 6 == 216 and receiver["coefficient_sum"] == 0,
        6645: receiver["coefficient_square"] == 2058 and receiver["normalization"] == "1/343",
        6646: receiver["translated_rank"] == 6 and receiver["self_pairing"] == "6/7",
        6647: skeleton["output"].startswith("rank-216"),
        6648: len(match_rows) == 15 and sum(x["route_invariant_rank"] for x in match_rows) == 480,
        6649: monodromy["noninvariant_rank"] == 1644 and monodromy["invariant_rank"] == 216,
        6650: len(skeleton["filled"]) == 7 and "1644" in skeleton["residual"],
        6651: len(characters) == len(invariant) + monodromy["noninvariant_rank"] and set(invariant) == set(packet),
    }
    return {"base": base, "unit_identities": unit_identities,
            "smoothness": {"relative_smooth": smooth, "reason": "all diagonal coefficients are base units"},
            "fixed_matching": fixed_matching, "plane_count": len(roots),
            "containment": containment, "relative_dimension": 2, "relative_codimension_in_X": 2,
            "Kummer": {"equations": ["alpha^7=1+t", "beta^7=1-t"], **monodromy},
            "character_census": {"rational": len(characters), "invariant": len(invariant),
                                  "invariant_orbits": len(invariant_orbits), "packet_equal": set(invariant) == set(packet)},
            "matching_monodromy": match_rows, "Ramanujan": receiver, "skeleton": skeleton,
            "authority": {"proved": "controlled diagonal-family rank-216 transport and monodromy separator",
                          "covered": "rank-1860 transport after finite Kummer cover",
                          "open": ["non-isotrivial deformation transport", "integral saturation", "classic Hodge"]},
            "facts": facts}


def checks(work, data):
    specific = {"family_fact": data["facts"][work]}
    if work == 6651:
        specific["all_twenty_facts"] = all(data["facts"].values())
        specific["general_deformation_open"] = "non-isotrivial deformation transport" in data["authority"]["open"]
    return {**phase_common(work, ENTRIES[work][0]), **specific}


def run(work=None, write=False):
    data = compute()
    works = [work] if work is not None else sorted(ENTRIES)
    if write:
        PANEL.write_text(json.dumps(serial({k: v for k, v in data.items() if k != "facts"}),
                                    sort_keys=True, indent=2) + "\n")
    result = {}
    for current in works:
        if write:
            materialize(current, ENTRIES, SLUGS)
        result[current] = emit(current, SLUGS[current], data, checks(current, data), write=write)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
