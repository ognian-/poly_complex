from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time,hashlib
D=Path(__file__).parent;start=time.time();src=json.load(open('campaign-code/theory393/geometry/tate-chow-quotient-v1.json'))['CM11_2adic_marking'];terms=json.load(open('campaign-code/theory409/geometry/CM11-Bloch-chain-output-v1.json'))['prechain_terms'];M=Integers(8);ZT=matrix(M,src['integral_zeta']);PT=matrix(M,src['precision_rows'][-1]['polarization']);Z=ZT.transpose();P=-PT.inverse();assert P.transpose()==-P and P.det().is_unit() and Z.transpose()*P*Z==P
zp=[Z**j for j in range(10)];triples=list(combinations(range(10),3));rows=[];total=matrix(M,120,20)
for ii,t in enumerate(terms):
 A=sum((M(a)*zp[j]for j,a in enumerate(t['a'])),zero_matrix(M,10));B=sum((M(b)*zp[j]for j,b in enumerate(t['b'])),zero_matrix(M,10));AA=A.transpose()*P*A;BB=B.transpose()*P*B;G=matrix(M,120,20)
 for r,(i,j,k)in enumerate(triples):
  c1=BB[j,k]*A.column(i)-BB[i,k]*A.column(j)+BB[i,j]*A.column(k)
  c2=AA[i,j]*B.column(k)-AA[i,k]*B.column(j)+AA[j,k]*B.column(i)
  G[r,:10]=(P*c1).row();G[r,10:]=(P*c2).row()
 if A.is_zero()or B.is_zero():assert G.is_zero()
 total+=t['coefficient']*G
 rows.append(dict(term_index=ii,coefficient=t['coefficient'],a=t['a'],b=t['b'],Gysin_dual_H3_matrix_mod8=[list(map(int,r))for r in G],rank_mod2=int(G.change_ring(GF(2)).rank()),collapsed_factor=A.is_zero()or B.is_zero()))
# Independent addmap1,1 formula at actualtarget triples, using exteriorcup directbilinear identity.
first=matrix(M,rows[0]['Gysin_dual_H3_matrix_mod8']);assert first[:,:10]==first[:,10:]
assert any(v not in [0,4]for v in first.list());assert first!=-first
out=dict(schema='Theory418CM11CompactGysin-v1',status='PASS',automatic_promotions=0,receiver='All55actualproper maps tau_ab:C11xC11->J11 in original409orientedprechain and393actualTate2marking',modulus=8,variance=dict(input='Original393Tate-modulebasis',cohomology='Explicitdualbasis ofH1; pullbackA is transpose ofTatemap; cupmatrix is minusinverseofTatepolarization.',Tate_zeta=[list(map(int,r))for r in ZT],Tate_polarization=[list(map(int,r))for r in PT],H1_zeta_pullback=[list(map(int,r))for r in Z],H1_cup=[list(map(int,r))for r in P]),codomain='Dual of wedge3H1(J11), equivalently H7(J11)(4) after retainedPoincaredualityorientation; noH3/H7Lefschetzidentification.',source='H1(C11xC11) compactcohomology, twentycoordinates; this is NOT the openKummerlogclass.',target_triples=triples,rows=rows,sum_same_compact_input=[list(map(int,r))for r in total],sum_rank_mod2=int(total.change_ring(GF(2)).rank()),independent_first_term_factor_exchange=True,orientation_reverse_distinct=True,missing_producer='The55oriented residue-compatible Kummer/Bockstein cochains on the resolved open carriers, including localization-boundary nullhomotopies and their normalization; compactH1operators alone cannot be applied to dlog(xP−xQ).',D_value_computed=False,original_integral_preimage_computed=False,seconds=time.time()-start)
(D/'CM11-compact-Gysin-output-v1.json').write_text(json.dumps(out,indent=1,default=int)+'\n');print('PASS55compactGysinoperators; mod2ranks',sorted(set(r['rank_mod2']for r in rows)),'sumrank',total.change_ring(GF(2)).rank(),time.time()-start)
