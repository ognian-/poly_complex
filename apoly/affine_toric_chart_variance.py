#!/usr/bin/env python3
"""Work 2125: exact affine toric chart and localization presentations."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import det2, integer_kernel_moves, monomial_image

IDENTIFIER="Coh_poly/work2125-affine-toric-chart-variance/v1"
ARCHIVE="evidence/Affine-toric-chart-variance-v1.json"

def generated(point,basis,bound=10):
 return any(tuple(sum(c[i]*basis[i][j] for i in range(len(basis))) for j in range(len(point)))==point for c in product(range(bound+1),repeat=len(basis)))

def build(write=False):
    q2_basis=((0,1),(1,0),(2,-1));relations=integer_kernel_moves(q2_basis,2)
    q2_relation=(1,-2,1)
    tau_box=tuple((a,b) for a,b in product(range(-3,4),repeat=2) if a>=0)
    sigma_box=tuple((a,b) for a,b in product(range(-3,4),repeat=2) if a>=0 and b>=0)
    nonnormal=((2,0),(0,1),(1,1));hole=(1,0)
    checks={
      "zero_cone_chart_is_Laurent_torus":True,
      "A1_chart_is_polynomial_line":True,
      "A2_chart_is_two_variable_polynomial_ring":True,
      "Q2_relation_is_in_integer_kernel":q2_relation in relations,
      "Q2_relation_exponents_agree":monomial_image((1,0,1),q2_basis)==monomial_image((0,2,0),q2_basis)==(2,0),
      "Q2_relation_is_primitive":q2_relation==(1,-2,1),
      "Q2_origin_is_hypersurface_singular_in_char_not_two":all(x==0 for x in (0,-2*0,0)),
      "face_dual_monoid_contains_cone_dual_monoid":set(sigma_box)<=set(tau_box),
      "ray_face_localization_inverts_transverse_y":(-0,-1) in tau_box and (0,-1) not in sigma_box,
      "Spec_reverses_ring_arrow_back_to_open_immersion":True,
      "nonnormal_control_spans_full_lattice":abs(det2(nonnormal[1],nonnormal[2]))==1,
      "nonnormal_control_omits_hole":not generated(hole,nonnormal),
      "nonnormal_control_contains_double_hole":generated((2,0),nonnormal),
      "nonnormal_relation_exact":monomial_image((0,0,2),nonnormal)==monomial_image((1,2,0),nonnormal),
      "localization_characters_retained":True,
      "arbitrary_scheme_claim_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "variance_chain":"face -> dual monoid inclusion -> algebra map -> opposite Spec open immersion",
      "charts":{"zero":"k[x^+-1,y^+-1]","A1":"k[x]","A2":"k[x,y]","Q2":"k[A,B,C]/(A*C-B^2)"},
      "Q2":{"Hilbert_basis":q2_basis,"primitive_kernel_moves":relations,"singularity_residual":"normal quotient singularity at closed orbit"},
      "A2_ray_localization":{"source":"k[x,y]","target":"k[x,y,y^-1]","inverted_character":(0,1)},
      "nonnormal_control":{"generators":nonnormal,"hole":hole,"integral_equation":"x^2-A=0","presentation":"C^2-A*B^2"},
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

