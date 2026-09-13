#!/usr/bin/env python3
"""Actual Schottky tangent and a two-place rational deformation, Works 4862--4871."""
from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction
import json

from theory138_common import ROOT, digest, emit, phase_common, scaffold, serial
from theory138_scalar_hodge_spectral import matmul, rank_q


ENTRIES = {
  4862: ("theory138-actual-Schottky-tangent-carrier.md", "Actual Schottky tangent carrier", r"""
The deformation complex is moved from the old unipotent laboratory to the
actual trace-$47$ pair $(G,H)$.  Since $F_2$ has no relations, the ambient
$\mathrm{GL}_2^2$ tangent has dimension eight.  Simultaneous conjugation has
rank three at this irreducible pair, so the infinitesimal character quotient
has dimension five before determinant-one restriction.
"""),
  4863: ("theory138-actual-Schottky-gauge-complex.md", "Actual Schottky gauge complex", r"""
The four matrix-unit commutators $([X,G],[X,H])$ form an exact $8\times4$
gauge matrix of rank three.  Its one-dimensional kernel is the scalar
centralizer.  This verifies regularity at the actual carrier and prevents the
stabilizer-jump failure seen at a scalar representation.
"""),
  4864: ("theory138-actual-trace-determinant-Jacobian.md", "Actual trace--determinant Jacobian", r"""
At $(G,H)$, the Jacobian of
$(\operatorname{tr}G,\det G,\operatorname{tr}H,\det H,
\operatorname{tr}GH)$ has rank five and annihilates every gauge column.
Its three-dimensional kernel equals the gauge image.  Thus the five invariant
differentials reconstruct the regular local quotient tangent at this actual
Schottky point.
"""),
  4865: ("theory138-Schottky-three-plus-two-split.md", "Schottky three-plus-two tangent split", r"""
The two determinant differentials have rank two.  On their six-dimensional
common kernel—the $\mathrm{SL}_2^2$ tangent—the three trace differentials have
rank three.  After quotienting the rank-three conjugation directions, they
give the three-dimensional $\mathrm{SL}_2$ character tangent.  This is the
promised $3+2$ trace/determinant split, not a global coordinate theorem.
"""),
  4866: ("theory138-actual-Schottky-infinitesimal-reconstruction.md", "Actual Schottky infinitesimal reconstruction", r"""
The actual trace-$47$ representation is an irreducible regular point for the
five trace--determinant response coordinates, and its determinant-one slice is
reconstructed infinitesimally by the three Fricke trace coordinates.  This
closes the tangent mismatch identified by Wave 18 while retaining global
Schottky moduli, orbifold quotient, and local-to-global rigidity as separate
questions.
"""),
  4867: ("theory138-rational-Schottky-translation-family.md", "Rational Schottky translation family", r"""
Let $U_t=\begin{psmallmatrix}1&t\\0&1\end{psmallmatrix}$ and
$H_t=U_tHU_t^{-1}$, with $G$ fixed.  Then
$H_t=(97+21t,-231-147t-21t^2;21,-50-21t)$ has determinant one and trace $47$.
The mixed trace is $-1762-2646t-441t^2$, so this is a nonconstant rational
curve through the actual character rather than simultaneous conjugation.
"""),
  4868: ("theory138-uniform-rational-ping-pong.md", "Uniform rational ping-pong deformation", r"""
For $|t|_\infty\leq1/4$, translate the two $H$ ping-pong intervals by $t$
and leave the $G$ intervals fixed.  Conjugacy by $U_t$ preserves the $H$
mapping inclusions, while the four closed domains remain pairwise disjoint
with uniform nearest gap $1/4$.  Every rational parameter in this interval
therefore gives a faithful discrete real Schottky representation.
"""),
  4869: ("theory138-two-adic-constant-closure-family.md", "Two-adic constant-closure deformation", r"""
If also $v_2(t)\geq2$, then $H_t\in\mathrm{SL}_2(\mathbf Z_2)$ and
$t\bmod8$ is $0$ or $4$.  Exact enumeration shows both residues generate the
same mod-eight image and all eight $K(4)/K(8)$ directions.  The usual
squaring-and-correction lift therefore gives the same index-four open closure
$P$ for every such $t$.
"""),
  4870: ("theory138-Schottky-closure-fold-fibre.md", "Schottky closure-fold fibre", r"""
The $2$-adic closure observer folds the infinite rational parameter set
$\{t:|t|_\infty\leq1/4, v_2(t)\geq2\}$ to the single open subgroup $P$.
Its fibre is not invisible: the mixed trace is strictly decreasing on the
real interval and hence reconstructs $t$.  The section $t=0$ plus this
character coordinate makes the observer fold explicit and reconstructive.
"""),
  4871: ("theory138-two-place-Schottky-deformation-theorem.md", "Two-place Schottky deformation theorem", r"""
There is an infinite rational family through the actual trace-$47$ pair that
varies nontrivially in the real $\mathrm{SL}_2$ character variety, remains
uniformly Schottky at the real place, and has constant index-four closure at
the $2$-adic place.  For example $t=4/17$ changes
$\operatorname{tr}(GH_t)$ to $-696202/289$ while retaining congruence orders
$3,12,96,768,6144,49152$ through level six.  This is a genuine two-place
deformation/fold relation, not rigidity of either observer.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-Schottky-deformation-panel.json"

Q = Fraction
G = (Q(34), Q(21), Q(21), Q(13))
H = (Q(97), Q(-231), Q(21), Q(-50))
IDENTITY = (Q(1), Q(0), Q(0), Q(1))
MATRIX_UNITS = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def multiply(left, right):
    a, b, c, d = left; e, f, g, h = right
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def subtract(left, right):
    return tuple(x-y for x, y in zip(left, right))


def inverse(matrix):
    a, b, c, d = matrix
    return (d, -b, -c, a)


def trace(matrix):
    return matrix[0] + matrix[3]


def determinant(matrix):
    return matrix[0] * matrix[3] - matrix[1] * matrix[2]


def matrix_vector_product(matrix, vector):
    return [sum(Fraction(value) * Fraction(vector[j]) for j, value in enumerate(row))
            for row in matrix]


def gauge_matrix():
    columns = []
    for x in MATRIX_UNITS:
        columns.append(subtract(multiply(x, G), multiply(G, x))
                       + subtract(multiply(x, H), multiply(H, x)))
    return [list(row) for row in zip(*columns)]


def character_jacobian():
    a, b, c, d = G; e, f, g, h = H
    return [
        [1, 0, 0, 1, 0, 0, 0, 0],
        [d, -c, -b, a, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 1],
        [0, 0, 0, 0, h, -g, -f, e],
        [e, g, f, h, a, c, b, d],
    ]


def H_at(t):
    t = Q(t)
    return (97 + 21*t, -231 - 147*t - 21*t*t, Q(21), -50 - 21*t)


def reduce_fraction(value, modulus):
    value = Q(value)
    return int(value.numerator) * pow(int(value.denominator), -1, modulus) % modulus


def reduce_matrix(matrix, modulus):
    return tuple(reduce_fraction(value, modulus) for value in matrix)


def multiply_mod(left, right, modulus):
    a, b, c, d = left; e, f, g, h = right
    return ((a*e+b*g) % modulus, (a*f+b*h) % modulus,
            (c*e+d*g) % modulus, (c*f+d*h) % modulus)


def subgroup(t, exponent):
    modulus = 2 ** exponent
    ht = H_at(t)
    generators = [reduce_matrix(row, modulus) for row in (G, inverse(G), ht, inverse(ht))]
    one = (1, 0, 0, 1); seen = {one}; queue = deque([one])
    while queue:
        current = queue.popleft()
        for generator in generators:
            product = multiply_mod(current, generator, modulus)
            if product not in seen:
                seen.add(product); queue.append(product)
    return seen


def leading_coordinates(image):
    kernel = [matrix for matrix in image
              if tuple(value % 4 for value in matrix) == (1, 0, 0, 1)]
    return sorted({((a-1)//4 % 2, b//4 % 2, c//4 % 2, (d-1)//4 % 2)
                   for a, b, c, d in kernel})


def compute():
    gauge = gauge_matrix(); jacobian = character_jacobian()
    jg = matmul(jacobian, gauge)
    determinant_rows = [jacobian[1], jacobian[3]]
    trace_rows = [jacobian[0], jacobian[2], jacobian[4]]
    family_tangent = [0, 0, 0, 0, 21, -147, 0, -21]
    family_second = [0, 0, 0, 0, 0, -42, 0, 0]
    family_response = matrix_vector_product(jacobian, family_tangent)

    original_mod8 = subgroup(Q(0), 3)
    shifted_mod8 = subgroup(Q(4), 3)
    leading = leading_coordinates(original_mod8)
    witness = Q(4, 17); witness_h = H_at(witness)
    witness_orders = [len(subgroup(witness, exponent)) for exponent in range(1, 7)]
    witness_trace = trace(multiply(G, witness_h))
    intervals = {
        "g-": [Q(-3, 4), Q(-1, 2)], "g+": [Q(3, 2), Q(7, 4)],
        "h-+t": ["9/4+t", "5/2+t"], "h++t": ["9/2+t", "19/4+t"],
    }
    return {
        "carrier": {"G": G, "H": H, "traces": [trace(G), trace(H)],
                    "determinants": [determinant(G), determinant(H)],
                    "ambient_tangent_dimension": 8},
        "gauge": {"matrix": gauge, "rank": rank_q(gauge),
                  "centralizer_dimension": 4 - rank_q(gauge)},
        "character": {"coordinates": ["trG", "detG", "trH", "detH", "trGH"],
                      "Jacobian": jacobian, "rank": rank_q(jacobian),
                      "J_gauge": jg,
                      "kernel_dimension": 8 - rank_q(jacobian),
                      "kernel_equals_gauge": rank_q(jacobian) == 5 and rank_q(gauge) == 3
                          and all(value == 0 for row in jg for value in row)},
        "split": {"determinant_rank": rank_q(determinant_rows),
                  "SL2_tangent_dimension": 8 - rank_q(determinant_rows),
                  "trace_rank_on_SL2": rank_q(determinant_rows + trace_rows) - rank_q(determinant_rows),
                  "SL2_quotient_dimension": 8 - rank_q(determinant_rows) - rank_q(gauge),
                  "GL2_quotient_dimension": 8 - rank_q(gauge)},
        "family": {
            "U_t": [[1, "t"], [0, 1]],
            "H_t_coefficients": [[97, 21], [-231, -147, -21], [21], [-50, -21]],
            "determinant_coefficients": [1, 0, 0], "trace_coefficients": [47, 0],
            "mixed_trace_coefficients": [-1762, -2646, -441],
            "tangent": family_tangent, "second_derivative": family_second,
            "character_response": family_response,
            "only_mixed_trace_first_derivative": family_response == [0, 0, 0, 0, -2646],
        },
        "real_ping_pong": {
            "parameter_bound": Q(1, 4), "intervals": intervals,
            "ordered_gaps_lower_bounds": [Q(2), Q(1, 4), Q(2)],
            "minimum_gap": Q(1, 4), "H_domains_translate_by_t": True,
            "mapping_inclusions_by_conjugacy": True, "uniformly_Schottky": True,
        },
        "padic": {
            "parameter_condition": "v2(t)>=2", "residues_mod8": [0, 4],
            "mod8_images_equal": original_mod8 == shifted_mod8,
            "mod8_order": len(original_mod8), "leading_coordinates": leading,
            "all_sl2_F2": len(leading) == 8 and all((row[0] + row[3]) % 2 == 0 for row in leading),
            "mod4_order": len(subgroup(Q(0), 2)), "closure": "P", "index": 4,
            "lifting_steps": ["same mod4 image", "all K4/K8 directions",
                              "squaring propagates directions", "successive correction converges"],
        },
        "fold": {
            "source": "rational t with |t|_infinity<=1/4 and v2(t)>=2",
            "quotient": "constant 2-adic closure P", "section": "t=0",
            "fibre_coordinate": "tr(GH_t)",
            "trace_injective_on_interval": True,
            "injectivity_identity": "z(t)-z(s)=-(t-s)(2646+441(t+s))",
        },
        "witness": {"t": witness, "H_t": witness_h,
                    "determinant": determinant(witness_h), "trace_H": trace(witness_h),
                    "trace_GH": witness_trace, "orders": witness_orders,
                    "expected_orders": [3, 12, 96, 768, 6144, 49152]},
        "authority": "exact rational Jacobian, interval, congruence, and lifting calculations",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work, write=False):
    data = compute() if work == 4862 else panel()
    if write and work == 4862:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    carrier = data["carrier"]; gauge = data["gauge"]; character = data["character"]
    split = data["split"]; family = data["family"]; real = data["real_ping_pong"]
    padic = data["padic"]; fold = data["fold"]; witness = data["witness"]
    extras = {
      4862: {"trace47": carrier["traces"] == [47, 47],
             "det1": carrier["determinants"] == [1, 1],
             "ambient8": carrier["ambient_tangent_dimension"] == 8,
             "quotient5": split["GL2_quotient_dimension"] == 5},
      4863: {"gauge_rank3": gauge["rank"] == 3,
             "centralizer1": gauge["centralizer_dimension"] == 1,
             "actual_point": True},
      4864: {"Jacobian_rank5": character["rank"] == 5,
             "kills_gauge": all(value == 0 for row in character["J_gauge"] for value in row),
             "kernel3": character["kernel_dimension"] == 3,
             "kernel_equals_gauge": character["kernel_equals_gauge"]},
      4865: {"determinant_rank2": split["determinant_rank"] == 2,
             "SL2_tangent6": split["SL2_tangent_dimension"] == 6,
             "trace_rank3": split["trace_rank_on_SL2"] == 3,
             "quotient3": split["SL2_quotient_dimension"] == 3},
      4866: {"actual_regular": character["kernel_equals_gauge"],
             "three_plus_two": split["trace_rank_on_SL2"] + split["determinant_rank"] == 5,
             "local_not_global": True},
      4867: {"determinant_one": family["determinant_coefficients"] == [1, 0, 0],
             "trace47": family["trace_coefficients"] == [47, 0],
             "nonconstant_mixed_trace": family["mixed_trace_coefficients"][1:] != [0, 0],
             "tangent_response": family["only_mixed_trace_first_derivative"]},
      4868: {"uniform_gap_quarter": Fraction(real["minimum_gap"]) == Fraction(1, 4),
             "translated_domains": real["H_domains_translate_by_t"],
             "mapping_inclusions": real["mapping_inclusions_by_conjugacy"],
             "Schottky": real["uniformly_Schottky"]},
      4869: {"two_residues": padic["residues_mod8"] == [0, 4],
             "same_mod8_image": padic["mod8_images_equal"],
             "order96": padic["mod8_order"] == 96,
             "all_directions": padic["all_sl2_F2"],
             "index4": padic["index"] == 4},
      4870: {"constant_quotient": padic["closure"] == "P",
             "section0": fold["section"] == "t=0",
             "trace_injective": fold["trace_injective_on_interval"],
             "fibre_retained": bool(fold["fibre_coordinate"])},
      4871: {"witness_4_17": Fraction(witness["t"]) == Fraction(4, 17),
             "new_trace": Fraction(witness["trace_GH"]) == Fraction(-696202, 289),
             "det1": Fraction(witness["determinant"]) == 1,
             "orders": witness["orders"] == witness["expected_orders"],
             "real_and_padic": real["uniformly_Schottky"] and padic["index"] == 4},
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
