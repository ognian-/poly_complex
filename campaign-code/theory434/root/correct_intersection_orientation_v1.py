"""Resolve the sign of the integral cup/intersection comparison; retain old evidence."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];old=R/'campaign-code/theory434/integral-history/conditional-intersection-output-v1.json';d=json.loads(old.read_text());Q=matrix(ZZ,d['cup_form']);J=-Q.inverse()
assert J.denominator()==1 and J.T==-J and J.det()==1
model=json.loads((R/'campaign-code/theory433/integral-history/nielsen-integral-model-output-v1.json').read_text())
for a in model['deck_generator_matrices'].values():
 A=matrix(ZZ,a);assert A.T*J*A==J
# Positive oriented square with boundary aba^-1b^-1: dual dx,dy integrate to +1.
edgevals=[vector(ZZ,(1,0)),vector(ZZ,(0,1)),vector(ZZ,(-1,0)),vector(ZZ,(0,-1))]
cup=zero_matrix(ZZ,2);prefix=zero_vector(ZZ,2)
for edge in edgevals:cup+=prefix.column()*edge.row();prefix+=edge
rawcup=cup;cup=(rawcup-rawcup.T)/2
std=matrix(ZZ,[[0,1],[-1,0]]);assert cup==std and -cup.inverse()==std
out=dict(schema='Theory434RootIntersectionOrientationCorrection-v1',status='PASS-SIGN-CORRECTED',old_evidence={'path':str(old.relative_to(R)),'bytes':old.stat().st_size,'sha256':hashlib.sha256(old.read_bytes()).hexdigest()},old_formula='J=Q^-1 has the opposite sign to the standard positive oriented intersection convention',correct_formula='J=-Q^-1 for cohomologybasis dual to the retained homologybasis',cup_form_unchanged=True,homology_intersection_form=[list(map(int,row))for row in J],onehandle_raw_prefix=[list(map(int,row))for row in rawcup],onehandle_cup=[list(map(int,row))for row in cup],polygon_pairing='Onehalf alternating prefix tensor; actualglobalrawQ already skew because signededgeincidencescancel',orientation_tie='Positive sphere faces lift the positivelyoriented complex base puncture-complement disk; negative branchfaces fill its oriented boundary',onehandle_geometric_intersection='a dot b=+1 for positivelyoriented coordinatecurves',deck_invariance=True,unimodular=True,abstract_G_lattice_transport_requires='root/c49-hurwitz-derivation-v1.md independentreview',actual_original98_marking=False,Hodge_filtration_comparison=False,automatic_promotions=0)
(D/'intersection-orientation-correction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS -Qinverse; positive torus sign calibrated')
