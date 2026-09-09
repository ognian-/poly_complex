#!/usr/bin/env python3
"""Work 2396: publish Theory 106 and persistent-document updates."""
from __future__ import annotations

import argparse,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
ARCHIVE="evidence/Relative-strategy-theory106-v1.json"


def load(path):return json.loads((ROOT/path).read_text())


def build(write=False):
 theory=(ROOT/"theory-106.md").read_text();flat=" ".join(theory.split())
 typed=(ROOT/"typed-complex.md").read_text();road=(ROOT/"global-relation-complex-roadmap.md").read_text()
 theorem=load("evidence/Finite-boundary-strategy-derived-effectivity-theorem-v1.json")
 synth=load("evidence/Relative-strategy-derived-effectivity-synthesis-v1.json")
 grammar=load("evidence/Relative-strategy-promoted-grammar-v1.json")
 atlas=load("evidence/Relative-strategy-promoted-atlas-v1.json")
 formal=load("evidence/Relative-strategy-derived-effectivity-formal-gate-v1.json")
 checks={
  "finite_theorem_passes":theorem["failures"]==0,
  "synthesis_passes":synth["failures"]==0,
  "eight_theory_sections":all(f"## {i}." in theory for i in range(1,9)),
  "canonical_relative_definition":"SM(K;B)=SM(K)[W_B]" in theory,
  "handle_boundary_h_minus_one":"\\partial_h=h-1" in theory,
  "spectral_d2_two":"d_2[a]=2[d]" in theory,
  "effectivity_and_isotropy_present":all(x in flat for x in ("fully faithful", "essentially surjective", "isotropy")),
  "ML_and_nonML_controls_present":all(x in theory for x in ("Mittag--Leffler", "hostile tower")),
  "twisted_Stokes_and_coinvariant_present":all(x in theory for x in ("twisted Stokes", "coker(1-H)")),
  "bounded_cone_fold_present":"3 <= n <= 7" in theory and "SM(P_{n-2})" in theory,
  "search_authority_guard":"native proof remains the authority boundary" in flat,
  "typed_complex_updated":"## Theory 106" in typed,
  "roadmap_updated":"## Theory 106 milestone" in road,
  "grammar_count_exact":len(grammar["productions"])==1361,
  "atlas_counts_exact":atlas["global_counts"]=={"edges":3184,"higher_cells":3152,"nodes":2011,"proof_routes":43820,"residual_signatures":1552},
  "formal_count_exact":formal["theorem_count"]==32,
  "open_frontiers_retained":all(x in theory for x in ("all `n`", "condensed representable", "incidence-category")),
 }
 return emit_artifact("Coh_poly/work2396-theory106/v1",ARCHIVE,
  {"work":2396,"theory":106,"title":"Relative strategy handles and connection-valued effectivity",
   "theorem":theorem["theorem"],"discoveries":synth["discoveries"],
   "global_counts":atlas["global_counts"],"formal_theorems":formal["theorem_count"],
   "authority":"scoped unified theory"},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
