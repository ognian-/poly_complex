from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;o=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));mul=q['quotient_multiplication'];R=matrix(ZZ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);K=R.right_kernel_matrix().T
S,U,V=K.T.smith_form();assert list(S.diagonal())==[1]*9;L=V[:,:9]*U;assert K.T*L==1
p=json.load(gzip.open('campaign-code/theory412/integral-history/q8-quotient-row-v1.json.gz','rt'));G=sorted({r['left']for r in q['actual_Q8_pair_words']});e=next(g for g in G if all(mul[g][h]==h for h in G));inv={g:next(h for h in G if mul[g][h]==e)for g in G};N=[g for g in G if g!=e];acts={};lower={};defs={}
for g in G:
 C=matrix(ZZ,o['all120actions'][inv[g]]['C2']).T;T=matrix(ZZ,K.solve_right(matrix(ZZ,o['all120actions'][inv[g]]['C2'])*K)).T;defect=C*L-L*T;b=R.T.solve_right(defect);assert R.T*b==defect
 acts[g]=C;lower[g]=b;defs[g]=defect
rows=[]
for r in p['rows']:
 F={tuple(z[:4]):vector(ZZ,z[4])for z in r['normalized_degree4_dual_original9']};B={tuple(z[:3]):vector(ZZ,z[3])for z in r['normalized_degree3_double_filler_original9']};zero=vector(ZZ,9);corrections={};count=0
 for t in product(N,repeat=5):
  fv=lambda a:F.get(a,zero)
  d=acts[t[0]]*L*fv(t[1:])
  for j in range(4):d+=(-1)**(j+1)*L*fv(t[:j]+(mul[t[j]][t[j+1]],)+t[j+2:])
  d-=L*fv(t[:-1]);b=lower[t[0]]*fv(t[1:]);assert R.T*b==d;count+=1
  if b:corrections[str(tuple(map(str,b)))]=corrections.get(str(tuple(map(str,b))),0)+1
 doublecount=0
 for t in product(N,repeat=4):
  bv=lambda a:B.get(a,zero)
  d=acts[t[0]]*L*bv(t[1:])
  for j in range(3):d+=(-1)**(j+1)*L*bv(t[:j]+(mul[t[j]][t[j+1]],)+t[j+2:])
  d+=L*bv(t[:-1]);d-=2*L*F.get(t,zero);assert R.T*(lower[t[0]]*bv(t[1:]))==d;doublecount+=1
 rows.append({'orbit':r['orbit'],'all_actual31_cocycle_defect_checks':count,'all_actual31_double_defect_checks':doublecount,'nonzero_lower_correction_values':corrections})
den=lcm(x.denominator()for b in lower.values()for x in b.list());assert den%2==1
out={'schema':'Theory413ActualQ8FirstLowerRows-v1','status':'PASS','automatic_promotions':0,'original_relation_boundary_shape':list(R.dimensions()),'integral31_cochain_lift':list(map(list,L.rows())),'lower22_correction_matrices':{str(g):[[str(x)for x in row]for row in b.rows()]for g,b in lower.items()},'common_denominator':int(den),'rows':rows,'formula':'For original9dual quotientcochain f, lift ftilde=L f. B_g solves Rtranspose B_g=C2(ginverse)transpose L−L Adual_g. Then δ ftilde=Rtranspose[B_g1 f(g2,...,g5)]. Thedoublefiller satisfies δ(Lb)−2Lf=Rtranspose[B_g1 b(g2,g3,g4)].','scope':'Actual original31relationcochain and22generatorcochain operands overZ[1/15] (reporteddenominator dividesodd torsion). This is valid for2primary extension questions but not an integralglobaltotalcochain claim.','hostile':'Zero lowercorrection fails actual31cochain equations on saved nonzero values. Naive strictquotientdoublecomplex omits section homotopy terms.','remaining':'Nexttotalcorrection must add originalsection/coherent actionhomotopy contribution; totalH6double and periodicorientation stillpending. These explicit firstlowerrows are now supplied, not missing.'}
(D/'q8-lower-row-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0));print('PASS firstactual31/22lowerrows denominator',den)
