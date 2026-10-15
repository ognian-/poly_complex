from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[];chainchecks=0')],ns)
red,wi,subst,ev,G,I,LL,RR,rels,edgeword,factor=[ns[k]for k in ['red','wi','subst','ev','G','I','LL','RR','rels','edgeword','factor']]
q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));act=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));Gs=sorted({r['left']for r in q['actual_Q8_pair_words']});mul=q['quotient_multiplication'];c={(r['left'],r['right']):r['actual_N_word']for r in q['actual_Q8_pair_words']};im={g:act['outer_actions'][g]['outer22words']for g in Gs}
def blocks(w):
 out=[]
 for a in w:
  side=int(abs(a)>11)
  if not out or side!=out[-1][0]:out.append([side,[]])
  out[-1][1].append(a)
 return out

def fill(word):
 original=red(word);w=original;cells=[];steps=0
 while w:
  bs=blocks(w)
  assert len(bs)>1,('nontrivialfreeword',w)
  hit=None
  for k,(side,z)in enumerate(bs):
   m=ev(z,G)
   inedge=(m[1].denominator==1 and m[2].denominator==1 and m[2]%2==0)
   if inedge:hit=(k,side,z,m);break
  assert hit is not None,('Brittonreductionfailure',w)
  k,side,z,m=hit;ew=edgeword(factor(m));wa=subst(ew,LL);wb=subst(ew,RR);assert z==(wb if side else wa)
  pref=[];part=[]
  for a in ew:
   j=abs(a)-1;cw=red(pref+(wi(LL[j])if a<0 else[]));part.append({'relation':j,'orientation':1 if a>0 else-1,'conjugating_word':cw});pref=red(pref+(RR[j]if a>0 else wi(RR[j])))
  if side:part=[dict(z,orientation=-z['orientation'])for z in part[::-1]]
  before=red([a for _,b in bs[:k]for a in b]);after=[a for _,b in bs[k+1:]for a in b]
  cells.extend([dict(z,conjugating_word=red(before+z['conjugating_word']))for z in part]);w=red(before+(wa if side else wb)+after);steps+=1
  assert steps<1000
 rebuilt=[]
 for z in cells:
  rr=rels[z['relation']];rebuilt=red(rebuilt+z['conjugating_word']+(rr if z['orientation']>0 else wi(rr))+wi(z['conjugating_word']))
 assert rebuilt==original
 return cells,steps
rows=[];free=0;cellcount=0
for g,h in product(Gs,repeat=2):
 gh=mul[g][h];cc=c[g,h];rr=[]
 for j in range(22):
  left=subst(im[h][j],im[g]);right=red(cc+im[gh][j]+wi(cc));w=red(left+wi(right));assert ev(w,G)==I
  if not w:free+=1
  cells,steps=fill(w);cellcount+=len(cells);rr.append({'edge':j+1,'boundary_free_word':w,'oriented_original31_disks':cells,'amalgam_steps':steps})
 rows.append({'pair':[g,h],'product':gh,'basepoint_track':cc,'all22_edge_homotopies':rr});print('pair',g,h,'disks',sum(len(x['oriented_original31_disks'])for x in rr),flush=True)
out={'schema':'Theory416ActualQ8PairEdgeDisks-v1','status':'PASS','automatic_promotions':0,'actual_receiver':'Original22generator31relatoramalgamK(N,1), actualQ8sections/outermaps','pairs':rows,'edge_count':64*22,'freely_trivial_edges':free,'total_original_relation_disks':cellcount,'exact_certificate':'Each actualpair edgecoherenceboundary is exactlythefreegroup product ofsaved conjugates of original31relators with orientations±1. Matrixequalityonlyselects amalgamreduction; literalwordequalityverifies everycertificate.','face_scope':'Actualdiskmaps andtheseedgehomotopies determinea2sphereforeach originalface. Contractibilityofuniversalcover givesanextension, butexplicitcellular/barprojectionsofthose64*31facecoherencesandrow0totalcomplexsigns are notcomputedhere.','hostile':'Zeroedgefillersfail fornonfreelytrivialboundaries; sectionwordtrianglesalone didnot supply these1408edgehomotopies.','remaining':'Transportdiskcertificatesandactual31facecoherenceinto fullunaugmentedgroup-ring chainhomotopy, fixperiodicQ8totaldifferent conventions, computeoriginalrow0/doubleddegree6andtotalH6.'}
(D/'q8-pair-edge-disks-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=str)+'\n').encode(),mtime=0));print('PASS all1408actualpair edgewordfillings; disks',cellcount,'freelyzero',free)
