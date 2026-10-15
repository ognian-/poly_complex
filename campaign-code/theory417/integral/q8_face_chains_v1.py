from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json,gzip,hashlib
D=Path(__file__).parent
src=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('rows=[];chainchecks=0')],ns)
mul,ev,G,rels,fox,plus,times,conj=[ns[k]for k in ['mul','ev','G','rels','fox','plus','times','conj']]
a=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'))['outer_actions'];p=json.load(gzip.open('campaign-code/theory416/integral/q8-pair-edge-disks-v1.json.gz','rt'));DF=[fox(w,G)[1]for w in rels]
def decode(z):return Counter({tuple(map(Q,m)):v for m,v in z})
def addscaled(dst,src,coef=1):
 for m,v in src.items():
  dst[m]+=coef*v
  if not dst[m]:del dst[m]
def transport(c,s):return Counter({conj(s,m):v for m,v in c.items()})
C2={g:[[decode(c)for c in f['C2_coefficients']]for f in a[g]['relation31fillers']]for g in {z for r in p['pairs']for z in r['pair']}|{r['product']for r in p['pairs']}}
rows=[];bad_zero=0;totalterms=0
for row in p['pairs']:
 g,h=row['pair'];gh=row['product'];sg=tuple(map(Q,a[g]['section_lift']));sh=tuple(map(Q,a[h]['section_lift']));sgh=mul(sg,sh);cm=ev(row['basepoint_track'],G);HH=[]
 for edge in row['all22_edge_homotopies']:
  hs=[Counter()for _ in range(31)]
  for cell in edge['oriented_original31_disks']:hs[cell['relation']][ev(cell['conjugating_word'],G)]+=cell['orientation']
  HH.append([+z-Counter({m:-v for m,v in z.items()if v<0})if False else Counter({m:v for m,v in z.items()if v})for z in hs])
 faces=[]
 for j in range(31):
  lhs=[Counter()for _ in range(31)];rhs=[Counter()for _ in range(31)]
  for k,c in enumerate(C2[h][j]):
   if c:
    tc=transport(c,sg)
    for l,cc in enumerate(C2[g][k]):
     if cc:addscaled(lhs[l],times(tc,cc))
  for l,c in enumerate(C2[gh][j]):addscaled(lhs[l],Counter({mul(cm,m):v for m,v in c.items()}),-1)
  for i,c in enumerate(DF[j]):
   if c:
    tc=transport(c,sgh)
    for l,cc in enumerate(HH[i]):
     if cc:addscaled(rhs[l],times(tc,cc))
  assert lhs==rhs,(g,h,j,'facehomotopy')
  nz=sum(len(z)for z in rhs);totalterms+=nz;bad_zero+=bool(nz)
  payload=[[[list(map(str,m)),v]for m,v in sorted(z.items())]for z in rhs]
  faces.append({'original_relation':j,'nonzero_chain_terms_before_cancellation':nz,'common_unaugmented_chain':payload,'face_residual_zero':True})
 rows.append({'pair':[g,h],'product':gh,'basepoint_track':row['basepoint_track'],'faces':faces});print('PASS pair',g,h,flush=True)
out={'schema':'Theory417ActualQ8UnaugmentedFaceHomotopy-v1','status':'PASS','automatic_promotions':0,'receiver':'Original22generator31relator2dimensional aspherical amalgam complex','formula':'F2−c*phi_gh,2=H1*partial2 with coefficient transport by sigma_g sigma_h, H0=−chain(c), and H1 the actual416 relator-disk chains. In dimension2 the residual is exactlyzero in Z[N]^31.','all64by31_face_checks':64*31,'nonzero_faces_rejecting_zero_edge_homotopy':bad_zero,'total_common_group_ring_terms':totalterms,'pairs':rows,'authority_boundary':'Actual unaugmented cellular chain homotopy through C2; zero residual and injectiveuniversal-cover d2 certify chain-level face coherence. A chosen geometric3ball nullhomotopy and its higher tracks are not encoded by the zeroC3chain.','remaining':'Transport this full original pair chain homotopy into the retained periodicQ8 total-complex convention; compute triplehigher coherence and row0 correction/doubleddegree6. TotalH6 remains uncomputed.'}
(D/'q8-face-chains-v1.json.gz').write_bytes(gzip.compress((json.dumps(out)+'\n').encode(),mtime=0));print('PASS1984actualunaugmentedfaces',bad_zero,totalterms,flush=True)
