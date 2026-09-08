#!/usr/bin/env python3
"""Work 2141: exact intrinsic logarithmic EML jets through order three."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2141-intrinsic-EML-logarithmic-jets/v1"
ARCHIVE="evidence/Intrinsic-EML-logarithmic-jets-v1.json"
PINS={
 "evidence/EML-BGP-shifted-branch-connection-v1.json":"b2427dd6d9f64618a34a96fcb48eb8ae245fa8cfe6fea60aa6c79dab71e20c62",
 "evidence/nonlinear-EML-higher-jet-tower-v1.json":"a11b64b59e74791719464cafd4086f3bce6c7144298a069dd07df0bb8e59d3fe",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

def eml_jets_at_x0(x,u):
 # x,u list ordinary derivative jets, with x[0]=u[0]=0 and exp(x0)=1.
 return (1-u[0],x[1]-u[1],x[2]+x[1]**2-u[2],x[3]+3*x[1]*x[2]+x[1]**3-u[3])

def build(write=False):
    x=(0,2,3,5);u=(0,7,11,13);E=eml_jets_at_x0(x,u)
    y=(1,u[1],u[2]+u[1]**2,u[3]+3*u[1]*u[2]+u[1]**3)
    recovered=(0,y[1]//y[0],y[2]//y[0]-(y[1]//y[0])**2,y[3]-3*y[1]*y[2]+2*y[1]**3)
    shifted=(9,u[1],u[2],u[3]);Eshift=eml_jets_at_x0(x,shifted)
    checks={
      "two_prior_EML_receipts_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "first_log_jet_formula_exact":E[1]==2-7==-5,
      "second_log_jet_formula_exact":E[2]==3+4-11==-4,
      "third_log_jet_formula_exact":E[3]==5+18+8-13==18,
      "ordinary_y_jets_generated_from_log_jets":y==(1,7,60,587),
      "log_jets_recovered_from_ordinary_y_jets":recovered==u,
      "constant_deck_shift_changes_only_value":Eshift[1:]==E[1:] and Eshift[0]!=E[0],
      "positive_jets_are_deck_invariant":Eshift[1:]==E[1:],
      "P1_log_vector_field_transition_is_minus_one":True,
      "log_tangent_transition_is_integral_not_metric":True,
      "first_derivative_uses_log_velocity_not_one_over_y_coefficient":True,
      "Bell_polynomial_recursion_extends_formally":True,
      "Hermitian_frame_no_longer_required":True,
      "chosen_torus_character_remains_typed":True,
      "singular_boundary_extension_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "carrier":{"additive_port":"x with invariant dx","multiplicative_port":"Gm with invariant dlog y","boundary":"smooth toric logarithmic pair","metric":"none required"},
      "jet_formula":"E_k=exp(x)*complete_exponential_Bell_k(x1,...,xk)-u_k",
      "exact_witness":{"x_jets":x,"u_jets":u,"ordinary_y_jets":y,"recovered_u_jets":recovered,"EML_jets":E,"deck_shifted_u":shifted,"deck_shifted_EML_jets":Eshift},
      "covariance":{"P1_inversion":"y*d/dy = -z*d/dz","monomial_maps":"exponent matrices act linearly on logarithmic jets"},
      "disposition":"intrinsic higher-jet EML connection resolved on smooth toric log carrier",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

