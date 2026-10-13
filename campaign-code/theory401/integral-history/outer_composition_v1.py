"""Actual section-defect disks in the original arithmetic amalgam, before augmentation."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[];chainchecks=0')],ns)
for k in ['mul','inv','ev','fox','plus','times','I','S','U','red','wi','subst','edgeword','factor','freeword','G','LL','RR','rels']:globals()[k]=ns[k]
data=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));acts=data['outer_actions'];by={tuple(a['quotient_matrix']):a for a in acts}
Dfox=[fox(w,G)[1]for w in rels]
def mod5(m):return tuple(int(q)%5 for q in m)
def syllables(w):
 out=[]
 for a in w:
  b=int(abs(a)>11)
  if not out or out[-1][0]!=b:out.append([b,[a]])
  else:out[-1][1].append(a)
 return out
def reduce_disk(word):
 w=red(word);assert ev(w,G)==I;steps=[];C=[Counter()for _ in range(31)]
 while w:
  sy=syllables(w);chosen=None;offset=0
  for side,block in sy:
   m=ev(block,G)
   if all(Q(v).denominator==1 for v in m) and m[2]%2==0:
    chosen=(offset,side,block,m);break
   offset+=len(block)
  assert chosen is not None,('amalgam normal form failed',len(w))
  start,side,block,m=chosen;ew=edgeword(factor(m));aw=red(subst(ew,LL));bw=red(subst(ew,RR));before=aw if side==0 else bw;after=bw if side==0 else aw
  assert before==block
  prefix=w[:start];pref=[];local=[]
  for a in ew:
   k=abs(a)-1;conjugator=prefix+pref+(wi(LL[k])if a<0 else[]);coef=1 if a>0 else-1
   local.append((k,coef,red(conjugator)));pref=red(pref+(RR[k]if a>0 else wi(RR[k])))
  if side==1:local=[(k,-c,z)for k,c,z in reversed(local)]
  # Each sequence is the old block followed by the inverse replacement.
  check=[]
  for k,c,z in local:check+=z+(rels[k]if c==1 else wi(rels[k]))+wi(z);C[k]=plus(C[k],Counter({ev(z,G):c}))
  assert red(check)==red(prefix+before+wi(after)+wi(prefix))
  nw=red(prefix+after+w[start+len(block):]);steps.append({'side':side,'prefix':prefix,'before':before,'after':after,'edge_word':ew,'oriented_disks':[[k,c,z]for k,c,z in local]});w=nw
  assert len(steps)<1000
 return steps,C
pairs=[]
# Both orientations of two quotient generators are genuine next composition tests.
qs=[mod5(S),mod5(U),mod5(inv(S)),mod5(inv(U))];qs=list(dict.fromkeys(qs))
for ai,a in enumerate(acts):
 for q in qs:
  b=by[q];sm=tuple(map(Q,a['section_lift']));tm=tuple(map(Q,b['section_lift']));c=by[mod5(mul(sm,tm))];cm=tuple(map(Q,c['section_lift']));defect=mul(mul(sm,tm),inv(cm));cw=freeword(factor(defect));assert ev(cw,G)==defect
  rows=[]
  for j in range(22):
   lhs=subst(b['outer22words'][j],a['outer22words']);rhs=red(cw+c['outer22words'][j]+wi(cw));word=red(lhs+wi(rhs));steps,C=reduce_disk(word)
   F=fox(word,G)[1]
   for i in range(22):
    z=Counter()
    for k in range(31):
     if C[k]:z=plus(z,times(C[k],Dfox[k][i]))
    assert z==F[i]
   rows.append({'generator':j,'difference_word':word,'steps':steps,'C2_coefficients':[[(list(map(str,m)),v)for m,v in sorted(z.items())]for z in C]})
  pairs.append({'left':a['quotient_matrix'],'right':b['quotient_matrix'],'product':c['quotient_matrix'],'defect_A_word':cw,'generator_homotopies':rows})
 print(ai,'pairs',len(pairs),flush=True)
out={'schema':'Theory401UnaugmentedSectionDefectDisks-v1','section_pairs':len(pairs),'generator_word_comparisons':len(pairs)*22,'unaugmented_Fox_identities':len(pairs)*22*22,'pairs':pairs,'convention':'phi_s phi_t = inner(s t section(st)^-1) phi_st up to the displayed actual 2-cell maps on every original generator. The section defect is an actual A-word.','guard':'These based homotopies extend across the 1-skeleton. Extension over original 2-cells and triple coherence require a compatible 3-dimensional comparison; not established by word disks or their Fox identities. This is not all 14400 pairs.','automatic_promotions':0}
(D/'outer-composition-disks-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('DONE',out['section_pairs'],out['unaugmented_Fox_identities'],flush=True)
