"""Integral unit-edge cancellation replacesfield inverses by explicit guardedMorse moves."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
z=json.load(gzip.open('campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz','rt'));M={int(k):matrix(ZZ,*v['shape'],{(i,j):a for i,j,a in v['entries']})for k,v in z['maps'].items()};d4,d5,d6=[M[i]for i in[4,5,6]];assert d4*d5==0 and d5*d6==0
def split(A):
 A=matrix(ZZ,A);U=identity_matrix(ZZ,A.nrows());V=identity_matrix(ZZ,A.ncols());pivs=[];k=0
 while k<min(A.dimensions()):
  cand=next(((i,j)for(i,j),a in A.dict().items()if i>=k and j>=k and abs(a)==1),None)
  if cand is None:break
  i,j=cand;sg=A[i,j];A.swap_rows(k,i);U.swap_rows(k,i);A.swap_columns(k,j);V.swap_columns(k,j)
  if A[k,k]==-1:A.rescale_row(k,-1);U.rescale_row(k,-1)
  for i in A.column(k).nonzero_positions():
   if i!=k:a=A[i,k];A.add_multiple_of_row(i,k,-a);U.add_multiple_of_row(i,k,-a)
  for j in A.row(k).nonzero_positions():
   if j!=k:a=A[k,j];A.add_multiple_of_column(j,k,-a);V.add_multiple_of_column(j,k,-a)
  pivs.append([int(cand[0]),int(cand[1]),int(sg)]);k+=1
 return A,U,V,pivs
S,U,V,piv6=split(d6);assert S==U*d6*V
if len(piv6)!=d6.ncols():
 out=dict(status='BOUNDED-UNIT-MORSE-STALL',stage=6,units=len(piv6),remaining_shape=[d6.nrows()-len(piv6),d6.ncols()-len(piv6)],remaining_nonzero=sorted(set(map(abs,S[len(piv6):,len(piv6):].list()))))
else:
 h5=V*S.T*U;assert h5*d6==1;P5=identity_matrix(ZZ,d5.ncols())-d6*h5
 S5,U5,V5,piv5=split(d5);assert S5==U5*d5*V5
 residue=S5[len(piv5):,len(piv5):]
 if residue!=0:
  invs=[int(abs(a))for a in residue.smith_form(transformation=False).diagonal()if a]
  out=dict(schema='Theory420SignedMorseGreedyObstruction-v1',status='BOUNDED-GREEDY-UNIT-MORSE-STALL-NOT-HOMOLOGY-OBSTRUCTION',automatic_promotions=0,strand=21,pivot_count6=len(piv6),pivot_count5=len(piv5),residual_shape=list(residue.dimensions()),residual_nonzero_entries=sorted(set(int(a)for a in residue.list()if a)),residual_Smith_invariants=invs,all_residual_Smith_units=all(a==1 for a in invs),pivot_trace6=piv6,pivot_trace5=piv5,proof='Everygreedypivotisunimodular. ResiduehasnounitentriesbutitsSmithinvariantsareunits, sounimodularcombinationsremainpossible. Sourceunitmatchingalonewiththispivotorderdoesnotextractauniformcombinatorialcontractor; inheritedexactnessand419homotopiesremaincompletedinputs.',remaining='Findlookahead/EuclideanmodulematchingorpreserveanexplicitintegralbasischangebeforeMorsecontraction; arbitrarystrand22constructionisaseparateongoingattempt.',source='2609.19560v1 unitmatching380-490 andcomparison499-527; faithfulintegralityguardrejectsinvertingnonunits.')
  (D/'signed-morse21-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('BOUNDEDSTALL',len(piv5),residue.dimensions(),invs,flush=True);raise SystemExit(0)
 inv=zero_matrix(ZZ,S5.ncols(),S5.nrows())
 for i in range(len(piv5)):inv[i,i]=1
 h4=P5*V5*inv*U5;assert d6*h5+h4*d5==1 and h5*h4==0
 K=d4.right_kernel_matrix().T;assert d5*h4*K==K
 def pack(A):return dict(shape=list(A.dimensions()),entries=[[int(i),int(j),int(a)]for(i,j),a in A.dict().items()])
 (D/'signed-morse21-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(strand=21,d4=pack(d4),d5=pack(d5),d6=pack(d6),h4=pack(h4),h5=pack(h5))).encode(),mtime=0))
 out=dict(status='PASS-EXACT-UNIT-MORSE-CONTRACTION',strand=21,unit_pivots6=piv6,unit_pivots5=piv5,homotopy_identities=['h5d6=I','d6h5+h4d5=I','d5h4=I onkerd4','h5h4=0'],dimensions=[list(A.dimensions())for A in[d4,d5,d6]])
 # Actualchangedvalidintegralcyclesandcoherentchainhomotopywhenfactor2mustnotbe inverted.
 x=vector(ZZ,[i%11-5 for i in range(d5.ncols())]);c=d5*x;assert d5*h4*c==c
 y=vector(ZZ,[i%5-2 for i in range(d6.ncols())]);assert h5*(d6*y)==y
 hostile=2*identity_matrix(ZZ,3);Z,_,_,pp=split(hostile);assert not pp and Z==hostile
 out.update(changed_cycle_filled=True,nonunit_guard_rejected=True)
out.update(schema='Theory420SignedSourceMorseContraction-v1',automatic_promotions=0,source='2609.19560v1 unitmatching/barMorse380-490 andweakcontraction499-527; sourcefield assumption replacedbyactualunitpivot guards overZ.',new_mechanism='Constructiveunit-edgeGaussian/Morse eliminationwithsavedpivots; allmovesareunimodular andrecorded. This producesprimitivehomotopies fromactualsignedmaps withoutassuming rationalacyclicity orusingnonunitdivision.',remaining='A bounded21strandcertificate doesnotprovesymbolicuniformH4/H5contractibility; actualPBWsign-preserving modulematchingforarbitrarystrand andoriginalgeometriccupcomparison remain.')
(D/'signed-morse21-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],flush=True)
