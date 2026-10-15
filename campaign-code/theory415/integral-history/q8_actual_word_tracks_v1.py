from pathlib import Path
from itertools import product as iproduct
from sage.all import *
import json,gzip
D=Path(__file__).parent
q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));act=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));low=json.load(gzip.open('campaign-code/theory413/integral-history/q8-lower-row-v1.json.gz','rt'));G=sorted({r['left']for r in q['actual_Q8_pair_words']});mul=q['quotient_multiplication'];c={(r['left'],r['right']):r['actual_N_word'] for r in q['actual_Q8_pair_words']};images={g:act['outer_actions'][g]['outer22words'] for g in G}
def red(w):
 z=[]
 for a in w:
  if z and z[-1]==-a:z.pop()
  else:z.append(a)
 return z
def wi(w):return[-a for a in w[::-1]]
def subst(w,im):return red([x for a in w for x in (im[a-1] if a>0 else wi(im[-a-1]))])
checks=[]
for g,h,k in iproduct(G,repeat=3):
 left=red(c[g,h]+c[mul[g][h],k]);right=red(subst(c[h,k],images[g])+c[g,mul[h][k]])
 assert left==right and all(abs(a)<=11 for a in left+right)
 checks.append({'triple':[g,h,k],'same_A_free_word':left})
B={int(g):matrix(QQ,b)for g,b in low['lower22_correction_matrices'].items()};contractions=[]
for g,h,k in iproduct(G,repeat=3):
 v=vector(QQ,[c[g,h].count(j)-c[g,h].count(-j) for j in range(1,23)]);z=v*B[k]
 if z:contractions.append({'triple':[g,h,k],'c_dot_B':list(map(str,z))})
assert contractions
out={'schema':'Theory415ActualQ8FreeGraphSectionCoherence-v1','status':'PASS','automatic_promotions':0,'exact_triple_word_checks':checks,'all512_equal_in_original_A_free_group':True,'geometric_scope':'All retained basepoint coherence triangles freely cancel in the original A rose, so those particular triangles admit one-dimensional fillings and zero augmented C2 chain. This identifies the C0 triangle, not the entire pair-track homotopy on all22edges and31faces.','nonzero_section_B_contractions':contractions,'nonzero_contraction_count':len(contractions),'hostile':'The actual C0 tracks do not vanish on the previously constructed B corrections:168 pair/third-index contractions are nonzero. A naive two-row zero extension is not justified. This tensor is a diagnostic; signs, inverse-action transports and the full total-differential convention still must be matched before calling it the actual degree7 obstruction.','remaining':'Build the complete original pair-track homotopy on edges and faces, fix the total-complex convention, then evaluate and fill its row0 cochain and doubled degree6 class. The original totalH6 remains uncomputed.'}
(D/'q8-actual-word-tracks-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0));print('PASS512 actual free-word coherence triangles; nonzero cB contractions',len(contractions))
