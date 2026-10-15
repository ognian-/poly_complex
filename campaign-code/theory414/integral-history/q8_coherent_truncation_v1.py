from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
old=json.load(gzip.open('campaign-code/theory413/integral-history/q8-lower-row-v1.json.gz','rt'));act=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));mul=q['quotient_multiplication'];G=sorted({r['left']for r in q['actual_Q8_pair_words']});e=next(g for g in G if all(mul[g][h]==h for h in G));inv={g:next(h for h in G if mul[g][h]==e)for g in G};R=matrix(QQ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);d=R.T;K=matrix(ZZ,R).right_kernel_matrix().T;L=matrix(QQ,old['integral31_cochain_lift']);B={int(g):matrix(QQ,b)for g,b in old['lower22_correction_matrices'].items()};A={};C={};T={};H={}
for g in G:
 A[g]=matrix(QQ,act['all120actions'][inv[g]]['C2']).T;C[g]=matrix(QQ,act['all120actions'][inv[g]]['C1']).T;T[g]=K.T*A[g]*L
 assert A[g]*d==d*C[g] and A[g]*L-L*T[g]==d*B[g]
for g in G:
 for h in G:
  gh=mul[g][h];H[g,h]=d.solve_right(A[g]*A[h]-A[gh])
  assert H[g,h]*d==C[g]*C[h]-C[gh]
  assert C[g]*B[h]-B[gh]+B[g]*T[h]==H[g,h]*L
  assert T[g]*T[h]==T[gh]
checks=0
for g in G:
 for h in G:
  for k in G:
   # This is the actual degree -1 action coherence; injectivity of d forces it.
   assert C[g]*H[h,k]-H[mul[g][h],k]+H[g,mul[h][k]]-H[g,h]*A[k]==0;checks+=1
nonzero=[(g,h)for g,h in H if H[g,h]!=0];assert not nonzero
out={'schema':'Theory414ActualQ8CoherentTwoTermLift-v1','status':'PASS','automatic_promotions':0,'coefficient_ring':'Z[1/15]','actual_Q8_indices':G,'identity_index':e,'degree1_rank':22,'degree2_rank':31,'d_injective_rank':int(d.rank()),'common_H_denominator':int(lcm(x.denominator()for z in H.values()for x in z.list())),'pair_count':64,'triple_coherence_count':checks,'nonzero_pair_homotopies':len(nonzero),'pair_homotopies':{str((g,h)):[[str(x)for x in row]for row in H[g,h].rows()]for g,h in H},'formulae':['d H(g,h)=A(g)A(h)-A(gh)','H(g,h)d=C(g)C(h)-C(gh)','C(g)H(h,k)-H(gh,k)+H(g,hk)-H(g,h)A(k)=0','C(g)B(h)-B(gh)+B(g)T(h)=H(g,h)L'],'new_lift':'For both retained Q8 4-cocycles f, the pair (Lf, B(g1)f(g2,...,g5)) satisfies the two-row twisted total equations: delta Lf=d G; delta G=H(g1,g2)L f(g3,...,g6). Every H(g,h) is zero on this actual Q8 augmented two-term receiver, so delta G=0: the saved nonzero B firstlowerrows already close this two-row total complex. The same formulas applied to the retained doubled fillers give a two-term doubled filling.','proof_boundary':'This is a coherent action on the actual cochain truncation C1->C2, reconstructed from the saved actual matrices. It does not identify its extension to C0 with the original nonabelian section nerve. An additional degree -2 / degree-zero transgression component can remain in the original total complex.','hostile':{'strict_Q8_pair_action_verified':True,'actual_all_pair_defects_zero':True,'nonsplit_section_implies_nonstrict_augmented_matrices_rejected':True},'remaining':'Compute the original section track contribution to C0 (the degree-three transfer H2->H0) and compare this truncation with the actual nerve-to-cellular total complex before claiming original total H6 or periodic orientation.'}
assert 15**10%out['common_H_denominator']==0
(D/'q8-coherent-truncation-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0));print('PASS Q8 actual 64 pair homotopies,512 coherence, Hden',out['common_H_denominator'],'nonzero',len(nonzero))
