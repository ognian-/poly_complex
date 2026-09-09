#!/usr/bin/env python3
"""Work 2183: freeze the nonlinear coefficiented descent campaign."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2183-nonlinear-coefficiented-descent-charter/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-charter-v1.json"
PINS={
 "theory-101.md":"c1274ffac6165d0da982e853f5aa04de5b8c575968025a2599ea4b6294558f0c",
 "evidence/Coefficiented-native-lift-promoted-grammar-v1.json":"feb7117f8de43518428e687b256d062c1ed13f04752e443875708d5f8a92d406",
 "evidence/Coefficiented-native-lift-promoted-atlas-v1.json":"14b8b747864ef23f0c4e7b5669f5f50a6fd9d1e70241511bc2b8ff667916712f",
 "evidence/Coefficiented-native-lift-frontier-capstone-v1.json":"ad16123f90864e089a5d8d4cdeb65f13e9c99f8ed1af757cc174771c9a15a85e",
}
def sha(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 text=(ROOT/'nonlinear-coefficiented-descent-deformation-frontier.md').read_text()
 rows=[line for line in text.splitlines() if line.startswith('| 2')]
 controls=text.split('## 4.',1)[1].split('## 5.',1)[0]
 gates=text.split('## 5.',1)[1].split('## 6.',1)[0]
 checks={
  'four_prior_inputs_content_pinned':all(sha(p)==d for p,d in PINS.items()),
  'thirty_four_consecutive_works':len(rows)==34 and rows[0].startswith('| 2183 ') and rows[-1].startswith('| 2216 '),
  'twenty_seven_hostile_controls':sum(line[:2].rstrip('.').isdigit() for line in controls.splitlines())==27,
  'seventeen_admission_gates':sum(line[:2].rstrip('.').isdigit() for line in gates.splitlines())==17,
  'nonlinear_obstruction_central':'tangent vector need not integrate' in controls,
  'Work2_and_BGP_native_probes_named':all(x in text for x in ('Work2 first-order deformation','BGP ambient mutation probe')),
  'constructible_exit_path_lane_named':'exit-path realization' in text,
  'root_stack_tangent_inertia_separated':'tangent complex does not see finite etale inertia' in controls,
  'multiplicative_higher_transfer_named':'homotopy transfer' in text and 'two-contraction comparison' in text,
  'nonflat_Tor_gate':'computes Tor' in gates,
  'EML_branch_and_Stokes_named':all(x in text for x in ('coefficiented EML descent','EML differential/integral cell')),
  'search_after_native_carriers':text.index('| 2209 ') < text.index('| 2210 ') < text.index('| 2211 '),
  'search_has_no_authority':'confers no theorem authority' in controls,
  'all_paths_retained':'without\npruning' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'campaign':'nonlinear-coefficiented-descent-deformation-frontier.md',
  'work_range':(2183,2216),'work_count':34,
  'governing_question':'when a coefficiented linear residual is the tangent shadow of a genuine native realization space',
  'governing_rule':'freeze evidence, not ontology',
  'prior_pins':tuple({'path':p,'sha256':d} for p,d in PINS.items()),
  'search_authority':'candidate visibility only after native carriers and before score-free reconstruction',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
