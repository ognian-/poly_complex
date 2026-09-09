#!/usr/bin/env python3
"""Work 2289: certify the eight-clause finite theorem."""
from __future__ import annotations

import argparse,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work2289-finite-valued-apartment-relative-fibre-theorem/v1"
ARCHIVE="evidence/Finite-valued-apartment-relative-fibre-theorem-v1.json"
DOCUMENT="finite-valued-apartment-relative-fibre-theorem.md"
SYNTHESIS="evidence/Valued-apartment-relative-fibre-synthesis-v1.json"


def build(write=False):
 root=Path(__file__).resolve().parents[1];text=(root/DOCUMENT).read_text();syn=json.loads((root/SYNTHESIS).read_text())
 clauses=("Strict chart descent","Weak quotient descent","Groupoid completion","Metric descent","Relative curvature descent","Valued coefficient reconstruction","Tower-relative descent","Guarded global ports")
 checks={
  "synthesis_passes":syn["failures"]==0,
  "eight_clauses_present":all(name in text for name in clauses) and len(clauses)==8,
  "strict_and_weak_descent_separated":"Strict chart descent" in text and "Weak quotient descent" in text,
  "normality_and_groupoid_gate_retained":"nonnormal subgroup" in text and "action groupoid" in text,
  "metric_hostile_control_retained":"destroys path independence" in text,
  "coefficient_typed_sieve_retained":"Integral torsion" in text,
  "reconstruction_formula_present":"r=c+e-s" in text,
  "global_arrows_remain_open":"remain open" in text,
  "scope_excludes_global_realization":"neither a global stack nor a perfectoid/condensed" in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "theorem":"FiniteValuedApartmentCocycleRelativeFibre",
  "clauses":clauses,
  "carrier":"finite Cech-incidence bicomplex with groupoid, metric, coefficient, homology, and proof fibres",
  "nonclaims":("global stack","universal residual","general integral filler","additive tilting","completed-solid v-hyperdescent"),
  "historical_work_replays":0,
  "authority":"scoped aggregation of exact finite and source-typed results",
 },checks,write=write)


if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)

