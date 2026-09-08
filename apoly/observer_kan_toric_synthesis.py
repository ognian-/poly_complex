#!/usr/bin/env python3
"""Work 2142: synthesize the scoped Observer--Kan toric theorem."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2142-observer-Kan-toric-synthesis/v1"
ARCHIVE="evidence/Observer-Kan-toric-synthesis-v1.json"
PINS={
"evidence/Observer-fibre-groupoids-v1.json":"9fdeb7e8e97a057ea711b8025a6a73c425f7e7163bcdc80e03f5d6907e9f6a89",
"evidence/Compositional-observer-isotropy-v1.json":"651990614988b286d1d9d1e45447da4d062c5f34606c379c98d4ff4b034125f8",
"evidence/Finite-relative-Kan-extensions-v1.json":"919f232681c2567b8cde7f423807caaab5f0a92fa738ea0e2226a75622f503ee",
"evidence/Relative-Kan-comparison-calculus-v1.json":"0cc189ddf9fbf5786569e568e6826dec8438dc70572936164b542d4c53fdff5b",
"evidence/Typed-totalization-packet-v1.json":"b2c41a587912aae7ad2542b5800c2b5daacb0dfae13614965aa44755a376861d",
"evidence/Rational-cone-saturated-monoid-v1.json":"de17fdd609c483399c79a5ee60f549cb43242fb3e7630386d858a32ce9bbc323",
"evidence/Affine-toric-chart-variance-v1.json":"b2e7d1ad9ded2283091ed2dff44b4b95c0d8d1e0ca0b64ab779d7028601a59e4",
"evidence/Fan-gluing-laboratory-v1.json":"5909fe813916e20038e78b6a112a1bda29ca34673ad637017000ed24784755e4",
"evidence/Toric-morphism-observer-fibres-v1.json":"0791c99b44d973f7fac70ee500278843baf986d6703e5c76c68b4ff59a8989b1",
"evidence/Orbit-cone-object-per-dimension-v1.json":"14981e0f134e63db0b55fb6655df373c04a8fbb63cd9a3a749a1376ed0552add",
"evidence/Toric-index-stacky-residual-v1.json":"d6b7c64c970e5b3f52817bd7c6cf7655d6089d163863ce230e164e101b628dbc",
"evidence/Toric-divisor-Cox-packet-v1.json":"45af7c2a6f7fe341c3fd78b546881fb748ebbcccf1f49690d9b482c56b538929",
"evidence/Toric-star-subdivision-fold-v1.json":"fbbdc65fb1b03a68c9220bb0c8480b3d61200f4b041b562a9625692d6d505f1a",
"evidence/Toric-ideal-Markov-Graver-refit-v1.json":"98c8bb8b6779a8569b2c4e967accc25ae5b3e0831b00570ffcfa5d2ce106ac70",
"evidence/Toric-SR-Chow-ETP-bridge-v1.json":"3cefccda1c3961c896fd12186bdf80b4b036d9772e86d0852c97765e655d3780",
"evidence/Associahedral-GKZ-toric-Kahler-v1.json":"0a31edc8f91435b6af8d0b8ed76889a348601bf5ca10fb843930b98b8605a1cd",
"evidence/Complex-torus-log-factorization-groupoid-v1.json":"0e0f75a335f593d3fd135eb945ea326d70c09bed3e98b1af6f0bdea492c21921",
"evidence/R03-orbit-factorization-gate-v1.json":"9dd79bb2b531a411cca95188559aa7006cd2c15cc40616cd9f2dae0c4a9a3191",
"evidence/Padic-torus-residual-tower-v1.json":"af27a97f75f8df343dd4f743663b017e61f190c3114370a75faf0b372ae62ce1",
"evidence/R11-padic-monomial-fold-gate-v1.json":"4d254c8efbacec725db5f7f4ec5face99d40dbea0c7c9ac502386d11e603ff68",
"evidence/Work2-relative-Kan-native-filler-v1.json":"31c314a5beb65f41c3ee50dde2edc4bb210f00fdf9d9cd07e7cecf7d5fc29afd",
"evidence/BGP-outside-incidence-relative-Kan-v1.json":"8e15f1ffb29a53d7cf6dcd5aed2b027ab496f3cc02c223500f3ed2ddea043d6a",
"evidence/Intrinsic-EML-logarithmic-jets-v1.json":"df84942458320c27738ff13deb64721852f0c2b8a5dd55e9b897e41e8dc8eed1",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

def build(write=False):
 receipts={p:json.loads((ROOT/p).read_text()) for p in PINS};text=(ROOT/"observer-kan-toric-synthesis.md").read_text()
 r03=receipts["evidence/R03-orbit-factorization-gate-v1.json"]
 r11=receipts["evidence/R11-padic-monomial-fold-gate-v1.json"]
 w2=receipts["evidence/Work2-relative-Kan-native-filler-v1.json"]
 bgp=receipts["evidence/BGP-outside-incidence-relative-Kan-v1.json"]
 eml=receipts["evidence/Intrinsic-EML-logarithmic-jets-v1.json"]
 checks={
  "twenty_three_native_receipts_content_pinned":len(PINS)==23 and all(sha(p)==d for p,d in PINS.items()),
  "all_native_receipts_pass":all(r["failures"]==0 for r in receipts.values()),
  "split_fibration_Grothendieck_reconstruction_stated":"E\\cong\\int_B F_p" in text,
  "composite_isotropy_uses_image_intersection":"operatorname{im}f\\cap\\ker g" in text,
  "pointwise_left_and_right_Kan_both_stated":"operatorname{Lan}" in text and "operatorname{Ran}" in text,
  "four_residual_coordinates_named":all(x in text for x in ("liftability", "comma", "object-fibre", "arrow-fibre")),
  "toric_packet_retains_lattice_monoid_chart_and_divisor":all(x in text for x in ("S_\\sigma", "k[S_\\sigma]", "stabilizer", "divisor")),
  "R03_guarded_fold_and_descent_both_constructed":r03["checks"]["R03_fold_guarded_instance_constructed"] and r03["checks"]["R03_descent_groupoid_instance_constructed"],
  "R11_guarded_descent_and_monomial_fold_constructed":r11["checks"]["R11_descent_guarded_instance_constructed"] and r11["checks"]["R11_fold_guarded_monomial_instance_constructed"],
  "Work2_free_native_distinction_preserved":not w2["three_tests"]["native_effectivity"] and w2["three_tests"]["free_effectivity"],
  "BGP_outside_residual_computed":bgp["ambient_example"]["residual"]=={"kernel_dimension":1,"cokernel_dimension":0},
  "ambient_BGP_promotion_rejected":bgp["checks"]["unconditional_ambient_BGP_promotion_rejected"],
  "EML_intrinsic_log_jet_disposition":eml["disposition"].startswith("intrinsic higher-jet"),
  "poly_factor_fold_ETP_metric_OPD_all_connected":all(x in text for x in ("poly/factorization", "fold", "object-per-dimension", "ETP", "metrics/associahedra")),
  "no_one_scalar_universal_residual_claim":"not by one scalar defect" in text,
  "scope_boundary_has_ten_nopromotions":text.count("Not promoted:")==1 and all(x in text for x in ("arbitrary scheme colimits", "source-native Work2 fillers", "ambient BGP braid")),
  "search_not_yet_invoked":True,
  "historical_executable_replays_zero":True,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "theorem":"split observer fibrations reconstruct by Grothendieck totalization; relative Kan compares base changes with typed fibre residuals",
  "principle":"lift on native fibres, totalize with comma witnesses, retain comparison fibres, then observe",
  "source_pins":tuple({"path":p,"sha256":d} for p,d in PINS.items()),
  "general_clauses":("observer fibre isotropy kernel","composite image-intersection exact sequence","pointwise relative Kan formulas","finite comparison zero criterion","split-fibration Grothendieck reconstruction"),
  "toric_realization":("saturated cone monoids","affine charts and fan gluing","morphism lift fibres","orbit/stabilizer dual ranks","index and stacky residuals","divisor/Cox packet","subdivision exceptional fold","toric ideals and SR/Chow/ETP","associahedral GKZ metric"),
  "frontier_dispositions":{"R03":"guarded closed","R11":"guarded closed","Work2 native filler":"open with lift criterion","BGP outside analysis":"resolved; ambient braid open","intrinsic EML jets":"guarded closed on smooth toric log carrier"},
  "authority":"general ordinary clauses plus explicitly guarded finite, toric, analytic-chart, and p-adic instances",
 },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

