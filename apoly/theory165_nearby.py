#!/usr/bin/env python3
"""Exact finite local model for the node xy=t and its vanishing cycle."""
from __future__ import annotations

from fractions import Fraction as Q

from adaptive_operator_chart import ChartCell, OperatorChart, SignedBoundary, matmul, rank_q


def matrices():
    interval_boundary=[[Q(-1)],[Q(1)]]          # e |-> b-a
    quotient_vertices=[[Q(1),Q(1)]]            # a,b |-> v
    circle_boundary=[[Q(0)]]                    # loop |-> 0
    special_boundary=[]                         # point
    specialization_0=[[Q(1)]]                  # generic vertex |-> node
    specialization_1=[[]]                       # generic loop |-> 0-dimensional target
    return {
      "interval_boundary":interval_boundary,"quotient_vertices":quotient_vertices,
      "circle_boundary":circle_boundary,"special_boundary":special_boundary,
      "specialization_0":specialization_0,"specialization_1":specialization_1,
    }


def matrix_vector(matrix,vector):
    return [sum(row[j]*vector[j] for j in range(len(vector))) for row in matrix]


def node_packet():
    m=matrices();difference=(Q(-1),Q(1))
    pushed=tuple(matrix_vector(m["quotient_vertices"],difference))
    interval_image=tuple(row[0] for row in m["interval_boundary"])
    return {
      "family":"xy=t in a sufficiently small local Milnor neighbourhood",
      "generic_fibre":{"homotopy":"C-star / annulus","reduced_homology":{"H0":0,"H1":1},"core":"circle"},
      "special_fibre":{"homotopy":"cross of two discs","reduced_homology":{"H0":0,"H1":0},"normalization_branches":["a","b"]},
      "normalization":{"branch_difference":difference,"interval_boundary":interval_image,
                       "difference_is_interval_boundary":difference==interval_image},
      "node_pushforward":{"matrix":m["quotient_vertices"],"image":pushed,"kills_difference":pushed==(Q(0),)},
      "relative_interval":{"H1":1,"generator":"[I,partial I]","connecting_image":difference},
      "quotient_circle":{"H1":1,"generator":"loop","I_mod_boundary_is_circle":True},
      "variation":{"matrix":[[Q(1)]],"rank":1,"loop_to_branch_difference":True,"isomorphism":True},
      "specialization":{"H1_generic":1,"H1_special":0,"kernel_rank":1,"vanishing_cycle_rank":1,
                        "H0_map_rank":rank_q(m["specialization_0"])},
      "monodromy":{"on_local_H1":[[Q(1)]],"identity":True,"log_N":[[Q(0)]],"global_Dehn_twist_claimed":False},
      "orientation":{"branch_swap_on_difference":-1,"branch_swap_on_loop":-1,"equivariant":True},
      "Gersten":{"divisor":"[a]-[b] up to chosen orientation","degree":0,
                 "identified_with_relative_boundary":True,"regulator_constructed":False},
      "derived_scope":{"nearby_sheaf_functor_constructed":False,"mixed_Hodge_structure_constructed":False,
                       "global_semistable_family_constructed":False},
    }


def interval_chart():
    cells=(
      ChartCell("a",0,address="normalization-branch-a",features=("normalization-branch",)),
      ChartCell("b",0,address="normalization-branch-b",features=("normalization-branch",)),
      ChartCell("e",1,structural_incidence=("a","b"),
        boundary=SignedBoundary.make({"a":-1,"b":1},verified=True,authority="oriented-normalization-interval"),
        address="branch-connector",features=("relative-interval",)),
    )
    return OperatorChart("normalization-interval",cells,"oriented branch connector",(("authority","exact-cellular"),))


def circle_chart():
    cells=(
      ChartCell("v",0,address="node",features=("identified-endpoint",)),
      ChartCell("loop",1,structural_incidence=(),
        boundary=SignedBoundary.make({},verified=True,authority="endpoint-quotient-circle"),
        address="vanishing-loop",features=("nearby-circle",)),
    )
    return OperatorChart("nodal-quotient-circle",cells,"I/partial I finite circle model",(("authority","exact-cellular"),))


def specialization_cone_chart():
    """Cone(generic circle -> special point); vanishing class is shifted."""
    cells=(
      ChartCell("special-node",0,address="special-fibre",features=("special-node",)),
      ChartCell("shifted-generic-vertex",1,structural_incidence=("special-node",),
        boundary=SignedBoundary.make({"special-node":1},verified=True,authority="specialization-cone"),
        address="specialization",features=("shifted-nearby-vertex",)),
      ChartCell("shifted-generic-loop",2,structural_incidence=(),
        boundary=SignedBoundary.make({},verified=True,authority="specialization-cone"),
        address="vanishing-cycle",features=("shifted-vanishing-loop",)),
    )
    return OperatorChart("node-specialization-cone",cells,"Cone(C(S1)->C(point))",(("authority","exact-local-topological-model"),))


def full_panel():
    packet=node_packet();charts=(interval_chart(),circle_chart(),specialization_cone_chart())
    packet["operator_charts"]={c.name:{"cells":len(c.cells),"boundary_square_failures":c.boundary_square_failures(),"authority":c.operator_authority()} for c in charts}
    packet["metric"]={"core_radius":"sqrt(abs(t))","induced_circle_length_scale":"sqrt(2 abs(t))","collapses_at_zero":True,"used_as_topological_proof":False}
    return packet


__all__=["matrices","node_packet","interval_chart","circle_chart","specialization_cone_chart","full_panel"]
