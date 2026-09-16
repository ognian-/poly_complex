#!/usr/bin/env python3
"""Finite thick spherical building phase, Works 9577--9592."""
from __future__ import annotations
import argparse,json
from theory166_building import full_panel
from theory166_common import ROOT,emit,materialize,phase_common,serial


ROWS=[
 ("projective-plane-building","Projective-plane A2 building","Points and lines of PG(2,q), ordered by incidence, form a finite spherical building of type A2 for q equal to two, three, and five."),
 ("point-line-incidence","Point-line incidence complex","Normalized one-dimensional vectors and normalized covectors give q-squared-plus-q-plus-one vertices in each colour and all incident flags explicitly."),
 ("building-thickness","Spherical building thickness","Every point and line lies in exactly q plus one chambers, so each tested building is thick."),
 ("Steinberg-graph-homology","Steinberg graph homology","The connected bipartite incidence graph has first Betti number q cubed, matching the rank of the A2 Steinberg module."),
 ("coordinate-apartment","Coordinate A2 apartment","The three coordinate points and their joining lines form a nonzero oriented hexagonal cycle."),
 ("frame-apartments","Projective-frame apartments","Every noncollinear projective triple gives a six-chamber apartment cycle with exact signed boundary zero."),
 ("apartment-span","Apartment generation of Steinberg homology","For q=2,3,5 the projective-frame apartment cycles span all q cubed graph homology dimensions, realizing the Solomon--Tits comparison."),
 ("apartment-orientation","Apartment Weyl orientation","The coordinate Weyl group S3 acts on the apartment top line by sign, with no preferred generator."),
 ("incidence-Gram-identity","Projective incidence Gram identity","The point-line incidence matrix satisfies BB transpose equals qI plus J exactly."),
 ("building-spectrum","Exact spherical-building spectrum","The Gram identity yields bipartite adjacency eigenvalues plus-or-minus q-plus-one and plus-or-minus square-root-q with explicit multiplicities."),
 ("chamber-adjacency-operators","Typed chamber adjacency operators","Changing only the line or only the point of a flag defines the two simple spherical adjacency operators."),
 ("spherical-Hecke-quadratic","Spherical chamber Hecke quadratic","Each simple chamber operator satisfies T squared equals q plus q-minus-one times T on every tested chamber."),
 ("spherical-Hecke-braid","Spherical chamber Hecke braid","The two chamber operators satisfy the length-three A2 braid relation for every tested finite building."),
 ("thin-thick-apartment-adapter","Thin-to-thick apartment adapter","The Theory 165 hexagon embeds as one apartment while thickness and Steinberg homology remain new ambient data rather than properties of the thin source."),
 ("spherical-affine-firewall","Spherical, affine, and Langlands firewall","The finite building and its chamber Hecke module do not construct an affine Bruhat--Tits building, lattice rigidity, Satake category, or global Langlands correspondence."),
 ("thick-building-synthesis","Theory 166 thick-building synthesis","Finite projective geometry supplies exact thick A2 clients in which apartments, Steinberg homology, incidence spectra, and Hecke laws meet without erasing the spherical boundary."),
]
ENTRIES={9577+i:(f"theory166-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9577+i:f"Theory166-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory166-thick-building-panel.json"


def checks(work,p):
 rows=p["packets"]
 return {**phase_common(work,ENTRIES[work][0]),
  "three_parameters":len(rows)==3,
  "projective_counts":all(x["points"]==x["expected_points"]==x["lines"] for x in rows),
  "thick":all(x["thickness"]>=3 and x["point_degrees"]==[x["thickness"]] and x["line_degrees"]==[x["thickness"]] for x in rows),
  "Steinberg_dimension":all(x["graph_betti"]==x["Steinberg_dimension"]==x["q"]**3 for x in rows),
  "coordinate_cycles":all(x["coordinate_apartment"]["boundary_zero"] for x in rows),
  "all_apartment_cycles":all(x["all_apartments_cycles"] for x in rows),
  "apartments_span":all(x["apartments_span_H1"] for x in rows),
  "incidence_identity":all(x["incidence"]["BBt_equals_qI_plus_J"] for x in rows),
  "Hecke_quadratic":all(x["chamber_Hecke"]["quadratic"] for x in rows),
  "Hecke_braid":all(x["chamber_Hecke"]["braid"] for x in rows),
  "no_canonical_orientation":all(not x["orientation"]["canonical_generator"] for x in rows),
  "affine_guard":not p["scope_guards"]["affine_thick_building"],
  "Langlands_guard":not p["scope_guards"]["global_Langlands"],
  "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else full_panel()
 if write and not PANEL.exists():PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9500,"document":ENTRIES[work][0],"panel":p,
  "source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 a=argparse.ArgumentParser();a.add_argument("work",type=int,choices=sorted(ENTRIES));a.add_argument("--write",action="store_true");x=a.parse_args();print(json.dumps(serial(run(x.work,x.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
