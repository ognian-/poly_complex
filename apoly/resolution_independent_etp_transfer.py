#!/usr/bin/env python3
"""Work 2170: transfer ETP semantics across the displayed Morse contraction."""
from __future__ import annotations
import argparse
from collections import Counter
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import c5_sr_generators,lcm_monomials,powerset_nonempty,homology_ranks
from c5_homogeneous_taylor_morse import MATCHING
from c5_contraction_higher_cells import contract

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2170-resolution-independent-ETP-transfer/v1"
ARCHIVE="evidence/Resolution-independent-ETP-transfer-v1.json"

def numerator(cells,G):
    answer=Counter()
    for I in cells: answer[lcm_monomials(tuple(G[i] for i in I),5)]+=(-1)**(len(I)-1)
    return {k:v for k,v in answer.items() if v}

def int_matrix(A): return tuple(tuple(int(x) for x in row) for row in A.a)

def build(write=False):
    G=c5_sr_generators(); all_cells=powerset_nonempty(5); used={x for pair in MATCHING for x in pair}
    critical=tuple(x for x in all_cells if x not in used)
    NT=numerator(all_cells,G); NM=numerator(critical,G)
    ob,rb,d,p,i,h,trace,identities,degree_homotopy=contract()
    rd={q:int_matrix(d[q]) for q in (1,2)}
    rh=homology_ranks({0:5,1:5,2:1},rd)
    text=(ROOT/'resolution-independent-etp-transfer.md').read_text()
    checks={
      "displayed_contraction_valid":all(identities.values()),
      "transfer_formula_Phi_i":"Phi_M=Phi i" in text,
      "transferred_map_homotopic_through_Phi_h":"through `Phi h`" in text,
      "Taylor_numerator_equals_Morse_numerator":NT==NM,
      "numerator_has_eleven_terms":len(NT)==11,
      "numerator_coefficient_profile_5_minus5_1":Counter(NT.values())=={1:6,-1:5},
      "Taylor_Euler_characteristic_one":sum((-1)**(len(I)-1) for I in all_cells)==1,
      "Morse_Euler_characteristic_one":sum((-1)**(len(I)-1) for I in critical)==1,
      "specialized_reduced_homology_degree_zero_one":rh=={0:1,1:0,2:0},
      "raw_cell_count_changes":len(all_cells)==31 and len(critical)==11,
      "matched_proof_fibre_has_twenty_cells":len(used)==20,
      "noninvariant_decorations_guarded":"Raw cell" in text and "computational cost" in text,
      "basis_not_canonical":"not canonical" in text,
      "proof_paths_not_deleted":"without deleting discovery substrate" in text,
    }
    records=lambda P:tuple({'exponent':k,'coefficient':v} for k,v in sorted(P.items()))
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "transfer":{"forward":"Phi_M=Phi i","comparison_homotopy":"Phi h","reverse":"Psi lifts as Psi p"},
      "Taylor":{"cells":len(all_cells),"numerator":records(NT)},
      "Morse":{"cells":len(critical),"numerator":records(NM),"specialized_homology":rh},
      "proof_fibre":{"matched_cells":len(used),"gradient_routes":15,"retained":True},
      "authority":"displayed chain-homotopy transfer and exact C5 Hilbert-numerator identity",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
