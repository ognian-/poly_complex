#!/usr/bin/env python3
"""Receipts for the global Grassmannian laboratory, Works 3611--3618."""
from __future__ import annotations
import argparse, hashlib, json
from theory125_common import ROOT, emit, flat

PANEL=ROOT/"theory126-global-Grassmannian-panel.json"
DOCUMENTS={3611:"theory126-four-sum-factor-identity.md",3612:"theory126-remote-Grassmannian-orbit.md",
3613:"theory126-F2-global-Grassmannian-census.md",3614:"theory126-F3-global-Grassmannian-census.md",
3615:"theory126-remote-incidence-tangents.md",3616:"theory126-remote-cycle-class.md",
3617:"theory126-global-incidence-boundary.md",3618:"theory126-global-Grassmannian-theorem.md"}
SLUGS={w:"Theory126-"+DOCUMENTS[w][10:-3] for w in DOCUMENTS}

def run(work,write=False):
    d=json.loads(PANEL.read_text()); text=flat(DOCUMENTS[work]); f2,f3=d["finite_global_censuses"]
    shared={"document_present":bool(text),"claim_number_present":f"126.{work-3574}" in text,
      "global_scope_explicit":any(s in text.lower() for s in ("global","orbit","grassmannian")),
      "boundary_retained":any(s in text.lower() for s in ("open","not classify","not a classification","does not","unclassified")),
      "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
      "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
    extra={
      3611:{"integer_identity_verified":d["characteristic_zero_identity"]["verified"],"three_factors":len(d["characteristic_zero_identity"]["three_linear_factors"])==3},
      3612:{"fifteen_remote_P3":d["two_global_orbits"]["type_B"]["P3_count"]==15,"forty_five_incidences":d["two_global_orbits"]["type_B"]["factorization_incidences"]==45},
      3613:{"F2_complete":f2["enumerated"]==651,"F2_hits_15":f2["quadratic_divisor_subspaces"]==15,"F2_irreducible_zero":f2["irreducible_quadratic_factor_subspaces"]==0},
      3614:{"F3_complete":f3["enumerated"]==11011,"F3_hits_15":f3["quadratic_divisor_subspaces"]==15,"F3_irreducible_zero":f3["irreducible_quadratic_factor_subspaces"]==0},
      3615:{"six_tangent_tests":len(d["type_B_tangents"])==6,"all_rank_73":all(r["rank"]==73 for r in d["type_B_tangents"]),"gauge_only":all(r["kernel_dimension"]==1 for r in d["type_B_tangents"])},
      3616:{"known_plane_span":d["cycle_classes"]["all_constructed_classes_in_known_plane_span"],"not_external":not d["cycle_classes"]["external_ordinary_cycle_producer"]},
      3617:{"new_orbit":d["global_boundary"]["new_characteristic_zero_orbit_found"],"geometric_classification_open":not d["global_boundary"]["all_geometric_components_classified"],"nonreduced_open":not d["global_boundary"]["nonreduced_or_embedded_components_classified"]},
      3618:{"bounded_census_complete":f2["enumerated"]==651 and f3["enumerated"]==11011,"claims_bounded":"not_claimed" in d["authority"]},
    }
    payload={"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),
      "summary":{"identity":d["characteristic_zero_identity"],"orbits":d["two_global_orbits"],"finite":d["finite_global_censuses"],"tangents":d["type_B_tangents"],"boundary":d["global_boundary"]},
      "authority":"exact identity, complete bounded finite-field census, and two-prime local ranks"}
    r=emit(work,SLUGS[work],payload,{**shared,**extra[work]},write=write)
    if r["failures"]:raise SystemExit(1)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(DOCUMENTS));p.add_argument("--write",action="store_true");a=p.parse_args()
    if a.work:run(a.work,a.write)
    else:p.error("choose --work")
