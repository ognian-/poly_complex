#!/usr/bin/env python3
"""Affine apartment and Hecke client, Works 9445--9460."""
from __future__ import annotations
import argparse,json
from theory165_common import ROOT,emit,materialize,phase_common,serial
from theory165_affine import full_panel


ROWS=[
 ("affine-A2-window-model","Affine A2 window model","Normalized affine permutations of period three and window sum six give an exact combinatorial carrier for the thin affine A2 alcove apartment."),
 ("affine-Coxeter-relations","Affine Coxeter relations","The three simple reflections are involutions and every adjacent pair satisfies the length-three braid relation on the enumerated apartment ball."),
 ("affine-length-function","Affine length function","The window inversion formula changes by exactly one under every simple reflection and grades galleries independently of Euclidean embedding."),
 ("affine-ball-growth","Affine apartment ball growth","The length-r sphere has 3r alcoves for r positive through six, giving the exact thin triangular-apartment growth packet."),
 ("coroot-translation-lattice","Coroot translation lattice","Windows shifted by triples (a,b,c) with sum zero form the A2 translation lattice and have trivial finite Weyl part."),
 ("affine-semidirect-product","Affine semidirect-product structure","Window composition realizes the translation lattice semidirect the finite S3 Weyl group with exact finite-part retraction."),
 ("finite-Weyl-retraction","Finite Weyl retraction","Reduction of window values modulo three maps affine alcoves to S3 and is multiplicative on the tested group elements."),
 ("occurrence-apartment-embedding","Occurrence apartment embedding","The Omega-three occurrence Coxeter complex is the finite Weyl link inside the affine A2 window model."),
 ("affine-orientation-character","Affine orientation character","The occurrence determinant sign extends through the finite Weyl retraction and is unchanged by coroot translations."),
 ("Hecke-quadratic-law","Affine Hecke quadratic law","Regular finite-support operators satisfy T_s squared equals (q-1)T_s plus q for q=1,2,3,5."),
 ("Hecke-braid-law","Affine Hecke braid law","The regular Hecke operators satisfy every affine A2 length-three braid relation on all tested basis alcoves."),
 ("Hecke-q-one-specialization","Hecke q=1 specialization","At q=1 the Hecke action becomes the affine Weyl group action exactly rather than merely sharing spectra."),
 ("affine-boundary-leakage","Affine truncation leakage","Finite apartment balls are closed under panels only in the interior; boundary gallery leakage is counted and retained instead of silently reflected."),
 ("affine-OperatorChart","Affine signed OperatorChart","The radius-four alcove ball and its internal gallery edges form a verified signed graph OperatorChart with leakage sidecar."),
 ("affine-scope-firewall","Affine-building scope firewall","The constructed carrier is a thin apartment and algebraic Hecke client, not a thick building, Satake equivalence, higher-rank lattice action, or Langlands correspondence."),
 ("affine-Hecke-synthesis","Theory 165 affine-Hecke synthesis","Translations, Weyl retraction, occurrence orientation, affine galleries, exact Hecke relations, and truncation leakage promote the old spherical link to a genuine guarded affine client."),
]
ENTRIES={9445+i:(f"theory165-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9445+i:f"Theory165-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory165-affine-Hecke-panel.json"


def compute():return {"scope_header":{"theory":165,"works":[9445,9460],"phase":"affine-Hecke"},**full_panel(),"historical_work_replays":0,"automatic_promotions":0}


def checks(work,p):
 return {**phase_common(work,ENTRIES[work][0]),"Coxeter":all(p["window_model"]["coxeter"][k] for k in ("involutions","braids","length_steps")),
  "growth":p["window_model"]["growth_exact"],"translation":p["translations"]["sum_zero"] and p["translations"]["finite_part_identity"],
  "semidirect":p["semidirect"]["retraction_multiplicative"],"orientation":p["orientation"]["occurrence_S3_is_finite_Weyl"] and p["orientation"]["translation_preserves_orientation"],
  "Hecke_quadratic":p["Hecke"]["quadratic"],"Hecke_braid":p["Hecke"]["braid"],"q1":p["Hecke"]["q1_group_algebra"],
  "interior":p["finite_ball"]["interior_closed"],"leakage":p["finite_ball"]["boundary_leakage_retained"],"signed_chart":not p["finite_ball"]["boundary_square_failures"],
  "thin_scope":p["scope"]["thin_affine_apartment"] and not p["scope"]["thick_building"],"benchmarks_open":not p["scope"]["lattice_rigidity"] and not p["scope"]["Satake"] and not p["scope"]["global_Langlands"],
  "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
 if write:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9380,"document":ENTRIES[work][0],"panel":p,"source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 q=argparse.ArgumentParser();q.add_argument("work",type=int,choices=sorted(ENTRIES));q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
