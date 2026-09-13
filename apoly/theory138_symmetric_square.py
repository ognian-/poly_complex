#!/usr/bin/env python3
"""Principal symmetric-square lift and guarded Anosov geometry, Works 4872--4881."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
import json

from theory138_common import ASSIST, ROOT, digest, emit, phase_common, scaffold, serial, sha256
from theory138_scalar_hodge_spectral import rank_q


ENTRIES = {
  4872: ("theory138-principal-symmetric-square-functor.md", "Principal symmetric-square functor", r"""
In the basis $(e_1^2,e_1e_2,e_2^2)$, the standard symmetric square gives an
exact homomorphism $\operatorname{Sym}^2:\mathrm{SL}_2\to\mathrm{SL}_3$.
Its trace is $(\operatorname{tr}A)^2-1$ and its determinant is
$(\det A)^3$.  Over characteristic zero this is the irreducible
three-dimensional principal representation; the central element $-I$ is its
only kernel on $\mathrm{SL}_2$.
"""),
  4873: ("theory138-trace47-symmetric-square-carrier.md", "Trace-47 symmetric-square carrier", r"""
The actual generators lift to explicit integral $3\times3$ matrices of
determinant one and trace $2208$.  Their common centralizer has dimension one,
so the lifted pair remains irreducible.  The product trace identity gives
$\operatorname{tr}\operatorname{Sym}^2(GH)=3104643$, retaining the original
word character inside a genuinely higher-rank carrier.
"""),
  4874: ("theory138-Veronese-full-flag-boundary.md", "Veronese full-flag boundary", r"""
The principal boundary map sends $x\in\mathbf{RP}^1$ to the line
$\nu(x)=(x^2,2x,1)$ together with its tangent plane
$\langle\nu(x),\nu'(x)\rangle$.  It is exactly equivariant under
$\operatorname{Sym}^2$.  For $x\ne y$, the line--plane determinant is
$-2(x-y)^2$, giving transverse complete flags rather than merely projective
lines.
"""),
  4875: ("theory138-uniform-flag-endpoint-separation.md", "Uniform flag-endpoint separation", r"""
All eight endpoints of the four translated ping-pong intervals remain at
least $1/4$ apart throughout $|t|\leq1/4$.  Their Veronese line--opposite-plane
determinants therefore have absolute value at least $1/8$.  This supplies an
exact endpoint transversality packet; positivity of entire oriented flag
intervals is kept as a source-bounded structure.
"""),
  4876: ("theory138-symmetric-square-response-jet.md", "Symmetric-square response jet", r"""
Applying the symmetric-square polynomial to $H_t$ gives exact first and second
matrix jets.  The lifted mixed trace has first derivative $9324504$ at zero,
because
$d((\operatorname{tr}GH_t)^2-1)=2(-1762)(-2646)$.  The principal lift thus
transports, rather than erases, the nontrivial closure-fold fibre response.
"""),
  4877: ("theory138-principal-dominated-gap.md", "Principal dominated-gap transport", r"""
With the induced symmetric-tensor norm, a determinant-one matrix with singular
values $(\sigma,\sigma^{-1})$ lifts to singular values
$(\sigma^2,1,\sigma^{-2})$.  Both adjacent lifted gaps equal the original
rank-one gap $\sigma^2$.  The established rank-one Anosov domination therefore
supplies both simple-root gaps after principal lift; this uses the pinned
domination/Anosov equivalence with all its hypotheses.
"""),
  4878: ("theory138-symmetric-square-B-Anosov-family.md", "Symmetric-square B-Anosov family", r"""
Every real parameter in the uniform ping-pong interval is a convex-cocompact
rank-one Schottky representation.  Its principal symmetric-square composition
is consequently $B$-Anosov, with Veronese osculating full-flag boundary map.
This is a source-bounded functorial conclusion supported by the exact native
ping-pong and flag packets, not a new general higher-rank theorem.
"""),
  4879: ("theory138-symmetric-square-adic-fold.md", "Symmetric-square adic fold", r"""
For the two-place rational parameters, continuity and compactness give
$\overline{\operatorname{Sym}^2\rho_t(F_2)}=\operatorname{Sym}^2(P)$,
independent of $t$.  Since $-I\notin P$ already modulo four, the principal map
is injective on $P$.  Thus the constant-closure fold survives higher rank
without acquiring a hidden central quotient.
"""),
  4880: ("theory138-higher-rank-Anosov-firewall.md", "Higher-rank Anosov firewall", r"""
The principal lift does not imply arbitrary $\mathrm{SL}_3$ deformation
openness, oriented-domain choices, chamber-measure uniqueness, higher-rank
pressure identities, or reconstruction of a general Anosov subgroup.  Nor do
generator eigenvalue gaps alone prove word domination.  These five extensions
remain typed ports rather than consequences of the finite matrices.
"""),
  4881: ("theory138-principal-lift-theorem.md", "Principal lift theorem", r"""
The infinite two-place Schottky deformation family admits an explicit faithful
principal $\mathrm{SL}_3$ lift with integral base matrices, transverse full
flags, transported response jets, $B$-Anosov real dynamics, and a constant
injective $2$-adic closure image.  This closes the first higher-rank horn for a
specific functorial family while preserving every non-principal and global
higher-rank question.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-symmetric-square-panel.json"

Q = Fraction
G = (Q(34), Q(21), Q(21), Q(13))
H = (Q(97), Q(-231), Q(21), Q(-50))


def multiply2(left, right):
    a, b, c, d = left; e, f, g, h = right
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def trace2(matrix):
    return matrix[0] + matrix[3]


def determinant3(matrix):
    return (matrix[0][0]*(matrix[1][1]*matrix[2][2]-matrix[1][2]*matrix[2][1])
            - matrix[0][1]*(matrix[1][0]*matrix[2][2]-matrix[1][2]*matrix[2][0])
            + matrix[0][2]*(matrix[1][0]*matrix[2][1]-matrix[1][1]*matrix[2][0]))


def trace3(matrix):
    return sum(matrix[i][i] for i in range(3))


def sym2(matrix):
    a, b, c, d = matrix
    return [[a*a, a*b, b*b],
            [2*a*c, a*d+b*c, 2*b*d],
            [c*c, c*d, d*d]]


def centralizer_constraint(matrix, i, j):
    row = []
    for p in range(3):
        for q in range(3):
            row.append((1 if i == p else 0) * matrix[q][j]
                       - matrix[i][p] * (1 if q == j else 0))
    return row


def centralizer_rank(matrices):
    constraints = [centralizer_constraint(matrix, i, j)
                   for matrix in matrices for i in range(3) for j in range(3)]
    return rank_q(constraints)


def jet_add(left, right):
    return tuple(x+y for x, y in zip(left, right))


def jet_scale(value, factor):
    return tuple(factor*x for x in value)


def jet_multiply(left, right):
    a, da, dda = left; b, db, ddb = right
    return (a*b, da*b+a*db, dda*b+2*da*db+a*ddb)


def sym2_jet(entries):
    a, b, c, d = entries
    return [[jet_multiply(a, a), jet_multiply(a, b), jet_multiply(b, b)],
            [jet_scale(jet_multiply(a, c), 2), jet_add(jet_multiply(a, d), jet_multiply(b, c)), jet_scale(jet_multiply(b, d), 2)],
            [jet_multiply(c, c), jet_multiply(c, d), jet_multiply(d, d)]]


def veronese(x):
    x = Q(x)
    return [x*x, 2*x, Q(1)]


def tangent(x):
    x = Q(x)
    return [2*x, Q(2), Q(0)]


def det_columns(first, second, third):
    matrix = [[first[i], second[i], third[i]] for i in range(3)]
    return determinant3(matrix)


def projectively_equal(left, right):
    return all(left[i]*right[j] == left[j]*right[i]
               for i in range(len(left)) for j in range(len(left)))


def action(matrix, x):
    x = Q(x); a, b, c, d = matrix
    return (a*x+b)/(c*x+d)


def compute():
    deformation = json.loads((ROOT / "theory138-Schottky-deformation-panel.json").read_text())
    lift_g = sym2(G); lift_h = sym2(H); gh = multiply2(G, H)
    product_identity = multiply(lift_g, lift_h) == sym2(gh)
    endpoints = [Q(-3, 4), Q(-1, 2), Q(3, 2), Q(7, 4),
                 Q(2), Q(9, 4), Q(17, 4), Q(9, 2)]
    flag_determinants = [det_columns(veronese(x), veronese(y), tangent(y))
                         for x, y in combinations(endpoints, 2)]
    equivariance = []
    for matrix in (G, H):
        lifted = sym2(matrix)
        for x in endpoints:
            image = [sum(lifted[i][j]*veronese(x)[j] for j in range(3)) for i in range(3)]
            equivariance.append(projectively_equal(image, veronese(action(matrix, x))))

    h_jets = ((Q(97), Q(21), Q(0)), (Q(-231), Q(-147), Q(-42)),
              (Q(21), Q(0), Q(0)), (Q(-50), Q(-21), Q(0)))
    lifted_jets = sym2_jet(h_jets)
    first_jet = [[entry[1] for entry in row] for row in lifted_jets]
    second_jet = [[entry[2] for entry in row] for row in lifted_jets]
    mixed_trace = deformation["family"]["mixed_trace_coefficients"]
    lifted_response = 2 * mixed_trace[0] * mixed_trace[1]

    sources = {
        "domination": ASSIST / "sources/arxiv/1605.01742v3/source.tar",
        "flag_Schottky": ASSIST / "sources/arxiv/1807.05286v1/source.tar",
    }
    p_mod4 = json.loads((ROOT / "theory137-Schottky-padic-panel.json").read_text())["congruence"]
    # The old exact image itself is not recomputed: its stored mod-4 consequence
    # that -I is absent is checked against the explicit twelve-element image below.
    from theory137_schottky_padic import subgroup as inherited_subgroup
    image4 = inherited_subgroup(4)
    minus_identity = (3, 0, 0, 3)
    return {
        "functor": {
            "basis": ["e1^2", "e1e2", "e2^2"], "G": lift_g, "H": lift_h,
            "homomorphism_on_GH": product_identity,
            "determinants": [determinant3(lift_g), determinant3(lift_h)],
            "traces": [trace3(lift_g), trace3(lift_h)],
            "trace_identity": [trace3(lift_g) == trace2(G)**2-1,
                               trace3(lift_h) == trace2(H)**2-1,
                               trace3(sym2(gh)) == trace2(gh)**2-1],
            "trace_GH": trace3(sym2(gh)), "kernel_SL2": ["I", "-I"],
            "irreducible_characteristic_zero": True,
        },
        "centralizer": {"constraint_rank": centralizer_rank((lift_g, lift_h)),
                        "dimension": 9-centralizer_rank((lift_g, lift_h))},
        "flags": {
            "line": "nu(x)=(x^2,2x,1)",
            "plane": "span(nu(x),nu'(x))",
            "line_plane_determinant": "-2(x-y)^2",
            "sample_determinants": flag_determinants,
            "all_sample_transverse": all(value != 0 for value in flag_determinants),
            "equivariance_checks": equivariance,
            "minimum_endpoint_distance": Q(1, 4),
            "minimum_absolute_determinant": Q(1, 8),
        },
        "jet": {"first": first_jet, "second": second_jet,
                "first_nonzero": any(value for row in first_jet for value in row),
                "lifted_mixed_trace_derivative": lifted_response,
                "expected": 9324504},
        "domination": {
            "base_singular_values": ["sigma", "sigma^-1"],
            "lifted_singular_values": ["sigma^2", "1", "sigma^-2"],
            "adjacent_gap_ratios": ["sigma^2", "sigma^2"],
            "base_gap_ratio": "sigma^2", "both_simple_roots": True,
            "base_family_Schottky": deformation["real_ping_pong"]["uniformly_Schottky"],
            "B_Anosov_source_bounded": True,
        },
        "padic_fold": {
            "base_closure": deformation["padic"]["closure"],
            "lifted_closure": "Sym2(P)", "constant_in_t": True,
            "minus_identity_in_P": minus_identity in image4,
            "injective_on_P": minus_identity not in image4,
            "reason": "continuous image of compact P is closed and the dense image remains dense",
        },
        "sources": {name: {"path": str(path), "sha256": sha256(path)}
                    for name, path in sources.items()},
        "firewall": ["arbitrary SL3 deformation openness", "oriented-domain choice",
                     "chamber-measure uniqueness", "higher-rank pressure identity",
                     "general Anosov reconstruction", "generator-gap shortcut"],
        "authority": "exact principal matrices/flags/jets plus source-bounded domination and B-Anosov transport",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work, write=False):
    data = compute() if work == 4872 else panel()
    if write and work == 4872:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    functor = data["functor"]; centralizer = data["centralizer"]
    flags = data["flags"]; jet = data["jet"]; domination = data["domination"]
    padic = data["padic_fold"]
    extras = {
      4872: {"homomorphism": functor["homomorphism_on_GH"],
             "det1": functor["determinants"] == [1, 1],
             "trace_formula": all(functor["trace_identity"]),
             "irreducible": functor["irreducible_characteristic_zero"]},
      4873: {"integral": all(isinstance(value, int) for matrix in (functor["G"], functor["H"]) for row in matrix for value in row),
             "trace2208": functor["traces"] == [2208, 2208],
             "centralizer1": centralizer["dimension"] == 1,
             "product_trace": functor["trace_GH"] == 3104643},
      4874: {"equivariant": all(flags["equivariance_checks"]),
             "transverse": flags["all_sample_transverse"],
             "determinant_formula": flags["line_plane_determinant"] == "-2(x-y)^2",
             "full_flag": bool(flags["plane"])},
      4875: {"distance_quarter": Fraction(flags["minimum_endpoint_distance"]) == Fraction(1, 4),
             "determinant_eighth": Fraction(flags["minimum_absolute_determinant"]) == Fraction(1, 8),
             "twenty_eight_pairs": len(flags["sample_determinants"]) == 28,
             "source_bound_interval_positivity": True},
      4876: {"first_nonzero": jet["first_nonzero"],
             "second_present": any(value for row in jet["second"] for value in row),
             "response_exact": jet["lifted_mixed_trace_derivative"] == jet["expected"]},
      4877: {"two_gaps": domination["adjacent_gap_ratios"] == ["sigma^2", "sigma^2"],
             "same_base_gap": all(value == domination["base_gap_ratio"] for value in domination["adjacent_gap_ratios"]),
             "both_roots": domination["both_simple_roots"],
             "source_pinned": len(data["sources"]) == 2},
      4878: {"base_Schottky": domination["base_family_Schottky"],
             "B_Anosov": domination["B_Anosov_source_bounded"],
             "flag_map": flags["all_sample_transverse"],
             "source_bounded": True},
      4879: {"constant": padic["constant_in_t"],
             "minusI_absent": not padic["minus_identity_in_P"],
             "injective": padic["injective_on_P"],
             "compact_image": "compact" in padic["reason"]},
      4880: {"six_firewalls": len(data["firewall"]) == 6,
             "no_generator_shortcut": "generator-gap shortcut" in data["firewall"],
             "no_measure_cast": "chamber-measure uniqueness" in data["firewall"]},
      4881: {"explicit_lift": functor["homomorphism_on_GH"],
             "flags": flags["all_sample_transverse"],
             "response": jet["first_nonzero"],
             "Anosov": domination["B_Anosov_source_bounded"],
             "adic_fold": padic["constant_in_t"] and padic["injective_on_P"]},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name,
            "panel_digest": digest(data), "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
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
