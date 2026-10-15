from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent
q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));act=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));R=matrix(QQ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);G=sorted({r['left'] for r in q['actual_Q8_pair_words']});mul=q['quotient_multiplication'];C={g:matrix(QQ,act['all120actions'][g]['C1']) for g in G};A={g:matrix(QQ,act['all120actions'][g]['C2']) for g in G};c={}
for row in q['actual_Q8_pair_words']:
 w=row['actual_N_word'];c[row['left'],row['right']]=vector(QQ,[w.count(j)-w.count(-j) for j in range(1,23)])
# Actual augmented section tracks at the original unique C0 vertex.
assert all(C[g]*C[h]==C[mul[g][h]] and A[g]*A[h]==A[mul[g][h]] for g,h in product(G,repeat=2))
# R has only odd Smith torsion, so this canonical nonequivariant lift keeps the 2-primary question.
S,U,V=matrix(ZZ,R).smith_form();assert all(a!=0 and a%2 for a in S.diagonal())
J=V[:,:22]*diagonal_matrix(QQ,[1/a for a in S.diagonal()])*U;assert R*J==1
t={};ds=[]
for g,h,k in product(G,repeat=3):
 z=C[g]*c[h,k]-c[mul[g][h],k]+c[g,mul[h][k]]-c[g,h]
 t[g,h,k]=J*z;assert R*t[g,h,k]==z
 if z:ds.append([g,h,k,list(map(str,z))])
# The lifted associator need not be a coherent actual nerve lift; its defect lies in H2.
ob=[]
for g,h,k,l in product(G,repeat=4):
 z=A[g]*t[h,k,l]-t[mul[g][h],k,l]+t[g,mul[h][k],l]-t[g,h,mul[k][l]]+t[g,h,k]
 assert R*z==0
 if z:ob.append([g,h,k,l,list(map(str,z))])
out={'schema':'Theory415ActualQ8C0SectionTracks-v1','status':'PASS','automatic_promotions':0,'receiver':'Actual original22-generator31-relator arithmetic N and its saved Q8 section words.','pair_tracks':[[g,h,list(map(str,c[g,h]))] for g,h in product(G,repeat=2)],'nonzero_pair_tracks':sum(bool(z) for z in c.values()),'triple_boundary_defects':ds,'nonzero_triple_boundary_defects':len(ds),'chosen_Smith_lift':[[str(x)for x in r]for r in J.rows()],'chosen_degree2_associator_tracks':[[g,h,k,list(map(str,t[g,h,k]))] for g,h,k in product(G,repeat=3)],'nonzero_fourfold_H2_coherence_defects':len(ob),'fourfold_H2_coherence_defects':ob,'denominator':int(lcm(x.denominator()for z in t.values()for x in z)),'proof_boundary':'C0 section tracks are actual words. Smith lifts solve their actual512triple boundary equations but are a chosen algebraic lift, not identified with the original nerve characteristic disks. All4096fourfold defects are retained in kerR; a nonzero defect forbids claiming a coherent full total complex.','remaining':'Correct the retained H2-valued fourfold defect and identify actual nerve disks, then evaluate the original row0 correction and doubled degree6 class. No totalH6 split follows.'}
(D/'q8-section-tracks-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0));print('PASS actual C0 tracks',out['nonzero_pair_tracks'],'triple defects',len(ds),'fourfold H2 defects',len(ob),'denom',out['denominator'])
