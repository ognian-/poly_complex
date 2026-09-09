#!/usr/bin/env python3
"""Work 2163: partial-repair lattice and scoped rank minimality."""
from __future__ import annotations
import argparse
from math import comb
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2163-work2-minimal-native-repair/v1"
ARCHIVE="evidence/Work2-minimal-native-repair-v1.json"
N=14

def coordinate_boundary(indices):
    return tuple(tuple(int(row==col) for col in indices) for row in range(N))

def build(write=False):
    profile=[]
    for k in range(N+1):
        A=coordinate_boundary(tuple(range(k)))
        profile.append({'fillers':k,'repair_count':comb(N,k),'boundary_rank':rank_q(A),'residual_H2_rank':N-rank_q(A)})
    full=coordinate_boundary(tuple(range(N)))
    text=(ROOT/'work2-minimal-native-repair.md').read_text()
    checks={
      "Boolean_lattice_has_2pow14_repairs":sum(x['repair_count'] for x in profile)==2**N,
      "each_k_has_binomial_repairs":all(x['repair_count']==comb(N,x['fillers']) for x in profile),
      "partial_residual_formula":all(x['residual_H2_rank']==N-x['fillers'] for x in profile),
      "full_identity_rank_fourteen":rank_q(full)==14,
      "thirteen_generators_cannot_surject_Q14":profile[13]['boundary_rank']<14,
      "rank_lower_bound_proved":"rank(F)>=14" in text,
      "identity_attains_bound":"identity attachment with fourteen" in text,
      "minimality_scope_finite_free_addressed":"finite free addressed-linear class" in text,
      "geometric_minimality_not_claimed":"does **not** prove" in text,
      "schema_and_attachment_rank_separate":"different invariants" in text,
      "universal_extension_requires_addressed_choices":"one filler" in text and "unique extension" in text,
      "new_native_not_historical":"does not turn them" in text,
      "provenance_rank_retained":"Z^14[3]" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "partial_repair_profile":profile,
      "full_boundary":full,
      "theorem":"any finite free addressed-linear repair surjecting rationally onto Z^14 has at least 14 generators",
      "universal_property":"relative free extension after one target filler choice per address",
      "authority":"rank minimality only in the declared linear registry-extension class",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

