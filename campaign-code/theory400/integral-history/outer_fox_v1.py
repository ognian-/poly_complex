"""Original 22-generator outer words and 31 actual relation-disk chains."""
from pathlib import Path
from collections import Counter,deque
from fractions import Fraction as Q
import json,gzip
D=Path(__file__).parent
# Reconstruct the literal original Schreier free bases; these are necessary operands.
s=Path('campaign-code/theory397/integral-history/sinteger_relators_v1.py').read_text()
s=s[:s.index('rows=[];exponents=[]')].replace("s=Path(D/'sinteger_module_v1.py').read_text()", "s=Path('campaign-code/theory397/integral-history/sinteger_module_v1.py').read_text()")
ns={'__file__':__file__};exec(s,ns)
GW,HW,GT,HT,op,perms,obase,base,factor,freeword=[ns[k]for k in ['GW','HW','GT','HT','op','perms','obase','base','factor','freeword']]
# Exact matrix group-ring operations use fractions, so coefficient keys never alias.
s=Path('campaign-code/theory399/integral-history/unaugmented_fox_v1.py').read_text();fx={'__file__':__file__};exec(s[:s.index('old=json.load')],fx)
mul,inv,ev,fox,plus,times,single,conj,I,S,U=[fx[k]for k in ['mul','inv','ev','fox','plus','times','single','conj','I','S','U']]
def red(w):
 z=[]
 for a in w:
  if z and z[-1]==-a:z.pop()
  else:z.append(a)
 return z
def wi(w):return[-a for a in w[::-1]]
def subst(w,images):return red([b for a in w for b in(images[a-1]if a>0 else wi(images[-a-1]))])
def edgeword(w):
 ends,paths,tree,non=HT;idx={e:i+1 for i,e in enumerate(non)};half=[];e=base
 for a in w:
  j=perms[a][e];sg=-1 if abs(a)==1 else 1
  for v,c in[(e,sg),(j,-sg)]:
   if v not in tree:half.append((idx[v],c))
  e=j
 assert e==base;out=[];k=0
 while k<len(half):
  v=half[k][0];c=0
  while k<len(half)and half[k][0]==v:c+=half[k][1];k+=1
  assert c%2==0;out += [v if c>0 else-v]*(abs(c)//2)
 return red(out)
old=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'))
A=[ev(w,[S,U])for w in GW];G=A+[(g[0],Q(g[1],2),2*g[2],g[3])for g in A]
factor0=factor
def factor(g):
 assert all(Q(v).denominator==1 for v in g)
 return factor0(tuple(int(v)for v in g))
LL=[r['left_vertex_word']for r in old['relators']];RR=[[a+11 if a>0 else a-11 for a in r['right_vertex_word']]for r in old['relators']];rels=[r['amalgam_relator']for r in old['relators']]
assert all(ev(w,G)==I for w in rels)
# Gamma5 reduction mod2 is onto, so a literal A-word corrects each section lift.
m2=lambda a:tuple(int(v)%2 for v in a)
correction={m2(I):[]};q=deque([m2(I)])
while q:
 k=q.popleft();w=correction[k]
 for j in range(1,12):
  nw=w+[j];kk=m2(ev(nw,A))
  if kk not in correction:correction[kk]=nw;q.append(kk)
assert len(correction)==6
section=json.load(open('campaign-code/theory399/integral-history/unaugmented-fox-and-associator-v1.json'))['quotient_section']
rows=[];chainchecks=0;Dfox=[fox(w,G)[1]for w in rels]
for qi,(g,ss) in enumerate(section):
 sm=tuple(map(Q,ss));nw=correction[m2(sm)];n=ev(nw,A);h=mul(inv(n),sm);assert h[2]%2==0
 images=[freeword(factor(conj(sm,a)))for a in A]
 for b in G[11:]:
  z=conj(h,b);zz=(z[0],2*z[1],z[2]/2,z[3]);assert all(v.denominator==1 if isinstance(v,Q)else True for v in zz)
  fw=freeword(factor(zz));images.append(red(nw+[a+11 if a>0 else a-11 for a in fw]+wi(nw)))
 assert all(ev(w,G)==conj(sm,x)for w,x in zip(images,G))
 fillers=[]
 for j,ew in enumerate(HW):
  e=ev(ew,[S,U]);z=conj(h,e);assert z[2]%2==0
  ewords=edgeword(factor(z));assert ev(subst(ewords,LL),G)==z
  target=red(nw+subst(ewords,LL)+wi(subst(ewords,RR))+wi(nw))
  actual=subst(rels[j],images);assert target==actual,(qi,j,'free disk boundary mismatch')
  pref=[];cells=[];C=[Counter()for _ in rels]
  for a in ewords:
   k=abs(a)-1;cw=nw+pref+(wi(LL[k])if a<0 else[]);coef=1 if a>0 else-1;cm=ev(cw,G)
   C[k]=plus(C[k],Counter({cm:coef}));cells.append({'relation':k,'orientation':coef,'conjugating_word':red(cw)})
   pref=red(pref+(RR[k]if a>0 else wi(RR[k])))
  # Full unaugmented Fox equation: the substituted disk's Fox row equals C*D.
  actualfox=fox(actual,G)[1]
  for i in range(22):
   rhs=Counter()
   for k in range(31):
    if C[k]:rhs=plus(rhs,times(C[k],Dfox[k][i]))
   assert actualfox[i]==rhs,(qi,j,i);chainchecks+=1
  fillers.append({'original_relation':j,'edge_free_word':ewords,'oriented_relation_disks':cells,'C2_coefficients':[[(list(map(str,m)),v)for m,v in sorted(c.items())]for c in C]})
 rows.append({'quotient_matrix':g,'section_lift':ss,'correction_A_word':nw,'edge_normalizer':list(map(str,h)),'outer22words':images,'relation31fillers':fillers})
 print('section',qi,'lengths',sum(map(len,images)),'diskcells',sum(len(c['oriented_relation_disks'])for c in fillers),flush=True)
out={'schema':'Theory400OriginalOuterFoxAndDisks-v1','outer_actions':rows,'all120actions':len(rows)==120,'actual_original_generators':list(map(lambda a:list(map(str,a)),G)),'unaugmented_Fox_identities':chainchecks,'C2_identity':'Fox(phi_s(r_j))=sum_k C2[j,k] Fox(r_k), and Fox(phi_s(r_j))=phi_s(Fox(r_j))*Fox(phi_s(x_i)) by the literal Fox chain rule.','coherence_guard':'These are all120 outer cellular maps with explicit relation-disk expressions. Composition homotopies on the original presentation and transport through integral Smith SDR remain additional data; a list of maps is not a strict action.','automatic_promotions':0}
(D/'outer-fox-and-relation-disks-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0))
print('DONE',chainchecks,flush=True)
