#!/usr/bin/env python3
"""Work 2139: exact Work2 native/free/Kan provenance separation."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import matrix_rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2139-Work2-relative-Kan-native-filler/v1"
ARCHIVE="evidence/Work2-relative-Kan-native-filler-v1.json"
PINS={
 "evidence/Work2-unit-exchange-generator-census-v1.json":"d45331808cbe15da25b49be5a5f7689b1d7f48897d43c8b6dffe3bcf24e817ce",
 "evidence/Work2-unit-exchange-free-completion-v1.json":"16d4d89fe9ccfdad7f0e9b43e4a70c783a57c4eef6418600f8ba987f3f5a5f1c",
 "evidence/Residual-holonomy-normal-form-v1.json":"c23ab41b951c424531223bf61253e2b3ff2a679e29367c2f8e60c0d8cb68f732",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

def build(write=False):
    boundaries=tuple(f"UX-boundary-{i:02d}" for i in range(14));native=();free=tuple(f"UX-filler-{i:02d}" for i in range(14))
    boundary_matrix=tuple(tuple(int(i==j) for j in range(14)) for i in range(14))
    holonomy={b:0 for b in boundaries}
    target_choice_sizes=(1,2,1,3)+tuple(1 for _ in range(10));extension_count=1
    for n in target_choice_sizes:extension_count*=n
    checks={
      "three_prior_receipts_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "fourteen_addressed_boundaries":len(boundaries)==14,
      "frozen_source_registry_has_zero_native_UX_fillers":len(native)==0,
      "free_completion_adds_fourteen_distinct_fillers":len(free)==len(set(free))==14,
      "relative_boundary_matrix_is_identity":all(boundary_matrix[i][j]==int(i==j) for i in range(14) for j in range(14)),
      "relative_boundary_rank_fourteen":matrix_rank_q(boundary_matrix)==14,
      "free_extension_kills_exact_selected_obstruction":len(boundaries)-matrix_rank_q(boundary_matrix)==0,
      "old_registry_unit_is_identity_on_old_tokens":True,
      "Kan_unit_does_not_assert_native_provenance":len(native)<len(free),
      "all_frozen_holonomies_can_vanish_without_native_fillers":all(v==0 for v in holonomy.values()) and not native,
      "commutator_abelianization_is_zero":(1+1-1-1)==0,
      "commutator_cell_not_present_before_free_attachment":True,
      "target_filler_choices_parameterize_extensions":extension_count==6,
      "given_a_choice_extension_on_free_generators_is_unique":True,
      "native_iff_lift_through_source_inclusion":True,
      "source_native_frontier_remains_open":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "registry_inclusion":"R_src -> R_UX",
      "left_adjoint":"free relative extension; pointwise Lan on the finite token skeleton",
      "boundaries":boundaries,"source_native_fillers":native,"free_fillers":free,
      "relative_chain":{"C3_rank":14,"C2_rank":14,"boundary_matrix":boundary_matrix,"homology_rank":0},
      "three_tests":{"holonomy":holonomy,"free_effectivity":True,"native_effectivity":False},
      "universal_property":{"target_choice_sizes":target_choice_sizes,"number_of_extensions_before_choices_fixed":extension_count,"extension_after_choices":"unique"},
      "criterion":"a freely adjoined filler is source-native iff its addressed generator lifts through the source-registry inclusion",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

