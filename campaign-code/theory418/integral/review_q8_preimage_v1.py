from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
m=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));a=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));rels=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'))['relators'];labels=sorted(map(int,m['right_representation']));e,z=m['original_identity_label'],m['original_central_minus1_label'];sec=[s for s in labels if s not in[e,z]];offset={s:176+8*i for i,s in enumerate(sec)};rho={s:matrix(ZZ,m['right_representation'][str(s)]).inverse().T for s in labels};rows=[]
def nword(w,k):
 bits=0
 for j in w:bits^=1<<(8*(abs(j)-1)+k)
 return bits
def block(M,k,off):return sum((int(M[k,j])%2)<< (off+j)for j in range(8))
def secone(s,k):return 0 if s in[e,z]else 1<<(offset[s]+k)
for rr in rels:
 for k in range(8):rows.append(nword(rr['amalgam_relator'],k))
for s in labels:
 for j,w in enumerate(a['outer_actions'][s]['outer22words']):
  for k in range(8):rows.append(block(rho[s],k,8*j)^nword(w,k))
for rr in q['actual_Q8_pair_words']:
 l,r,c=rr['left'],rr['right'],rr['product']
 for k in range(8):rows.append(secone(l,k)^(0 if r in[e,z]else block(rho[l],k,offset[r]))^secone(c,k)^nword(rr['actual_N_word'],k))
def rank(vs):
 piv={}
 for x in vs:
  while x:
   j=x.bit_length()-1
   if j not in piv:piv[j]=x;break
   x^=piv[j]
 return len(piv)
# D0 columns encoded as vectors in224bits.
cobs=[]
for j in range(8):
 bits=0
 for s in sec:
  for k in range(8):bits^=((int(rho[s][k,j])-(k==j))%2)<<(offset[s]+k)
 cobs.append(bits)
assert all((rr&b).bit_count()%2==0 for rr in rows for b in cobs)
root=json.load(open('campaign-code/theory418/root/marking/q8-preimage-h2-output-v1.json'));rr=rank(rows);bb=rank(cobs);assert [len(rows),rr,bb,224-rr-bb]==[2168,216,4,4]
reps=[sum(int(x)<<i for i,x in enumerate(v))for v in root['cocycle_representatives']];assert all((rrr&r).bit_count()%2==0 for rrr in rows for r in reps);assert rank(cobs+reps)==8
out=dict(schema='Theory418IndependentQ8CentralExtensionReview-v1',status='PASS',automatic_promotions=0,construction='Independentbitpackedcrossedhomomorphismrowsfromoriginalpresentation/action/factorwords; XORGaussianelimination, noSagematrixrankusedforH1',rows=len(rows),variables=224,relationrank=rr,coboundaryrank=bb,H1dimension=4,root_representatives_independently_checked=True,spectral_sequence_review='ForcentralC2signmodule M torsionfree,H_even=0inclH0,H_odd=M2. Totaldegree2only(1,1). d2outtargetq0zero, higheroutnegativeq,incomingnegativep. ThusH2(G,M) is exactly H1(G/C2,M2); nohiddenextension sinceonegradedpiece.',scope='FullactualrestrictedQ8preimageH2=(Z/2)^4. DoesnotcomputehigherperiodicH6,coefficientone,full120action,cellularcupororiginaldeRhammarking.')
(D/'review-q8-preimage-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independentbitmatrixQ8',rr,bb,flush=True)
