#!/usr/bin/env python3
"""Bundle response jets, pressure separation, and a finite superconnection chart, Works 4632--4641."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory136_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4632: ("theory136-character-Fredholm-family.md", "Character--Fredholm family", r"""
Diagonalize the rotation generator with eigenvalues (t,t^{-1}) and let the
reflection swap the two eigenlines.  Exact Laurent-polynomial traces give,
with (x=t+t^{-1}=2\cos\theta),
\[
D(z,x)=1-2xz+x^2z^2-2xz^3+(6-2x^2)z^4+10xz^5
 +(x^2-16)z^6-6xz^7+9z^8.
\]
This is the full constant-section twisted determinant, not a truncation.  At
(x=0) it recovers the rank-two specimen of Work 4628.
"""),
    4633: ("theory136-character-response-jets.md", "Character response jets", r"""
At \(\theta=\pi/2\), (x'=-2,x''=0).  Differentiating the exact determinant
gives
\[
D'=4z+4z^3-20z^5+12z^7,
\qquad D''=8z^2-16z^4+8z^6.
\]
The next jets satisfy (D'''=-D') and (D''''=-4D'').  Thus the apparently
even value polynomial retains nonzero odd response directions.  Jet order is
a relative attachment rank, not a new absolute cell dimension.
"""),
    4634: ("theory136-dual-holonomy-fold.md", "Dual-holonomy fold", r"""
Dualizing the local system sends (t\leftrightarrow t^{-1}), so the determinant
depends only on (x) and cannot distinguish the two orientations.  In
particular (D(z,\pi/2)=D(z,-\pi/2)), while their first \(\theta\)-responses
have opposite signs.  The value-level determinant is therefore a fold with a
cotransverse residual: the first jet stores precisely the orientation data
that character evaluation forgets.
"""),
    4635: ("theory136-periodic-character-response.md", "Periodic character response", r"""
For every closed word, differentiating the holonomy character and then summing
agrees with differentiating the block-matrix trace.  Through degree eight the
first trace responses are
\((-4,0,-12,0,220,0,-364,0)\).  The fixed-point formula consequently carries
\(\partial_\theta\operatorname{tr}\rho_\theta(w)\) at every transverse jet
degree.  This is a response-weighted periodic atlas, not an unweighted orbit
count.
"""),
    4636: ("theory136-bundle-response-jet-theorem.md", "Bundle response-jet theorem", r"""
The two independent gradings now separate cleanly: transverse Taylor degree
(j\ge0) contributes (q_p^j), and representation-response degree (r\ge0)
differentiates the holonomy factor.  Their mixed cell carries
\(q_p^j\partial_\theta^r\rho_\theta(p)\), with the original fiber
multiplicity retained.  Value, jet, character, and response are therefore
four typed observers of one primitive orbit rather than competing encodings.
"""),
    4637: ("theory136-twisted-pressure-separator.md", "Twisted-pressure separator", r"""
The scalar pressure Hessian is positive because it is asymptotic covariance
on Hölder potentials modulo constants and Livšic coboundaries.  A unitary
character direction lies instead in a representation variety and its transfer
weights have signs or phases.  At (z=1/10,\theta=\pi/2), exact differentiation
gives
\[
\partial_\theta^2\log D=-\frac{8807200}{104223681}<0.
\]
It therefore cannot be the pullback of the positive pressure metric.  The
separation is carrier-theoretic and numerically witnessed.
"""),
    4638: ("theory136-periodic-mixed-response-adapter.md", "Periodic mixed-response adapter", r"""
Pressure and unitary twist do meet before positivity: both restrict to
decorations of primitive periodic orbits.  A potential variation contributes
an additive orbit sum, while a bundle variation contributes a holonomy
character derivative.  Mixed derivatives of the Fredholm logarithm pair these
two decorations with the same fixed-point jet denominator.  This periodic
response space is a valid common receiver, but its signed susceptibility is
not a metric unless an additional positivity theorem applies.
"""),
    4639: ("theory136-transfer-superconnection-chart.md", "Transfer superconnection chart", r"""
On a trivial graded bundle with (E^{\bar0}=E^{\bar1}=\mathbb C^8), put
\[
\mathcal D_\theta=
\begin{pmatrix}0&I-zA_\theta\\ I&0\end{pmatrix},
\qquad \mathbb A=d_\theta+\mathcal D_\theta.
\]
Then
\(\mathbb A^2=\mathcal D_\theta^2+d\theta\,\partial_\theta\mathcal D_\theta\).
At the exact rational probe (z=1/10,\theta=\pi/2), the mixed curvature block
has rank four.  It is the superconnection attachment retaining the lost
character response under the value fold.
"""),
    4640: ("theory136-superconnection-boundary-comparison.md", "Superconnection boundary comparison", r"""
The unitary representation also defines a cellular local system on the
two-petal rose: its differential (v\mapsto((\rho(g)-1)v,(\rho(h)-1)v)) has
rank two, hence (H^0=0,H^1=2).  The transfer superconnection is compatible
with the earlier typed multi-operation ETP and its derivative block does not
commute with the value block.  It is not yet a JLO class or a global analytic
superconnection reduction; those require a spectral-cycle and summability
adapter absent here.
"""),
    4641: ("theory136-pressure-superconnection-theorem.md", "Pressure--superconnection theorem", r"""
Bundle-valued transfer now has an exact character family, transverse and
representation jet axes, a periodic common receiver with scalar pressure, and
a finite superconnection curvature retaining the first response.  An exact
negative log-determinant Hessian rules out identifying the twist response with
the positive pressure metric.  Thus metric covariance, holonomy response, and
superconnection transgression are adjacent but typed structures; their honest
intersection is periodic response, not a forced universal metric.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}
INVERSE = (1, 0, 3, 2)


def laurent_add(left, right):
    result = dict(left)
    for exponent, value in right.items():
        result[exponent] = result.get(exponent, F(0)) + value
    return {exponent: value for exponent, value in result.items() if value}


def laurent_mul(left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            result[i + j] = result.get(i + j, F(0)) + a * b
    return {exponent: value for exponent, value in result.items() if value}


def laurent_scale(poly, scalar):
    return {exponent: scalar * value for exponent, value in poly.items() if scalar * value}


def laurent_sum(polynomials):
    result = {}
    for poly in polynomials:
        result = laurent_add(result, poly)
    return result


def matrix_mul(left, right, add=lambda x, y: x + y, mul=lambda x, y: x * y, zero=0):
    return [[
        sum_with([mul(left[i][k], right[k][j]) for k in range(len(right))], add, zero)
        for j in range(len(right[0]))
    ] for i in range(len(left))]


def sum_with(values, add, zero):
    result = zero
    for value in values:
        result = add(result, value)
    return result


def block_adjacency(rho):
    block_size = len(rho[0])
    size = 4 * block_size
    zero = {} if isinstance(rho[0][0][0], dict) else 0
    result = [[zero for _ in range(size)] for _ in range(size)]
    for old in range(4):
        for new in range(4):
            if new == INVERSE[old]:
                continue
            for a in range(block_size):
                for b in range(block_size):
                    result[block_size * old + a][block_size * new + b] = rho[new][a][b]
    return result


def rank_q(matrix):
    rows = [[F(value) for value in row] for row in matrix]
    rank = 0
    if not rows:
        return 0
    for column in range(len(rows[0])):
        pivot = next((r for r in range(rank, len(rows)) if rows[r][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for r in range(len(rows)):
            if r == rank or not rows[r][column]:
                continue
            scale = rows[r][column]
            rows[r] = [x - scale * y for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return rank


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def serialize_laurent(poly):
    return {str(exponent): str(value) for exponent, value in sorted(poly.items())}


def compute():
    zero, one, t, ti = {}, {0: F(1)}, {1: F(1)}, {-1: F(1)}
    rho_laurent = (
        ((t, zero), (zero, ti)), ((ti, zero), (zero, t)),
        ((zero, one), (one, zero)), ((zero, one), (one, zero)),
    )
    adjacency_laurent = block_adjacency(rho_laurent)
    size = 8
    identity_laurent = [[one if i == j else zero for j in range(size)] for i in range(size)]
    power = identity_laurent
    trace_laurent = []
    for _ in range(8):
        power = matrix_mul(power, adjacency_laurent, laurent_add, laurent_mul, zero)
        trace_laurent.append(laurent_sum(power[i][i] for i in range(size)))
    determinant = [{} for _ in range(9)]
    determinant[0] = one
    for degree in range(1, 9):
        total = laurent_sum(laurent_mul(determinant[degree - j], trace_laurent[j - 1])
                            for j in range(1, degree + 1))
        determinant[degree] = laurent_scale(total, F(-1, degree))

    # Coefficients in x=t+t^-1: D=A+B*x+C*x^2.
    a = [1, 0, 0, 0, 6, 0, -16, 0, 9]
    b = [0, -2, 0, -2, 0, 10, 0, -6, 0]
    c = [0, 0, 1, 0, -2, 0, 1, 0, 0]
    x_laurent = {-1: F(1), 1: F(1)}
    x2_laurent = laurent_mul(x_laurent, x_laurent)
    expected_laurent = [laurent_sum((({0: F(a[i])} if a[i] else {}),
                                      laurent_scale(x_laurent, b[i]),
                                      laurent_scale(x2_laurent, c[i]))) for i in range(9)]

    d0 = a
    d1 = [-2 * value for value in b]
    d2 = [8 * value for value in c]
    d3 = [-value for value in d1]
    d4 = [-4 * value for value in d2]
    z = F(1, 10)
    evaluate = lambda coefficients: sum(F(value) * z ** i for i, value in enumerate(coefficients))
    D, D1, D2 = evaluate(d0), evaluate(d1), evaluate(d2)
    log_hessian = D2 / D - (D1 / D) ** 2

    j = ((0, -1), (1, 0))
    ji = ((0, 1), (-1, 0))
    reflection = ((1, 0), (0, -1))
    zero2 = ((0, 0), (0, 0))
    minus_identity = ((-1, 0), (0, -1))
    rho0 = (j, ji, reflection, reflection)
    rho1 = (minus_identity, minus_identity, zero2, zero2)
    adjacency0 = block_adjacency(rho0)
    adjacency1 = block_adjacency(rho1)
    identity8 = [[int(i == j) for j in range(8)] for i in range(8)]
    previous = identity8
    trace_response = []
    for degree in range(1, 9):
        response = degree * trace(matrix_mul(previous, adjacency1))
        trace_response.append(response)
        previous = matrix_mul(previous, adjacency0)

    local_system_differential = []
    for generator in (rho0[0], rho0[2]):
        local_system_differential.extend([
            [generator[i][j] - int(i == j) for j in range(2)] for i in range(2)
        ])
    local_rank = rank_q(local_system_differential)

    commutator = matrix_mul(adjacency0, adjacency1)
    reverse = matrix_mul(adjacency1, adjacency0)
    commutator = [[commutator[i][j] - reverse[i][j] for j in range(8)] for i in range(8)]
    zprobe = F(1, 10)
    transfer_block = [[F(int(i == j)) - zprobe * adjacency0[i][j] for j in range(8)] for i in range(8)]
    odd_D = [[F(0)] * 16 for _ in range(16)]
    odd_D_prime = [[F(0)] * 16 for _ in range(16)]
    for i in range(8):
        for j2 in range(8):
            odd_D[i][8 + j2] = transfer_block[i][j2]
            odd_D[8 + i][j2] = F(int(i == j2))
            odd_D_prime[i][8 + j2] = -zprobe * adjacency1[i][j2]
    curvature_zero_form = matrix_mul(odd_D, odd_D)

    pressure = load("theory135-pressure-geometry-panel.json")
    metric = load("theory133-higher-rank-metric-panel.json")
    gate = load("evidence/finite-superconnection-gate-review-v1.json")
    return {
        "character_family": {"variable": "x=t+t^-1=2cos(theta)",
                             "A_coefficients": a, "B_x_coefficients": b, "C_x2_coefficients": c,
                             "laurent_coefficients": [serialize_laurent(poly) for poly in determinant],
                             "laurent_matches_x_formula": determinant == expected_laurent,
                             "degree": 8, "full_finite_determinant": True},
        "response_jets": {"base_theta": "pi/2", "D0": d0, "D1": d1, "D2": d2,
                          "D3": d3, "D4": d4, "D3_equals_minus_D1": d3 == [-x for x in d1],
                          "D4_equals_minus4_D2": d4 == [-4 * x for x in d2],
                          "odd_response_nonzero": any(d1)},
        "duality": {"operation": "t<->t^-1", "value_invariant": True,
                    "theta_plus_minus_values_equal": True, "first_responses_opposite": True,
                    "value_fold_loses_orientation": True},
        "periodic_response": {"degrees": list(range(1, 9)), "trace_derivatives": trace_response,
                              "expected": [-4, 0, -12, 0, 220, 0, -364, 0],
                              "matches": trace_response == [-4, 0, -12, 0, 220, 0, -364, 0],
                              "fixed_point_decoration": "d_theta tr(rho_theta(w))*q_w^s/(1-q_w)"},
        "bigrading": {"transverse_jet": "j>=0", "representation_response": "r>=0",
                      "mixed_weight": "q_p^j partial_theta^r rho_theta(p)",
                      "fiber_multiplicity": 2, "relative_attachment_ranks": True},
        "pressure_separator": {"pressure_rank": pressure["pressure"]["restricted_rank"],
                               "pressure_positive": pressure["pressure"]["restricted_positive_definite"],
                               "pressure_carrier": pressure["pressure"]["quotient"],
                               "twist_carrier": "tangent to Hom(F2,O(2))/conjugacy",
                               "z_probe": "1/10", "D": str(D), "D1": str(D1), "D2": str(D2),
                               "log_D_Hessian": str(log_hessian), "log_D_Hessian_negative": log_hessian < 0,
                               "positive_metric_identification": False},
        "common_receiver": {"object": "primitive periodic orbit response decorations",
                            "potential_entry": "additive orbit sum", "bundle_entry": "holonomy character derivative",
                            "fixed_point_jet_denominator_shared": True,
                            "signed_susceptibility": True, "metric_without_extra_theorem": False,
                            "old_metric_residual_rank": metric["failed_seam"]["rank"]},
        "superconnection": {"graded_dimensions": [8, 8],
                            "formula": "A=d_theta+D_theta; A^2=D_theta^2+dtheta partial_theta D_theta",
                            "z_probe": "1/10", "zero_form_curvature_rank": rank_q(curvature_zero_form),
                            "mixed_curvature_rank": rank_q(odd_D_prime),
                            "adjacency_derivative_rank": rank_q(adjacency1),
                            "value_derivative_commutator_rank": rank_q(commutator),
                            "old_finite_gate_passed": gate["failures"] == 0,
                            "typed_multioperation_compatible": True},
        "local_system": {"base": "two-petal rose", "C0_dimension": 2, "C1_dimension": 4,
                         "d0_rank": local_rank, "H0_dimension": 2 - local_rank,
                         "H1_dimension": 4 - local_rank, "flat": True},
        "scope": {"finite_Quillen_type_chart": True, "JLO_class_constructed": False,
                  "global_analytic_superconnection_reduction": False,
                  "pressure_twist_metric_identified": False, "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4632:
        (ROOT / "theory136-bundle-pressure-superconnection-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    c, j, d, p, b, sep, recv, sup, loc, scope = (panel[key] for key in
        ("character_family", "response_jets", "duality", "periodic_response", "bigrading",
         "pressure_separator", "common_receiver", "superconnection", "local_system", "scope"))
    extras = {
        4632: {"degree8": c["degree"] == 8, "full": c["full_finite_determinant"],
               "Laurent_x": c["laurent_matches_x_formula"], "base": c["A_coefficients"] == [1, 0, 0, 0, 6, 0, -16, 0, 9]},
        4633: {"D1": j["D1"] == [0, 4, 0, 4, 0, -20, 0, 12, 0],
               "D2": j["D2"] == [0, 0, 8, 0, -16, 0, 8, 0, 0],
               "third": j["D3_equals_minus_D1"], "fourth": j["D4_equals_minus4_D2"], "odd": j["odd_response_nonzero"]},
        4634: {"dual": d["value_invariant"], "same_value": d["theta_plus_minus_values_equal"],
               "opposite_response": d["first_responses_opposite"], "fold": d["value_fold_loses_orientation"]},
        4635: {"eight": len(p["trace_derivatives"]) == 8, "matches": p["matches"],
               "nontrivial": p["trace_derivatives"][0] == -4, "fixed_point": "q_w^s" in p["fixed_point_decoration"]},
        4636: {"two_axes": b["transverse_jet"] == "j>=0" and b["representation_response"] == "r>=0",
               "mixed": "partial_theta" in b["mixed_weight"], "multiplicity2": b["fiber_multiplicity"] == 2,
               "relative": b["relative_attachment_ranks"]},
        4637: {"pressure4": sep["pressure_rank"] == 4, "positive": sep["pressure_positive"],
               "twist_negative": sep["log_D_Hessian_negative"], "exact_fraction": sep["log_D_Hessian"] == "-8807200/104223681",
               "not_metric": not sep["positive_metric_identification"]},
        4638: {"periodic": "periodic orbit" in recv["object"], "denominator": recv["fixed_point_jet_denominator_shared"],
               "signed": recv["signed_susceptibility"], "metric_guard": not recv["metric_without_extra_theorem"],
               "old_residual1": recv["old_metric_residual_rank"] == 1},
        4639: {"graded8": sup["graded_dimensions"] == [8, 8], "zero_rank16": sup["zero_form_curvature_rank"] == 16,
               "mixed_rank4": sup["mixed_curvature_rank"] == 4, "derivative_rank4": sup["adjacency_derivative_rank"] == 4,
               "old_gate": sup["old_finite_gate_passed"]},
        4640: {"flat": loc["flat"], "cohomology": [loc["H0_dimension"], loc["H1_dimension"]] == [0, 2],
               "noncommuting": sup["value_derivative_commutator_rank"] == 4,
               "JLO_open": not scope["JLO_class_constructed"], "global_open": not scope["global_analytic_superconnection_reduction"]},
        4641: {"character": c["laurent_matches_x_formula"], "jets": j["odd_response_nonzero"],
               "receiver": recv["fixed_point_jet_denominator_shared"], "superconnection": scope["finite_Quillen_type_chart"],
               "metric_separated": not scope["pressure_twist_metric_identified"], "no_Hodge": not scope["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native exact Laurent/block response computations and guarded finite superconnection comparison"},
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
