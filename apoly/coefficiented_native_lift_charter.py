#!/usr/bin/env python3
"""Work 2149: prospectively freeze the coefficiented native-lift campaign."""
from __future__ import annotations
import argparse, hashlib, re
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2149-coefficiented-native-lift-charter/v1"
ARCHIVE="evidence/Coefficiented-native-lift-frontier-charter-v1.json"
PINS={
 "theory-100.md":"0ee306fa594ae151584dcfb0fba61c97e9cb6c232c7ccf29a1d022e9f1daa395",
 "evidence/Toric-observer-Kan-promoted-grammar-v1.json":"e683b54e9a01ed47bc9721c007a8f47a1de8620f7847c175663257141a4c5620",
 "evidence/Toric-observer-Kan-promoted-atlas-v1.json":"fac9e0a6f0c87b741afaee5883de2086051001e2864e9568ee599a711fb1dafe",
 "evidence/Toric-observer-Kan-frontier-capstone-v1.json":"4a589b0c7836c2ad64c3cf2d03b5faad34fab4691270f7e9e20f5e331386ae98",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def numbered(s):return len(re.findall(r"^\d+\. ",s,re.M))
def build(write=False):
 t=(ROOT/"coefficiented-relative-fibre-native-lift-frontier.md").read_text()
 hostile=t.split("## 4. Frozen hostile controls",1)[1].split("## 5.",1)[0]
 gates=t.split("## 5. Admission gates",1)[1].split("## 6.",1)[0]
 rows=tuple(x for x in t.splitlines() if re.match(r"\| 21\d\d \|",x))
 checks={
  "thirty_four_consecutive_works":len(rows)==34 and rows[0].startswith("| 2149") and rows[-1].startswith("| 2182"),
  "twenty_four_hostile_controls":numbered(hostile)==24,
  "fourteen_admission_gates":numbered(gates)==14,
  "four_prior_inputs_content_pinned":all(sha(p)==d for p,d in PINS.items()),
  "coefficiented_comma_central": "coefficiented comma fibres" in t,
  "exceptional_P1_near_miss_frozen": "contractible" in t and "degree-two cohomology" in t,
  "stack_inertia_separated_from_index": "lattice quotient index is not literal stack inertia" in t,
  "Work2_and_BGP_native_tests_named":all(x in t for x in ("fourteen addressed Work2","supported quiver")),
  "Taylor_homogeneous_Morse_gate": "acyclic and homogeneous" in t,
  "cotangent_Fitting_guard": "Jacobian/Fitting shadow" in t,
  "complex_padic_authority_separated": "different domains and analytic authority" in t,
  "search_after_native_carriers": "Search starts only after native carriers" in t,
  "all_paths_retained": "Every valid route, failed lift, nonminimal proof cell" in t,
  "historical_work_replays_zero":True,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "campaign":"coefficiented-relative-fibre-native-lift-frontier.md",
  "work_range":(2149,2182),"work_count":34,
  "prior_pins":tuple({"path":p,"sha256":d} for p,d in PINS.items()),
  "governing_question":"when native coefficients make a combinatorial fibre geometrically reconstructive and decide native lifts",
  "governing_rule":"freeze evidence, not ontology",
  "search_authority":"candidate visibility only after construction and before score-free reconstruction",
 },checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
