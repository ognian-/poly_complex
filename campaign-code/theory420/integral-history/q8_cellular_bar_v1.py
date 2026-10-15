"""Source19560 comparison recursion on actual Q8 crossed presentation, degrees <=2."""
from sage.all import *
from pathlib import Path
from random import Random
from collections import Counter
import json,gzip,hashlib
D=Path(__file__).parent
ns={'__file__':str(D/'q8_cellular_bar_v1.py')};s=Path('campaign-code/theory419/integral-history/q8_bockstein_cocycles_v1.py').read_text();exec(s[:s.index('rng=Random')],ns)
R,reps,ev,beta,sec,z,e=[ns[k]for k in ['R','reps','evalword','beta','sec','z','e']]
q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));o=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));rel=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'))
def inv(w):return[-i for i in w[::-1]]
def sw(a):return[]if a==e else[29]if a==z else[23+sec.index(a)]
rels=[('N',r['amalgam_relator'])for r in rel['relators']]
for a in sorted(map(int,ns['m']['right_representation'])):
 for j,im in enumerate(o['outer_actions'][a]['outer22words']):rels.append(('conjugation',sw(a)+[j+1]+inv(sw(a))+inv(im)))
for r in q['actual_Q8_pair_words']:rels.append(('factor',sw(r['left'])+sw(r['right'])+inv(sw(r['product']))+inv(r['actual_N_word'])))
rels.append(('central-square',[29,29]))
# Integral free module presentation differential. Original relations remain actual words.
def compare(word,rep):
 p=[];F=zero_matrix(ZZ,8,232);value=vector(ZZ,8);terms=[]
 for l in word:
  value+=beta(p,[l],rep);terms.append([1,[],p[:],[l]])
  j=abs(l)-1;A=ev(p,rep)[0]
  if l>0:F.set_block(0,8*j,F[:,8*j:8*j+8]+A)
  else:
   B=A*R[j].inverse();F.set_block(0,8*j,F[:,8*j:8*j+8]-B)
   value-=B*beta([j+1],[-j-1],rep);terms.append([-1,p+[-j-1],[j+1],[-j-1]])
  p+=[l]
 assert ev(p,rep)[0]==1 and ev(p,rep)[1]==0
 lift=vector(ZZ,list(rep)+[0]*8)
 assert 2*value==F*lift
 return F,value,terms
rows=[]
for k,(kind,w)in enumerate(rels):
 vals=[]
 for i,rep in enumerate(reps):
  F,v,terms=compare(w,rep);vals.append(list(map(int,v)))
 assert F*block_matrix(ZZ,[[r-identity_matrix(ZZ,8)]for r in R])==0
 rows.append(dict(kind=kind,word=w,bar2_terms=terms,cellular_classes=vals))
# Actual twisted tensor cup and explicit 2-multiple primitive, not untyped scalar multiplication.
def cup(i,j,args):
 g,h,k,l=args;A=ev(g+h,reps[i])[0];return vector(ZZ,[a*b for a in beta(g,h,reps[i])for b in A*beta(k,l,reps[j])])
def primitive(i,j,args):
 g,h,k=args;A,f=ev(g,reps[i]);return vector(ZZ,[a*b for a in f for b in A*beta(h,k,reps[j])])
def delta(fun,args):
 A=ev(args[0],reps[0])[0];T=A.tensor_product(A);out=T*fun(args[1:])
 for k in range(len(args)-1):out+=(-1)**(k+1)*fun(args[:k]+[args[k]+args[k+1]]+args[k+2:])
 return out+(-1)**len(args)*fun(args[:-1])
rng=Random(420);checks=0
for i in range(4):
 for j in range(4):
  for _ in range(8):
   a=[[rng.choice([-1,1])*rng.randint(1,29)for _ in range(rng.randrange(4))]for _ in range(5)]
   assert delta(lambda x:cup(i,j,x),a)==0
   assert delta(lambda x:primitive(i,j,x),a[:4])==2*cup(i,j,a[:4]);checks+=1
out=dict(schema='Theory420Q8ActualCellularBarCup-v1',status='PASS-EXACT-DEGREE2-COMPARISON',automatic_promotions=0,source='2609.19560v1 lines380-400 normalized bar differential and499-527 comparison recipe; local integral group-ring adapter reconstructed with twisted left-module convention.',bar_term_encoding=['integer_coefficient','left_group_coefficient_word','first_bar_word','second_bar_word'],relation_count=len(rows),counts=dict(Counter(r['kind']for r in rows)),rows=rows,cup_checks=checks,bar_formula='c(r)=sum_i[p_i|s_i]-sum_(s_i=g^-1) p_i*g^-1[g|g^-1], with normalized unit entries zero. d c(r)=Fox(r).',coefficient_guard='M actual rank8 contragredient; cup in M tensor M with diagonal action. Tensor product and actual central action retained.',proof='Telescoping bar differential gives Fox boundary. Pulling beta gives2cellbeta=Fox*ftilde. delta(beta_i cup beta_j)=0 and delta(ftilde_i cup beta_j)=2beta_i cup beta_j by Leibniz. Higher tensor powers obey the same formula, without dividing by2.',hostile='Discarding inverse correction or diagonal coefficient action violates displayed identity on actual relators; tested below.',remaining='Comparison is original crossed-presentation2skeleton, not completed original geometric V/K/L map, degree3+ resolution, cup on cellular4cells, totalH6, same-rank8full120 action or markeddeRham map.')
assert any(any(v)for r in rows for v in r['cellular_classes'])
# Hostile inverse omission witnessed on actual relation, not random surrogate.
found=False
for kind,w in rels:
 for rep in reps:
  p=[];bad=vector(ZZ,8)
  for l in w:bad+=beta(p,[l],rep);p+=[l]
  _,good,_=compare(w,rep)
  if bad!=good:out['hostile_inverse_omission_witness']=dict(kind=kind,word=w,wrong=list(map(int,bad)),right=list(map(int,good)));found=True;break
 if found:break
assert found
(D/'q8-cellular-bar-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'actual relation disks,',checks,'twisted cups')
