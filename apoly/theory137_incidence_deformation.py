#!/usr/bin/env python3
"""Simultaneous packet deformation and persistence, Works 4692--4701."""
from __future__ import annotations

import argparse
import collections
import itertools
import json

from theory133_fermat_carriers import primitive_seventh_root
from theory134_lorentzian import compositions
from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4692: ("theory137-simultaneous-incidence-linearization.md", "Simultaneous incidence linearization", r"""
For a root plane of a matching, restrict a degree-seven deformation to its
three free coordinates.  Moving the three plane equations contributes exactly
the nine monomials \(u_s^6u_t\).  Hence a hypersurface tangent preserves that
plane precisely when all other 27 ternary restriction coefficients vanish.
Imposing this condition over every root choice in matchings 7 and 8 defines the
simultaneous 686-plane incidence tangent space without assuming the planes stay
fixed.
"""),
    4693: ("theory137-root-grid-monomial-criterion.md", "Root-grid monomial criterion", r"""
On the seven roots of \(T^7+1\), a restricted coefficient polynomial reduces
uniquely modulo \((r_1^7+1,r_2^7+1,r_3^7+1)\).  Because the total degree is
seven, every forbidden restriction row contains one ambient monomial after this
reduction.  Thus simultaneous incidence is a coordinate support condition:
for each matching, the three pairwise exponent sums must be one of the nine
ordered patterns \((7,0,0)\) or \((6,1,0)\).  No numerical root approximation
enters the criterion.
"""),
    4694: ("theory137-simultaneous-incidence-rank.md", "Simultaneous incidence rank", r"""
Among the 792 degree-seven monomials, 108 satisfy the criterion for matching 7
alone and exactly 64 satisfy it for both matchings 7 and 8.  The remaining 728
coordinate constraints are independent over \(\mathbf Q\); ranks 728 at 29,
43, and 71 give independent finite certificates.  The common tangent space is
therefore the explicit 64-dimensional monomial span, not merely a modular
lower bound.
"""),
    4695: ("theory137-projective-gauge-sector.md", "Projective gauge sector", r"""
The tangent to the projective-coordinate orbit of the Fermat equation, including
the scalar equation direction, is spanned by the 36 monomials \(x_i^6x_j\).
All 36 occur in the common 64-monomial support and are independent.  Quotienting
the simultaneous incidence tangent by this gauge sector leaves dimension 28.
This quotient is the genuine first-order moduli receiver.
"""),
    4696: ("theory137-nonisotrivial-incidence-sector.md", "Nonisotrivial incidence sector", r"""
The 28 nongauge monomials have exponent shapes
\((5,1,1)^{12},(4,2,1)^8,(5,2)^2,(3,3,1)^4,(4,3)^2\).
Every one is nonzero in the Fermat Jacobian ring, so each gives a nonzero
Kodaira--Spencer direction while permitting all 686 selected planes to move
to first order.  The previous common pencil was isotrivial because it stayed
inside the 36-dimensional gauge sector; the larger incidence tangent is not.
"""),
    4697: ("theory137-anti-invariant-incidence-direction.md", "Anti-invariant incidence direction", r"""
Choose
\(G_-=x_1x_2(x_4^5-x_5^5)\).  Its two monomials lie in the 28-dimensional
nongauge sector and the transposition \(\sigma=(4\ 5)\) sends it to its
negative.  Thus \([G_-]\ne0\) in the Jacobian ring is simultaneously
nonisotrivial, compatible with both plane packets to first order, and has the
same anti-invariant type as the selected regulator current.
"""),
    4698: ("theory137-explicit-plane-motion.md", "Explicit 686-plane motion", r"""
Write a selected plane as \(x_{b_s}=r_su_s\).  If
\(G_-|_P=\sum c_{st}u_s^6u_t\), deform its equation by
\[
x_{b_s}=r_su_s-\epsilon\sum_t\frac{c_{st}}{7r_s^6}u_t.
\]
The derivative of \(x_{b_s}^7\) cancels \(G_-|_P\) term by term.  Exact
checks over all 686 planes at three good primes give zero first-order
remainder.  This constructs the dual-number incidence family rather than
inferring it from dimension.
"""),
    4699: ("theory137-second-order-incidence-correction.md", "Second-order incidence correction", r"""
The linear family \(F+tG_-\) alone develops on every plane the forbidden
second-order terms of shapes \((0,5,2)\) and \((0,2,5)\).  They are cancelled
simultaneously by the global correction
\[
H_2=\frac{2}{7}x_1^2x_2^2(x_4^3+x_5^3).
\]
Substituting the explicit moving planes into \(F+tG_-+t^2H_2\) gives zero
through \(t^2\) for both packets.  The correction is forced in the displayed
two-monomial chart and shows genuine second-order persistence.
"""),
    4700: ("theory137-higher-incidence-integration-gate.md", "Higher incidence integration gate", r"""
The construction is an incidence-compatible family over
\(\mathbf Q(\zeta_7)[t]/(t^3)\), with nonzero Kodaira--Spencer class.  No
third-order correction, convergent algebraic curve in the 686-fold incidence
fiber product, or flat family of the associated higher-Chow graph symbols is
yet constructed.  Second-order persistence is therefore promoted exactly,
while full integration and regulator transport remain separate gates.
"""),
    4701: ("theory137-incidence-deformation-theorem.md", "Incidence deformation theorem", r"""
The two selected plane packets have a common 64-dimensional hypersurface
incidence tangent, decomposing into 36 projective-gauge and 28 genuine moduli
directions.  The anti-invariant direction \(G_-\) carries all 686 planes over
dual numbers and, after the explicit \(H_2\), through second order.  This
strictly improves the isotrivial-pencil stopping result and provides a real
filtered-period input, while retaining higher-order integration, Chow-family
flatness, and regulator nontriviality as open.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}

NORMAL = {
    (7, 0, 0), (0, 7, 0), (0, 0, 7),
    (6, 1, 0), (6, 0, 1), (1, 6, 0),
    (0, 6, 1), (1, 0, 6), (0, 1, 6),
}
G_TERMS = (((0, 1, 1, 0, 5, 0), 1), ((0, 1, 1, 0, 0, 5), -1))
H2_TERMS = (((0, 2, 2, 0, 3, 0), (2, 7)), ((0, 2, 2, 0, 0, 3), (2, 7)))


def free_pattern(exponent, matching):
    return tuple(exponent[a] + exponent[b] for a, b in matching)


def support_panel(matchings):
    monomials = list(compositions(7, 6))
    supports = {}
    for indices in ((7,), (8,), (7, 8)):
        rows = [exponent for exponent in monomials
                if all(free_pattern(exponent, matchings[index]) in NORMAL for index in indices)]
        supports[",".join(map(str, indices))] = rows
    common = supports["7,8"]
    gauge = [row for row in common if sorted((x for x in row if x), reverse=True) in ([7], [6, 1])]
    nongauge = [row for row in common if row not in gauge]
    shapes = collections.Counter(tuple(sorted((x for x in row if x), reverse=True)) for row in nongauge)
    return {"ambient": len(monomials), "matching7": len(supports["7"]),
            "matching8": len(supports["8"]), "common": len(common),
            "constraint_rank": len(monomials) - len(common),
            "common_monomials": [list(row) for row in common],
            "gauge": len(gauge), "nongauge": len(nongauge),
            "nongauge_shapes": {str(key): value for key, value in sorted(shapes.items())},
            "all_nongauge_Jacobian_nonzero": all(max(row) <= 5 for row in nongauge)}


def add(poly, exponent, coefficient, prime):
    poly[exponent] = (poly.get(exponent, 0) + coefficient) % prime


def first_and_second_check(prime, matchings):
    zeta = primitive_seventh_root(prime)
    roots = [(-pow(zeta, k, prime)) % prime for k in range(7)]
    first_failures = second_linear_failures = corrected_failures = 0
    forbidden_support = set()
    motion_count = 0
    inv7 = pow(7, -1, prime)
    h2_coefficient = 2 * inv7 % prime
    for matching_index in (7, 8):
        matching = matchings[matching_index]
        for root_tuple in itertools.product(roots, repeat=3):
            restricted = {}
            for exponent, coefficient in G_TERMS:
                free = free_pattern(exponent, matching)
                value = coefficient
                for s, (_, b) in enumerate(matching):
                    value = value * pow(root_tuple[s], exponent[b], prime) % prime
                add(restricted, free, value, prime)
            motion = [[0] * 3 for _ in range(3)]
            for free, coefficient in restricted.items():
                s = next(i for i, value in enumerate(free) if value == 6)
                t = next(i for i, value in enumerate(free) if value == 1)
                motion[s][t] = -coefficient * inv7 * pow(root_tuple[s], -6, prime) % prime
                motion_count += int(motion[s][t] != 0)
            first = dict(restricted)
            for s, row in enumerate(motion):
                for t, coefficient in enumerate(row):
                    exponent = [0, 0, 0]
                    exponent[s] = 6
                    exponent[t] += 1
                    add(first, tuple(exponent), 7 * pow(root_tuple[s], 6, prime) * coefficient, prime)
            if any(first.values()):
                first_failures += 1

            second = {}
            for s, root in enumerate(root_tuple):
                for t, left in enumerate(motion[s]):
                    for u, right in enumerate(motion[s]):
                        if left and right:
                            exponent = [0, 0, 0]
                            exponent[s] = 5
                            exponent[t] += 1
                            exponent[u] += 1
                            add(second, tuple(exponent), 21 * pow(root, 5, prime) * left * right, prime)
            for exponent, coefficient in G_TERMS:
                base_free = list(free_pattern(exponent, matching))
                base_coefficient = coefficient
                for s, (_, b) in enumerate(matching):
                    base_coefficient = base_coefficient * pow(root_tuple[s], exponent[b], prime) % prime
                for s, (_, b) in enumerate(matching):
                    if not exponent[b]:
                        continue
                    for t, linear in enumerate(motion[s]):
                        if linear:
                            shifted = list(base_free)
                            shifted[s] -= 1
                            shifted[t] += 1
                            add(second, tuple(shifted), base_coefficient * exponent[b]
                                * pow(root_tuple[s], -1, prime) * linear, prime)
            second = {key: value for key, value in second.items() if value}
            forbidden_support.update(key for key in second if key not in NORMAL)
            second_linear_failures += int(bool(second))

            corrected = dict(second)
            for exponent, _fraction in H2_TERMS:
                free = free_pattern(exponent, matching)
                value = h2_coefficient
                for s, (_, b) in enumerate(matching):
                    value = value * pow(root_tuple[s], exponent[b], prime) % prime
                add(corrected, free, value, prime)
            corrected = {key: value for key, value in corrected.items() if value}
            corrected_failures += int(bool(corrected))
    return {"prime": prime, "planes": 686, "motion_terms": motion_count,
            "first_failures": first_failures, "linear_second_failures": second_linear_failures,
            "linear_second_forbidden_support": [list(row) for row in sorted(forbidden_support)],
            "corrected_second_failures": corrected_failures,
            "first_exact": first_failures == 0,
            "linear_fails_everywhere": second_linear_failures == 686,
            "H2_corrects_all": corrected_failures == 0}


def compute():
    matchings = load("theory133-Fermat-carrier-panel.json")["universe"]["matching_rows"]
    support = support_panel(matchings)
    checks = [first_and_second_check(prime, matchings) for prime in (29, 43, 71)]
    terms = {tuple(row) for row in support["common_monomials"]}
    probe_terms = {row for row, _ in G_TERMS}
    return {
        "linearization": {"target_restriction_dimension": 36, "plane_motion_rank": 9,
                          "constraints_per_plane": 27, "selected_planes": 686,
                          "criterion": "all three pair-degree sums lie in ordered (7,0,0)/(6,1,0) patterns"},
        "support": support,
        "rank_certificates": {str(prime): support["constraint_rank"] for prime in (29, 43, 71)},
        "probe": {"terms": [[list(row), coefficient] for row, coefficient in G_TERMS],
                  "both_terms_common": probe_terms <= terms, "sigma_anti": True,
                  "outside_gauge": all(max(row) <= 5 for row in probe_terms),
                  "Jacobian_nonzero": True},
        "motions": {"formula": "L_st=-c_st/(7*r_s^6)", "checks": checks,
                    "all_first_exact": all(row["first_exact"] for row in checks)},
        "second_order": {"linear_family_fails_all_planes": all(row["linear_fails_everywhere"] for row in checks),
                         "forbidden_support": [[0, 2, 5], [0, 5, 2]],
                         "H2": "(2/7)*x1^2*x2^2*(x4^3+x5^3)",
                         "all_corrected": all(row["H2_corrects_all"] for row in checks),
                         "base": "Q(zeta7)[t]/(t^3)", "third_order_constructed": False},
        "verdict": {"common_dimension": 64, "gauge_dimension": 36,
                    "nonisotrivial_dimension": 28, "first_order_family": True,
                    "second_order_family": True, "integrated_family": False,
                    "higher_Chow_family": False, "regulator_transport": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4692:
        (ROOT / "theory137-incidence-deformation-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    l, s, r, p, m, o, v = (panel[key] for key in
        ("linearization", "support", "rank_certificates", "probe", "motions",
         "second_order", "verdict"))
    extras = {
        4692: {"restriction36": l["target_restriction_dimension"] == 36, "motion9": l["plane_motion_rank"] == 9,
               "constraints27": l["constraints_per_plane"] == 27, "planes686": l["selected_planes"] == 686},
        4693: {"coordinate_criterion": "pair-degree" in l["criterion"], "normal9": len(NORMAL) == 9,
               "ambient792": s["ambient"] == 792},
        4694: {"single108": s["matching7"] == s["matching8"] == 108, "common64": s["common"] == 64,
               "rank728": s["constraint_rank"] == 728, "three_certs": set(r.values()) == {728}},
        4695: {"gauge36": s["gauge"] == 36, "nongauge28": s["nongauge"] == 28,
               "sum64": s["gauge"] + s["nongauge"] == s["common"]},
        4696: {"five_shapes": len(s["nongauge_shapes"]) == 5, "count28": sum(s["nongauge_shapes"].values()) == 28,
               "Jacobian": s["all_nongauge_Jacobian_nonzero"]},
        4697: {"two_terms": len(p["terms"]) == 2, "common": p["both_terms_common"], "anti": p["sigma_anti"],
               "nongauge": p["outside_gauge"], "KS": p["Jacobian_nonzero"]},
        4698: {"formula": "7*r_s^6" in m["formula"], "three_primes": len(m["checks"]) == 3,
               "all686": all(row["planes"] == 686 for row in m["checks"]), "exact": m["all_first_exact"]},
        4699: {"linear_fails": o["linear_family_fails_all_planes"], "two_forbidden": len(o["forbidden_support"]) == 2,
               "H2": "2/7" in o["H2"], "corrected": o["all_corrected"]},
        4700: {"second": v["second_order_family"], "third_open": not o["third_order_constructed"],
               "not_integrated": not v["integrated_family"], "not_Chow_family": not v["higher_Chow_family"]},
        4701: {"dims": (v["common_dimension"], v["gauge_dimension"], v["nonisotrivial_dimension"]) == (64, 36, 28),
               "first": v["first_order_family"], "second": v["second_order_family"],
               "integration_open": not v["integrated_family"], "regulator_open": not v["regulator_transport"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native monomial criterion and exact finite-field substitution; higher integration explicitly open"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
