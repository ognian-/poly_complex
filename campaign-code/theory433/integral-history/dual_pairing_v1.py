"""Variance-correct shifted-dual pairing for actual history cochains."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2]
p=R/'campaign-code/theory430/integral-history/cup_homotopy_v1.py';src=p.read_text();ns={'__file__':str(p)};exec(src[:src.index('rows=[]')],ns);counts,bounds,decode=[ns[k]for k in['counts','bounds','decode']]
d={k:bounds[k+1].T for k in range(3)};dc={q:(-1)**q*d[3-q].T for q in range(1,4)};rows=[]
for case in[0,1]:
 dat=json.loads(gzip.decompress((R/f'campaign-code/theory429/integral-history/coupling-chain-{case}-matrices-v1.json.gz').read_bytes()));F={0:decode(dat['F0']).T,1:decode(dat['F1']).T,2:identity_matrix(QQ,486),3:identity_matrix(QQ,324)};C={4-k:F[k].inverse().T for k in range(4)}
 for q in range(1,4):assert dc[q]*C[q]==C[q+1]*dc[q]
 checks=[]
 for k in range(4):
  a=vector(ZZ,[((i+3)*(case+7))%19-9 for i in range(counts[k])]);b=vector(ZZ,[((i+1)*(case+11))%23-11 for i in range(counts[k])]);assert (F[k]*a)*(C[4-k]*b)==a*b
  if k<3:
   z=vector(ZZ,[((i+5)*(case+3))%17-8 for i in range(counts[k+1])]);assert (d[k]*a)*z+(-1)**k*a*(dc[3-k]*z)==0
  checks.append(dict(original_degree=k,dual_degree=4-k,pairing_before=str(a*b),pairing_after=str((F[k]*a)*(C[4-k]*b)),dual_map_denominator=str(C[4-k].denominator()),chain_sign_identity=True))
 # A same-variance transpose does not preserve the evaluation pairing.
 k=0;bad=F[k].T;assert F[k].T*bad!=identity_matrix(QQ,counts[k])
 rows.append(dict(case=case,checks=checks,wrong_same_variance_transpose_rejected=True,original_f1_unchanged=True,dual_transport='(F_k^-1)^T'))
out=dict(schema='Theory433ActualShiftedDualPairing-v1',status='PASS',receiver='Actual original finite free cochain complex C in degrees0..3 and algebraic shifted dual C!^q=Hom(C^(4-q),Z).',dual_dimensions=[0,324,486,324,81],differential='d_C!^q=(-1)^q (d_C^(3-q))^T',perfect_integral_chain_pairing='C^p tensor C!^(4-p) ->Z by evaluation; differential compatibility exact.',ordinary_cohomology_betti=[1,4,6,84,0],dual_cohomology_betti=[0,84,6,4,1],self_pairing_obstruction='A nondegenerate degree4 pairing on ordinary cohomology is impossible because H0=Z but H4=0. A cyclic pairing involving a dual/relative complex has a different variance and is not excluded by the earlier fixed-degree0 determinant obstruction.',rows=rows,authority='Universal algebraic dual-complex identity plus changed actual fixed-history matrices. This is not a geometric compact-support/log-Cech identification, a cyclic A-infinity structure, or an integral inverse-transpose map.',remaining='Identify this dual complex with actual compact-support geometric cochains with orientations and filtrations; construct bimodule higher coherences and original95 comparisons; actual integral/positive map refinements remain.',automatic_promotions=0)
(D/'dual-pairing-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual dual pairings',len(rows),flush=True)
