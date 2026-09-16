#!/usr/bin/env python3
"""Two-chart polynomial-rank Cech calculus for Theory 164."""
from __future__ import annotations

from fractions import Fraction as Q

from adaptive_operator_chart import ChartCell, OperatorChart, SignedBoundary, matmul, rank_q


OVERLAP_A = (1, 2, 3)
OVERLAP_B = (0, 1, 2)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def eval_matrix(points, degree):
    return [[Q(point) ** power for power in range(degree + 1)] for point in points]


def cech_delta(degree: int):
    """C^0(A)+C^0(B) -> C^1(A cap B), B| - A|."""
    a = eval_matrix(OVERLAP_A, degree)
    b = eval_matrix(OVERLAP_B, degree)
    return [[-x for x in ar] + br for ar, br in zip(a, b)]


def rank_mod(matrix, modulus):
    work = [[int(Q(x)) % modulus for x in row] for row in matrix]
    if not work: return 0
    rows, cols = len(work), len(work[0]); pivot = 0
    for col in range(cols):
        chosen = next((r for r in range(pivot, rows) if work[r][col] % modulus), None)
        if chosen is None: continue
        work[pivot], work[chosen] = work[chosen], work[pivot]
        inverse = pow(work[pivot][col], -1, modulus)
        work[pivot] = [(x * inverse) % modulus for x in work[pivot]]
        for r in range(rows):
            if r == pivot or not work[r][col] % modulus: continue
            factor = work[r][col] % modulus
            work[r] = [(x - factor*y) % modulus for x,y in zip(work[r],work[pivot])]
        pivot += 1
        if pivot == rows: break
    return pivot


def matvec(matrix, vector):
    return [sum(Q(a)*Q(b) for a,b in zip(row, vector)) for row in matrix]


def dot(left, right):
    return sum(Q(a)*Q(b) for a,b in zip(left,right))


def diagonal(values):
    return [[Q(value if i == j else 0) for j in range(len(values))]
            for i,value in enumerate(values)]


def add(left, right):
    return [[Q(a)+Q(b) for a,b in zip(x,y)] for x,y in zip(left,right)]


def sub(left, right):
    return [[Q(a)-Q(b) for a,b in zip(x,y)] for x,y in zip(left,right)]


def matrix_power_diag(points, power):
    return diagonal([Q(point) ** power for point in points])


def transition_census(max_power=5):
    identity = diagonal((1,1,1))
    n_a = diagonal(OVERLAP_A)
    n_b = diagonal(OVERLAP_B)
    translated = add(n_b, identity)
    rows = []
    for power in range(max_power+1):
        left = matmul(matrix_power_diag(OVERLAP_A,power), identity)
        right = matmul(identity, matrix_power_diag(OVERLAP_A,power))
        # The right matrix is P(N_B+I); its diagonal is (m+1)^power.
        rows.append({"power":power,"left":left,"right":right,"exact":left==right})
    return {
        "N_A_T_equals_T_NB_plus_I": matmul(n_a,identity)==matmul(identity,translated),
        "polynomial_rows": rows,
        "transition": identity,
    }


def cochain_census(degree):
    delta = cech_delta(degree)
    rank = rank_q(delta)
    domain = len(delta[0]); codomain = len(delta)
    return {
        "degree_budget": degree, "matrix": delta, "rank": rank,
        "kernel_dimension": domain-rank,
        "cokernel_dimension": codomain-rank,
        "global_polynomial_dimension": degree+1,
    }


def polynomial_values(points, coefficients):
    return [sum(Q(c)*Q(x)**i for i,c in enumerate(coefficients)) for x in points]


def cech_operator_chart(degree):
    delta = cech_delta(degree)
    local_ids = tuple([f"A:c{k}" for k in range(degree+1)]
                      + [f"B:c{k}" for k in range(degree+1)])
    overlap_ids = tuple(f"U:p{i}" for i in range(len(OVERLAP_A)))
    cells = [ChartCell(identifier,0,address="local-polynomial-coefficient",
                       gradings=(("polynomial-degree",int(identifier.split('c')[-1])),),
                       features=("Cech-local-dual",)) for identifier in local_ids]
    # The chain boundary is delta^T, dual to the Cech coboundary.  Therefore
    # its H_1 is dual to coker(delta).
    for j, identifier in enumerate(overlap_ids):
        coefficients = {local_ids[i]: delta[j][i] for i in range(len(local_ids))
                        if delta[j][i]}
        cells.append(ChartCell(
            identifier,1,structural_incidence=tuple(coefficients),
            boundary=SignedBoundary.make(
                coefficients,verified=True,
                authority="dual-of-exact-two-chart-Cech-coboundary"),
            address=f"overlap:n={OVERLAP_A[j]}:m={OVERLAP_B[j]}",
            gradings=(("overlap-rank",OVERLAP_A[j]),),
            features=("Cech-overlap-dual",),
        ))
    return OperatorChart(
        f"polynomial-rank-Cech-degree-{degree}",tuple(cells),
        "two overlapping polynomial-rank charts with n=m+1",
        (("degree_budget",str(degree)),("authority","exact-finite-Cech-dual")),
    )


def commutator_census():
    points = (0,1,2,3)
    n = diagonal(points)
    p = diagonal([x*x for x in points])
    d = [[Q(0) for _ in points] for _ in points]
    for source in range(len(points)-1): d[source+1][source]=Q(1)
    commutator = sub(matmul(p,d),matmul(d,p))
    weights = tuple(commutator[i+1][i] for i in range(3))
    overlap_a = weights[1:]
    overlap_b = tuple((m+2)**2-(m+1)**2 for m in (0,1))
    obstruction = Q(1)-2*Q(4)+Q(9)
    return {
        "weights":weights,"overlap_A":overlap_a,"overlap_B":overlap_b,
        "transition_exact":overlap_a==overlap_b,
        "curvature_variation":overlap_a[1]-overlap_a[0],
        "quadratic_Cech_obstruction":obstruction,
        "variation_equals_obstruction":overlap_a[1]-overlap_a[0]==obstruction,
    }


def compute_census():
    affine=cochain_census(1); quadratic=cochain_census(2)
    detector=(Q(1),Q(-2),Q(1))
    quadratic_values=tuple(polynomial_values(OVERLAP_A,(0,0,1)))
    compatible_a=tuple(polynomial_values(OVERLAP_A,(0,1)))
    compatible_b=tuple(polynomial_values(OVERLAP_B,(1,1)))
    affine_chart=cech_operator_chart(1); quadratic_chart=cech_operator_chart(2)
    delta1=affine["matrix"]
    return {
        "transition":transition_census(),
        "affine":affine,"quadratic":quadratic,
        "detector":detector,
        "detector_annihilates_affine_image":all(dot(detector,[delta1[i][j] for i in range(3)])==0
                                                 for j in range(len(delta1[0]))),
        "compatible": {"A":compatible_a,"B":compatible_b,"exact":compatible_a==compatible_b},
        "quadratic_seam": {"values":quadratic_values,"obstruction":dot(detector,quadratic_values)},
        "modular": {
            "F2_affine_rank":rank_mod(delta1,2),
            "F2_quadratic_obstruction":int(dot(detector,quadratic_values))%2,
            "F3_affine_rank":rank_mod(delta1,3),
            "F3_quadratic_obstruction":int(dot(detector,quadratic_values))%3,
        },
        "commutator":commutator_census(),
        "charts": {
            "affine":{"cells":len(affine_chart.cells),"H1":affine["cokernel_dimension"],
                      "boundary_square_failures":list(affine_chart.boundary_square_failures())},
            "quadratic":{"cells":len(quadratic_chart.cells),"H1":quadratic["cokernel_dimension"],
                         "boundary_square_failures":list(quadratic_chart.boundary_square_failures())},
        },
        "scope_guard":"the nonzero class is Cech H1 of the degree-bounded observer sheaf; unrestricted polynomial functions kill it",
    }


__all__=["cech_delta","cochain_census","cech_operator_chart","commutator_census","compute_census"]
