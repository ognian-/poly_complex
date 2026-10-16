"""Exterior/cup and metric realization of the retained integral Q8 retractions."""
from sage.all import *
from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory424/integral-history/q8-integral-projection-v1.json'));cp=json.load(open('campaign-code/theory424/integral-history/q8-complementary-source-v1.json'));P=matrix(ZZ,p['projection_numerator']);W=matrix(ZZ,p['unimodular_split_basis']);T=W[:,4:];old=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));rho={int(k):matrix(ZZ,matrix(ZZ,v).inverse().T)for k,v in old['right_representation'].items()}
def ext(M,k):
 if k==0:return identity_matrix(ZZ,1)
 return matrix(ZZ,[[M.matrix_from_rows_and_columns(I,J).det()for J in combinations(range(M.ncols()),k)]for I in combinations(range(M.nrows()),k)])
vol=ext(P,4);assert gcd(vol.list())==1
assert all(vol*ext(R,4)==vol for R in rho.values())
rows=[]
for rec in cp['changed_retained_splitting']:
 E=matrix(ZZ,rec['inclusion']);WW=E.augment(T);Wi=WW.inverse();G=Wi.T*Wi;proj=E*P;assert WW.det()==-1 and G.det()==1 and G.is_positive_definite();assert E.T*G*E==1 and T.T*G*E==0 and proj.T*G==G*proj
 # Q8 actions preserve this metric only after averaging; normalize the restriction by its actual Gram.
 Gav=sum((R.T*G*R for R in rho.values()),zero_matrix(ZZ,8));assert all(R.T*Gav*R==Gav for R in rho.values());assert Gav.is_positive_definite() and proj.T*Gav==Gav*proj
 es=[]
 for k in range(5):
  EP=ext(P,k);EE=ext(E,k);assert EP*EE==1;es.append(dict(degree=k,pullback_shape=list(EP.T.dimensions()),retraction_identity=True))
 # Cup multiplicativity follows from exterior minors, checked on every pair of original H1 generators.
 cupchecks=0
 for i in range(4):
  for j in range(i+1,4):
   for a,b in combinations(range(8),2):assert P[i,a]*P[j,b]-P[i,b]*P[j,a]==ext(P,2)[list(combinations(range(4),2)).index((i,j)),list(combinations(range(8),2)).index((a,b))];cupchecks+=1
 rows.append(dict(choice=rec['choice'],split_basis_det=int(WW.det()),ambient_integral_metric=[list(map(int,r))for r in G],Q8_averaged_metric=[list(map(int,r))for r in Gav],rank4_averaged_metric=[list(map(int,r))for r in E.T*Gav*E],exterior_checks=es,H1_pair_cup_checks=cupchecks,oriented_rank4_evaluation=int((vol*ext(E,4))[0,0])))
# Original Euclidean metric does not make this actual retained retraction an orthogonal one.
proj=matrix(ZZ,cp['changed_retained_splitting'][0]['kernel_projection']);assert proj.T!=proj
out=dict(schema='Theory425Q8ExteriorMetricMarkedRealization-v1',status='PASS',receiver='Actual original rank8 Z[Q8] lattice, retained rank4 sections; its associated real quotient torus R8/Z8 is explicitly a new geometric realization, not the original arithmetic CW',source='2610.01948 existenceGXY: retained complementary projectors extend by exterior powers and metric pullback',orientation_cochain=list(map(int,vol.row(0))),primitive=True,Q8_invariant=True,choices=rows,metric_hostile='The original standard Euclidean metric fails projector self-adjointness; the displayed tailored metrics are retained choices, not an identification with Work2 G or original geometric metric.',cochain_guard='Lambda(P*) is an actual graded ring map on cohomology of the associated lattice tori and preserves all products by functoriality of exterior algebras. It does not provide original arithmetic N attaching maps, a cellular diagonal or a literal N 4-cell.',original4cell_probe='The supplied original22-generator31-relator presentation specifies the 2-skeleton; P and rho alone do not specify a C4 generator, d4, classifying map or cellular cup diagonal. The primitive invariant exterior cochain evaluates1 on the associated torus fundamental cell, but no original arithmetic4-cell is identified.',remaining='Original arithmetic272 higher cells/classifying map and4-cell Euler evaluation; original Work2/cup/deRham/polar metric comparisons and full120 rank8 action.',automatic_promotions=0,root_adjudicated=False)
(D/'q8-exterior-metric-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 3 retained torus/cup/metric realizations, original4cell guard remains',flush=True)
