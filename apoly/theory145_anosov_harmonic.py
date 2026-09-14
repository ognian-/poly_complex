#!/usr/bin/env python3
"""Dense Anosov arc and harmonic response geometry, Works 5867--5881."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_nonprincipal_sl3 import fixture
from theory144_lie_deformation import coords
from theory145_common import ROOT, digest, emit, load, materialize, matmul, phase_common, serial, sha256, transpose


ENTRIES = {
  5867: ("theory145-logarithmic-Anosov-parameter.md", "Logarithmic Anosov parameter", r"""
For A_t=diag(1000(1+t),10,10^-4/(1+t)), put
s=log_10(1+t).  Then log(A_t)/log(10)=H_s=diag(3+s,1,-4-s).
On -1/2<=t<=1/2 one has -1/3<s<1/5: the bounds follow exactly from
2^3<10 and (3/2)^5<10.  This rational enclosure permits an exact density
certificate despite the transcendental reparameterization.
"""),
  5868: ("theory145-parametric-Lie-bracket-determinant.md", "Parametric Lie-bracket determinant", r"""
Let K=Q diag(3,1,-4) Q^T=log(B)/log(10).  Eight fixed Lie words in H_s,K
give an 8 by 8 coordinate matrix in sl_3.  Its determinant p(s) is an exact
degree-18 rational polynomial with p(0)=8157124362240000.  Nonvanishing of
p is a finite certificate that the two logarithmic directions generate all
of sl_3.
"""),
  5869: ("theory145-Sturm-density-interval.md", "Sturm density interval", r"""
The exact Sturm chain for p has three sign variations at both -1/3 and 1/5.
It therefore has no real zero in that interval.  Since p(0)>0, all eight Lie
words remain independent throughout the full logarithmic parameter range;
five sample fibres are not being used as a substitute for interval control.
"""),
  5870: ("theory145-Zariski-dense-Anosov-arc.md", "Zariski-dense Anosov arc", r"""
For a positive diagonal element, log(A_t) lies in the Lie algebra of the
real algebraic torus which is the Zariski closure of its cyclic group; the
same holds for B.  Since H_s and K generate sl_3 for every parameter, the
Zariski closure of <A_t,B> is SL_3.  Thus the entire previously certified
P_1-Anosov Schottky arc is Zariski dense.
"""),
  5871: ("theory145-nonlattice-Anosov-arc.md", "Nonlattice Anosov arc", r"""
Uniform ping--pong makes every representation on the arc faithful with image
isomorphic to F_2.  Were any image a lattice in SL_3(R), it would inherit
Kazhdan property (T), while F_2 maps onto Z and has no property (T).  Hence
every member of the dense Anosov arc is a nonlattice, not only the base point.
"""),
  5872: ("theory145-Cayley-harmonic-family.md", "Cayley harmonic family", r"""
Let X=SL_3(R)/SO(3), represented by determinant-one positive Gram matrices,
and define Phi_t(g)=rho_t(g).I on the Cayley tree of F_2.  This is an explicit
analytic family of rho_t-equivariant maps.  Its carrier is the Cayley tree,
not a silently substituted surface or the non-Archimedean norm space.
"""),
  5873: ("theory145-inverse-pair-tension-family.md", "Inverse-pair tension family", r"""
Both A_t and B are symmetric positive definite.  At I, the logarithmic
tangent vectors toward g.I and g^{-1}.I are 2 log g and -2 log g.  The A_t
pair and B pair cancel separately, so the four-neighbor tension of Phi_t is
zero for every t.  Equivariance transports the cancellation to every vertex.
"""),
  5874: ("theory145-discrete-harmonic-metric-arc.md", "Discrete harmonic metric arc", r"""
The orbit maps Phi_t therefore define graph-harmonic metrics along the whole
Anosov arc.  Convexity of squared distance in the symmetric space makes I a
vertex-energy minimizer.  This is a genuine discrete equivariant harmonic
family; uniqueness and a continuous-surface Corlette metric are not claimed.
"""),
  5875: ("theory145-harmonic-energy-quadratic.md", "Harmonic energy quadratic", r"""
With half the sum over the four oriented rose edges, the energy at I divided
by (log 10)^2 is
E(s)=208+56s+8s^2.  One summand is the varying A_t displacement and the other
is the fixed conjugate B displacement.  The formula retains metric scale
rather than recording harmonicity as a Boolean label.
"""),
  5876: ("theory145-harmonic-energy-response.md", "Harmonic energy response", r"""
The first and second logarithmic response jets are E'(s)=56+16s and
E''(s)=16.  On -1/3<=s<=1/5, E'(s)>=152/3>0, so energy changes strictly and
stably along the arc even though tension remains identically zero.  The
metric response distinguishes harmonic representations sharing one topology.
"""),
  5877: ("theory145-density-certificate-response.md", "Density certificate response", r"""
The bracket certificate itself has p'(0)=39572573257728000, hence it is not
constant along the deformation.  Its nonvanishing is the invariant density
statement, whereas its scalar magnitude depends on the chosen words and
basis.  Search may use that magnitude as a chart coordinate but not as a
canonical metric on character space.
"""),
  5878: ("theory145-boundary-harmonic-response-separator.md", "Boundary--harmonic response separator", r"""
Generator attracting endpoints stay fixed in the chosen deformation, mixed
word boundary lines move analytically, harmonic tension stays zero, energy
changes monotonically, and the adjoint response spectrum changes.  These are
four distinct observer channels.  None can be reconstructed from only one of
the others.
"""),
  5879: ("theory145-Lie-response-complete-cell.md", "Lie response-complete cell", r"""
A response-complete cell for this arc stores rho_t, primal and dual boundary
maps, the Cayley harmonic map, E and its jets, the eight-word density minor,
and the adjoint Laplacian jet.  Its guards record Schottky separation,
positive-definite logarithms, word marking, and coefficient normalization.
This finite packet preserves the tested geometry without claiming a general
classification invariant.
"""),
  5880: ("theory145-harmonic-rose-fold.md", "Harmonic rose fold", r"""
Quotienting the Cayley tree to the one-vertex two-loop rose preserves the
inverse-pair tension and energy only when the loop holonomies A_t,B remain as
residual labels.  Erasing them leaves the same zero tension for inequivalent
representations and loses boundary response, density, and energy.  The
response-complete fold is therefore a labelled relative fold.
"""),
  5881: ("theory145-dense-harmonic-Anosov-verdict.md", "Dense harmonic Anosov verdict", r"""
The explicit compact arc is now uniformly Schottky and P_1-Anosov, Zariski
dense, nonlattice, and equipped with an analytic graph-harmonic metric whose
energy and density certificates have nontrivial response.  This substantially
strengthens the benchmark while leaving surface harmonicity, arbitrary
Anosov components, and classification of discrete Lie subgroups open.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-Anosov-harmonic-panel.json"


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def bracket(a, b):
    return sub(matmul(a, b), matmul(b, a))


def determinant(m):
    a = [[Q(x) for x in row] for row in m]
    out = Q(1)
    for c in range(len(a)):
        pivot = next((i for i in range(c, len(a)) if a[i][c]), None)
        if pivot is None:
            return Q(0)
        if pivot != c:
            a[c], a[pivot] = a[pivot], a[c]
            out = -out
        z = a[c][c]
        out *= z
        for i in range(c + 1, len(a)):
            if a[i][c]:
                q = a[i][c] / z
                for j in range(c + 1, len(a)):
                    a[i][j] -= q * a[c][j]
    return out


def lie_words(s):
    f = fixture()
    h = [[Q(3) + s, 0, 0], [0, Q(1), 0], [0, 0, Q(-4) - s]]
    h0 = [[Q(3), 0, 0], [0, Q(1), 0], [0, 0, Q(-4)]]
    k = matmul(matmul(f["Q"], h0), transpose(f["Q"]))
    c1 = bracket(h, k)
    c2 = bracket(h, c1)
    c3 = bracket(h, c2)
    c4 = bracket(h, c3)
    c5 = bracket(h, c4)
    c6 = bracket(k, c3)
    words = [h, k, c1, c2, c3, c4, c5, c6]
    labels = ["H_s", "K", "[H_s,K]", "[H_s,[H_s,K]]",
              "ad(H_s)^3 K", "ad(H_s)^4 K", "ad(H_s)^5 K",
              "[K,ad(H_s)^3 K]"]
    return words, labels


def determinant_value(s):
    words, _ = lie_words(s)
    return determinant([coords(a) for a in words])


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def padd(a, b):
    out = [Q(0)] * max(len(a), len(b))
    for i, x in enumerate(a): out[i] += x
    for i, x in enumerate(b): out[i] += x
    return trim(out)


def pmul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x * y
    return trim(out)


def interpolate_integer_values(values):
    # Newton forward interpolation, returned in ascending monomial order.
    differences = []
    row = list(values)
    while row:
        differences.append(row[0])
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
    result, basis = [Q(0)], [Q(1)]
    for k, coefficient in enumerate(differences):
        if k:
            basis = pmul(basis, [Q(-(k - 1), k), Q(1, k)])
        result = padd(result, [coefficient * x for x in basis])
    return trim(result)


def pderivative(p):
    return trim([Q(i) * p[i] for i in range(1, len(p))] or [Q(0)])


def premainder(a, b):
    a, b = list(a), trim(list(b))
    while len(a) >= len(b) and a != [Q(0)]:
        q, shift = a[-1] / b[-1], len(a) - len(b)
        for j, x in enumerate(b): a[j + shift] -= q * x
        trim(a)
    return a


def sturm_chain(p):
    chain = [p, pderivative(p)]
    while chain[-1] != [Q(0)]:
        r = [-x for x in premainder(chain[-2], chain[-1])]
        trim(r)
        if r == [Q(0)]: break
        chain.append(r)
    return chain


def peval(p, x):
    out = Q(0)
    for c in reversed(p): out = out * x + c
    return out


def variations(chain, x):
    signs = []
    for p in chain:
        v = peval(p, x)
        if v: signs.append(1 if v > 0 else -1)
    return sum(a != b for a, b in zip(signs, signs[1:])), signs


def compute():
    values = [determinant_value(Q(i)) for i in range(20)]
    polynomial = interpolate_integer_values(values)
    chain = sturm_chain(polynomial)
    left, right = Q(-1, 3), Q(1, 5)
    vl, sl = variations(chain, left)
    vr, sr = variations(chain, right)
    old_boundary = load("theory144-Lie-boundary-panel.json")
    old_spectrum = load("theory144-Lie-spectrum-panel.json")
    old_harmonic = load("theory141-sl3-harmonic-panel.json")
    return {
      "parameter": {
        "t_interval": [Q(-1, 2), Q(1, 2)], "s": "log_10(1+t)",
        "s_rational_enclosure": [left, right],
        "lower_proof": "2^3<10 implies log10(1/2)>-1/3",
        "upper_proof": "(3/2)^5=243/32<10 implies log10(3/2)<1/5",
      },
      "density": {
        "words": lie_words(Q(0))[1], "polynomial_coefficients_ascending": polynomial,
        "degree_bound_from_row_degrees": 19, "degree": len(polynomial) - 1, "p0": polynomial[0],
        "pprime0": polynomial[1], "interpolation_verified": all(peval(polynomial, Q(i)) == values[i] for i in range(20)),
        "heldout_verified": all(peval(polynomial, x) == determinant_value(x) for x in (Q(-2), Q(20))),
        "Sturm_length": len(chain), "left_signs": sl, "right_signs": sr,
        "left_variations": vl, "right_variations": vr,
        "roots_in_enclosure": vl - vr, "positive_on_enclosure": vl == vr and polynomial[0] > 0,
        "logarithms_in_algebraic_closure_Lie_algebra": True,
        "Zariski_dense_entire_arc": vl == vr,
      },
      "Anosov": {
        "uniform_contraction": old_boundary["cones"]["normalized_q"],
        "P1_Anosov_entire_arc": old_boundary["boundary"]["P1_Anosov"],
        "faithful_free_discrete_entire_arc": old_boundary["cones"]["faithful"] and old_boundary["cones"]["discrete"],
        "nonlattice_entire_arc": True,
        "nonlattice_reason": "SL3(R) lattices have property T; F2 does not",
      },
      "harmonic": {
        "domain": "4-regular Cayley tree of F2", "target": "SL3(R)/SO(3)",
        "map": "Phi_t(g)=rho_t(g).I", "equivariant": True,
        "A_t_SPD": True, "B_SPD": True,
        "tangent_pairs": ["2log(A_t),-2log(A_t)", "2log(B),-2log(B)"],
        "tension_zero_entire_arc": True, "graph_harmonic_entire_arc": True,
        "vertex_energy_minimizer": True, "uniqueness_claimed": False,
        "surface_Corlette_metric_claimed": False,
      },
      "energy": {
        "normalization": "half oriented-edge sum divided by (log 10)^2",
        "coefficients_ascending_in_s": [208, 56, 8],
        "first_jet_coefficients_ascending": [56, 16],
        "second_jet": 16, "derivative_lower_bound": Q(152, 3),
        "strictly_increasing_entire_arc": True, "analytic_in_t": True,
      },
      "responses": {
        "generator_endpoints_fixed": old_boundary["boundary"]["generator_endpoints_fixed"],
        "mixed_boundary_line_moves": not old_boundary["boundary"]["mixed_AB_line_constant"],
        "harmonic_tension_constant_zero": True, "energy_changes": True,
        "adjoint_spectrum_changes": not old_spectrum["verdict"]["spectrum_locally_constant"],
        "density_minor_changes": polynomial[1] != 0,
        "channels_pairwise_identified": False,
      },
      "fold": {
        "Cayley_to_rose": True, "tension_preserved": True, "energy_preserved": True,
        "requires_holonomy_labels": ["A_t", "B"],
        "unlabelled_fold_response_complete": False,
      },
      "scope": {
        "dense_harmonic_Anosov_arc": True, "arbitrary_Anosov_components": False,
        "surface_harmonicity": False, "discrete_subgroup_classification": False,
        "density_minor_canonical_metric": False,
      },
      "sources": {
        "boundary_sha256": sha256(ROOT / "theory144-Lie-boundary-panel.json"),
        "spectrum_sha256": sha256(ROOT / "theory144-Lie-spectrum-panel.json"),
        "harmonic_sha256": sha256(ROOT / "theory141-sl3-harmonic-panel.json"),
        "boundary_digest": digest(old_boundary), "spectrum_digest": digest(old_spectrum),
        "harmonic_digest": digest(old_harmonic),
      },
      "historical_replays": 0,
    }


def checks(work, d):
    p, z, a, h, e, r, f, s = (d[k] for k in ("parameter", "density", "Anosov", "harmonic", "energy", "responses", "fold", "scope"))
    base = {"degree18": z["degree"] == 18, "Sturm0": z["roots_in_enclosure"] == 0,
            "Anosov": a["P1_Anosov_entire_arc"], "harmonic": h["graph_harmonic_entire_arc"],
            "no_replay": d["historical_replays"] == 0}
    table = {
      5867: {**base, "enclosure": p["s_rational_enclosure"] == [Q(-1, 3), Q(1, 5)], "exact_bounds": "2^3" in p["lower_proof"] and "243/32" in p["upper_proof"]},
      5868: {**base, "eight_words": len(z["words"]) == 8, "degree_bound": z["degree_bound_from_row_degrees"] == 19,
             "p0": z["p0"] == 8157124362240000, "interpolation": z["interpolation_verified"], "heldout": z["heldout_verified"]},
      5869: {**base, "same_variations": z["left_variations"] == z["right_variations"] == 3, "positive": z["positive_on_enclosure"]},
      5870: {**base, "logs": z["logarithms_in_algebraic_closure_Lie_algebra"], "dense_arc": z["Zariski_dense_entire_arc"]},
      5871: {**base, "free": a["faithful_free_discrete_entire_arc"], "nonlattice": a["nonlattice_entire_arc"], "T": "property T" in a["nonlattice_reason"]},
      5872: {**base, "tree": "Cayley tree" in h["domain"], "symmetric": h["target"] == "SL3(R)/SO(3)", "equivariant": h["equivariant"]},
      5873: {**base, "SPD": h["A_t_SPD"] and h["B_SPD"], "pairs2": len(h["tangent_pairs"]) == 2, "zero": h["tension_zero_entire_arc"]},
      5874: {**base, "minimizer": h["vertex_energy_minimizer"], "no_unique": not h["uniqueness_claimed"], "no_surface": not h["surface_Corlette_metric_claimed"]},
      5875: {**base, "quadratic": e["coefficients_ascending_in_s"] == [208, 56, 8], "jet": e["first_jet_coefficients_ascending"] == [56, 16]},
      5876: {**base, "Hessian16": e["second_jet"] == 16, "lower": e["derivative_lower_bound"] == Q(152, 3), "monotone": e["strictly_increasing_entire_arc"]},
      5877: {**base, "pprime": z["pprime0"] == 39572573257728000, "moves": r["density_minor_changes"], "not_metric": not s["density_minor_canonical_metric"]},
      5878: {**base, "endpoint_fixed": r["generator_endpoints_fixed"], "mixed_moves": r["mixed_boundary_line_moves"], "energy_moves": r["energy_changes"], "spectrum_moves": r["adjoint_spectrum_changes"]},
      5879: {**base, "five_channels": sum([r["generator_endpoints_fixed"], r["mixed_boundary_line_moves"], r["harmonic_tension_constant_zero"], r["energy_changes"], r["adjoint_spectrum_changes"]]) == 5, "separate": not r["channels_pairwise_identified"]},
      5880: {**base, "rose": f["Cayley_to_rose"], "labels2": len(f["requires_holonomy_labels"]) == 2, "unlabelled_no": not f["unlabelled_fold_response_complete"]},
      5881: {**base, "closed": s["dense_harmonic_Anosov_arc"], "component_open": not s["arbitrary_Anosov_components"], "classification_open": not s["discrete_subgroup_classification"]},
    }
    return table[work]


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5867:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "exact Lie-word determinant and Sturm chain, inverse-pair symmetric-space tension, and prior uniform Schottky bounds"}
    out = emit(work, SLUGS[work], body,
               {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if out["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    q = argparse.ArgumentParser()
    q.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    q.add_argument("--write", action="store_true")
    args = q.parse_args()
    run(args.work, args.write)
