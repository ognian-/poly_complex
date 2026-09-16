#!/usr/bin/env python3
"""Three-chart rational-rank Cech complex and curvature transport."""
from __future__ import annotations

from fractions import Fraction as Q
from math import lcm

from adaptive_operator_chart import ChartCell, OperatorChart, SignedBoundary, matmul, rank_q
from theory163_common import rank_mod


POINTS=(Q(1),Q(2),Q(3),Q(4))
CHARTS=("x","y","z")
PAIRS=((0,1,"xy"),(0,2,"xz"),(1,2,"yz"))


def coordinate(chart: int, t: Q) -> Q:
    if chart==0:return t
    if chart==1:return t/(t+1)
    if chart==2:return 1/t
    raise ValueError(chart)


def evaluation(chart: int, degree: int):
    return [[coordinate(chart,t)**k for k in range(degree+1)] for t in POINTS]


def delta0(degree: int):
    """C^0(local bounded polynomials) -> C^1(full pair values)."""
    evals=[evaluation(i,degree) for i in range(3)]
    width=degree+1
    rows=[]
    for left,right,_name in PAIRS:
        for point in range(len(POINTS)):
            row=[Q(0)]*(3*width)
            for power in range(width):
                row[left*width+power]-=evals[left][point][power]
                row[right*width+power]+=evals[right][point][power]
            rows.append(row)
    return rows


def delta1():
    """C^1 -> C^2 on the triple overlap, ordered x<y<z."""
    rows=[]
    size=len(POINTS)
    for point in range(size):
        row=[Q(0)]*(3*size)
        row[point]=1             # xy
        row[size+point]=-1       # xz
        row[2*size+point]=1      # yz
        rows.append(row)
    return rows


def zero_matrix(matrix) -> bool:
    return not any(x for row in matrix for x in row)


def chart_packet(degree: int):
    d0=delta0(degree);d1=delta1()
    r0=rank_q(d0);r1=rank_q(d1)
    c0=3*(degree+1);c1=3*len(POINTS);c2=len(POINTS)
    return {
      "degree_budget":degree,"dimensions":{"C0":c0,"C1":c1,"C2":c2},
      "ranks":{"delta0":r0,"delta1":r1},
      "cohomology":{"H0":c0-r0,"H1":c1-r1-r0,"H2":c2-r1},
      "square_zero":zero_matrix(matmul(d1,d0)),
    }


def transition_packet():
    rows=[]
    for x in POINTS:
        y=x/(x+1);z=1/x
        dy=1/(x+1)**2;d2y=-2/(x+1)**3
        dzdx=-1/x**2;d2zdx=2/x**3
        dzdy=-1/y**2;d2zdy=2/y**3
        chain_first=dzdy*dy
        chain_second=d2zdy*dy**2+dzdy*d2y
        rows.append({"x":x,"y":y,"z":z,
          "z_from_y":(1-y)/y,"first_direct":dzdx,"first_chain":chain_first,
          "second_direct":d2zdx,"second_chain":chain_second})
    return {
      "rows":rows,
      "coordinate_cocycle":all(r["z"]==r["z_from_y"] for r in rows),
      "Jacobian_cocycle":all(r["first_direct"]==r["first_chain"] for r in rows),
      "Hessian_cocycle":all(r["second_direct"]==r["second_chain"] for r in rows),
      "maps":{"y(x)":"x/(x+1)","z(x)":"1/x","z(y)":"(1-y)/y"},
    }


def curvature_packet():
    def weights(values):return tuple(values[i+1]**2-values[i]**2 for i in range(len(values)-1))
    x=POINTS;y=tuple(coordinate(1,t) for t in POINTS);z=tuple(coordinate(2,t) for t in POINTS)
    intrinsic=weights(x)
    pull_y=tuple((u/(1-u))**2 for u in y)
    pull_z=tuple((1/u)**2 for u in z)
    naive_y=weights(y);naive_z=weights(z)
    return {
      "x_square_weights":intrinsic,
      "pulled_y_weights":tuple(pull_y[i+1]-pull_y[i] for i in range(3)),
      "pulled_z_weights":tuple(pull_z[i+1]-pull_z[i] for i in range(3)),
      "naive_y_square_weights":naive_y,"naive_z_square_weights":naive_z,
      "pullback_covariant":intrinsic==tuple(pull_y[i+1]-pull_y[i] for i in range(3))==tuple(pull_z[i+1]-pull_z[i] for i in range(3)),
      "same_formula_not_covariant":intrinsic!=naive_y and intrinsic!=naive_z,
      "x_weight_first_differences":tuple(intrinsic[i+1]-intrinsic[i] for i in range(2)),
    }


def coefficient_packet(degree: int):
    matrix=delta0(degree);denominator=1
    for row in matrix:
        for value in row:denominator=lcm(denominator,value.denominator)
    integral=[[int(value*denominator) for value in row] for row in matrix]
    good={p:rank_mod(integral,p) for p in (7,11,13)}
    return {
      "degree":degree,"common_denominator":denominator,"rational_rank":rank_q(matrix),
      "good_prime_ranks":good,"excluded_primes":tuple(p for p in (2,3,5) if denominator%p==0),
      "all_good_preserve_rank":all(v==rank_q(matrix) for v in good.values()),
    }


def cech_operator_chart(degree: int) -> OperatorChart:
    d0=delta0(degree);d1=delta1();cells=[];size=len(POINTS)
    triple_ids=tuple(f"triple:p{i}" for i in range(size))
    cells.extend(ChartCell(x,0,address="xyz-triple",features=("triple-overlap",)) for x in triple_ids)
    pair_ids=[]
    for pair_index,(_a,_b,name) in enumerate(PAIRS):
        ids=[]
        for point in range(size):
            identifier=f"pair:{name}:p{point}";ids.append(identifier)
            coeff={triple_ids[i]:d1[i][pair_index*size+point] for i in range(size) if d1[i][pair_index*size+point]}
            cells.append(ChartCell(identifier,1,structural_incidence=tuple(coeff),
              boundary=SignedBoundary.make(coeff,verified=True,authority="three-chart-Cech-delta1"),
              address=f"{name}-overlap",features=("pair-overlap",)))
        pair_ids.extend(ids)
    width=degree+1
    for chart in range(3):
        for power in range(width):
            column=chart*width+power;identifier=f"local:{CHARTS[chart]}:power{power}"
            coeff={pair_ids[i]:d0[i][column] for i in range(len(pair_ids)) if d0[i][column]}
            cells.append(ChartCell(identifier,2,structural_incidence=tuple(coeff),
              boundary=SignedBoundary.make(coeff,verified=True,authority="three-chart-Cech-delta0"),
              address=f"chart-{CHARTS[chart]}",gradings=(("polynomial-degree",power),),
              features=("bounded-local-observer",)))
    return OperatorChart(f"three-chart-degree-{degree}",tuple(cells),
      "dual chain model of bounded three-chart Cech cochains",
      (("authority","exact-rational-finite-chart"),("degree-budget",str(degree))))


def full_panel():
    packets=tuple(chart_packet(d) for d in (0,1,2,3))
    charts={d:cech_operator_chart(d) for d in (1,2)}
    return {
      "points":POINTS,"coordinates":{"x":"t","y":"t/(t+1)","z":"1/t"},
      "packets":packets,"transitions":transition_packet(),"curvature":curvature_packet(),
      "coefficients":tuple(coefficient_packet(d) for d in (1,2)),
      "operator_charts":{str(d):{"cells":len(chart.cells),"boundary_square_failures":chart.boundary_square_failures(),"authority":chart.operator_authority()} for d,chart in charts.items()},
    }


__all__=["POINTS","coordinate","evaluation","delta0","delta1","chart_packet",
         "transition_packet","curvature_packet","coefficient_packet","cech_operator_chart","full_panel"]
