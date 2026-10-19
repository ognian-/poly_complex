"""Integral oriented polygoncup form for retained433 tupleconditioned genus49cover.
This is not the original98ribbon marking.
"""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];p=json.load(open(R/'campaign-code/theory433/integral-history/nielsen-integral-model-output-v1.json'));sp=R/'campaign-code/theory433/root/branch_nielsen_v1.py';src=sp.read_text();ns={'__file__':str(sp)};exec(src[:src.index('assert len(G)')],ns)
G,mul,one,order=[ns[k]for k in['G','mul','one','order']];gi={g:i for i,g in enumerate(G)};aa=[tuple(a)for a in p['tuple']];N=len(G);faces=[]
for g in G:
 x=g;es=[]
 for i,a in enumerate(aa):es.append(4*gi[x]+i);x=mul(x,a)
 assert x==g;faces.append((1,es))
for i,a in enumerate(aa):
 seen=set()
 for g in G:
  if g in seen:continue
  x=g;es=[]
  for k in range(order(a)):seen.add(x);es.append(4*gi[x]+i);x=mul(x,a)
  assert x==g;faces.append((-1,es))
# Everyorientededge occurs once in a spherepolygon and once in an oppositelyoriented branchdisk.
inc=vector(ZZ,576)
for sg,es in faces:
 for e in es:inc[e]+=sg
assert inc==0
H=matrix(ZZ,p['homology_projection_from_graph_cycles']);C=zero_matrix(ZZ,98,576)
for j,e in enumerate(p['non_tree_edges']):C.set_column(e,H.column(j))
reps=matrix(ZZ,p['homology_representatives_in_edges']);assert C*reps==identity_matrix(ZZ,98)
Q=zero_matrix(ZZ,98)
for sg,es in faces:
 prefix=zero_vector(ZZ,98)
 for e in es:
  z=C.column(e);Q+=sg*prefix.column()*z.row();prefix+=z
 assert prefix==0
assert Q.T==-Q;det=Q.det();assert det==1
S=Q.smith_form(transformation=False);assert S==identity_matrix(ZZ,98)
checks=[]
for i,A in p['deck_generator_matrices'].items():
 A=matrix(ZZ,A)
 # Cochainpullback matrix on columncoefficients is A^t if A acts on cycles bycolumns.
 assert A*Q*A.T==Q
 checks.append(dict(generator=i,symplectic_cup_form_preserved=True))
# Homologyintersection is inversecup form with orientation convention chosen by thisfan.
J=Q.inverse();assert J.denominator()==1 and J.T==-J
for i,A in p['deck_generator_matrices'].items():A=matrix(ZZ,A);assert A.T*J*A==J
out=dict(schema='Theory434Conditional98IntegralIntersection-v1',status='PASS-CONDITIONAL-TUPLE',oriented_faces=len(faces),fundamental_cycle_sphere_coeff=1,fundamental_cycle_branch_coeff=-1,cochain_basis_dual_to_retained98cycles=True,cup_form=[list(map(int,r))for r in Q],cup_determinant=int(det),cup_Smith=[1]*98,homology_intersection_form=[list(map(int,r))for r in J],deck_checks=checks,actual_original_ribbon_comparison=False,geometric_original_marking=False,proof='Fan triangulate each oriented relation polygon. Forclosedintegral1cochainsa,b the diagonal evaluates sum_(i<j)a(edge_i)b(edge_j). Internaldiagonalvalues are prefixsums. Edgeincidences cancel across spherefaces and oppositely oriented branchdisks. Exact original homologyprojection gives a98dualcochainbasis; resultingcupform is integralunimodularskew and deckinvariant.',guard='This supplies an oriented integralintersection form on the explicitly chosen433Nielsencover. Six innerNielsenorbits and the actualbasedtuple/ribbonchaincomparison remain. Matchinggenus,character,Smithorpolarization cannot promote it to the actualoriginalC49marking.',automatic_promotions=0)
(D/'conditional-intersection-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS conditional98 orientedcup det',det,'deck4',flush=True)
