#!/usr/bin/env python3
"""Work 2295: publish and audit Theory 104."""
from __future__ import annotations

import argparse,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2295-valued-apartment-theory104/v1"
ARCHIVE="evidence/Valued-apartment-theory104-v1.json"
THEORY="theory-104.md"


def build(write=False):
 text=(ROOT/THEORY).read_text();theorem=json.loads((ROOT/"evidence/Finite-valued-apartment-relative-fibre-theorem-v1.json").read_text());review=json.loads((ROOT/"evidence/Valued-apartment-independent-reconstruction-v1.json").read_text());formal=json.loads((ROOT/"evidence/Valued-apartment-formal-gate-v1.json").read_text());atlas=json.loads((ROOT/"evidence/Valued-apartment-promoted-atlas-v1.json").read_text());grammar=json.loads((ROOT/"evidence/Valued-apartment-promoted-grammar-v1.json").read_text())
 checks={
  "finite_theorem_passes":theorem["failures"]==0,
  "nine_numbered_sections":all(f"## {i}." in text for i in range(1,10)),
  "strict_weak_distinction_published":"Strict descent before quotienting" in text,
  "bicomplex_totalization_published":"D=\\delta+(-1)^p\\partial" in text,
  "coefficient_fold_formula_published":"r=c+e-s" in text,
  "perfectoid_condensed_firewall_published":"No additive tilt comparison" in text,
  "reflection_counts_exact":len(review["routes"])==1152 and len(review["promotions"])==14 and len(review["rejected_upgrades"])==6,
  "formal_count_exact":formal["theorem_count"]==36,
  "grammar_count_exact":len(grammar["productions"])==1224,
  "atlas_counts_exact":atlas["global_counts"]=={"edges":2987,"higher_cells":2955,"nodes":1814,"proof_routes":39744,"residual_signatures":1517},
  "typed_complex_updated":"Theory 104 -- valued apartment" in (ROOT/"typed-complex.md").read_text(),
  "nonclaims_frozen":"does not prove a global relation stack" in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "theory":"Theory 104","main_theorem":"FiniteValuedApartmentCocycleRelativeFibre",
  "new_common_structure":"coefficient-typed Cech-incidence bicomplex with groupoid and proof fibres",
  "counts":atlas["global_counts"],"formal_theorems":formal["theorem_count"],
  "historical_work_replays":0,"authority":"published scoped synthesis",
 },checks,write=write)


if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)

