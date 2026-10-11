from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
import gzip,json,runpy
D=Path(__file__).resolve().parent
# Exact full native power2 carries on every actual degree2 cochain coordinate.
A=json.load(gzip.open(D/'character-dga-power-matrices-v1.json.gz','rt'))[0]
def app(M,v):
 out={}
 for i,a in v.items():
  for j,b in M[i]:out[j]=out.get(j,Q())+a*b
 return{k:v for k,v in out.items()if v}
def add(a,b,c=1):
 out=a.copy()
 for i,v in b.items():out[i]=out.get(i,Q())+c*v
 return{k:v for k,v in out.items()if v}
def centered(q):return q-((q+Q(1,2)).numerator//(q+Q(1,2)).denominator)
def C(v):return{i:centered(x)for i,x in v.items()if centered(x)}
P=A['power2_pullback_columns'][2];h={i:Q((i*23+379)%61-30,37)for i in range(486)};ph=app(P,h);carry=add(app(P,C(h)),C(ph),-1);assert carry and all(x.denominator==1 for x in carry.values());double=app(P,ph);q4=add(app(P,app(P,C(h))),C(double),-1);rhs=add(app(P,carry),add(app(P,C(ph)),C(double),-1));assert q4==rhs
# Changed exact conditioned graph fibre,4crossedges, sourcepositiveevent.
edges=list(combinations(range(6),2));blocks=[0,0,0,1,1,1];ints=[[e for e in edges if blocks[e[0]]==blocks[e[1]]==b]for b in[0,1]];cross=[e for e in edges if blocks[e[0]]!=blocks[e[1]]];law=Counter();examples={}
for e0,e1 in product(*ints):
 for cs in combinations(cross,4):
  es=[e0,e1]+list(cs);degs=[[0,0]for _ in range(6)]
  for i,j in es:degs[i][blocks[j]]+=1;degs[j][blocks[i]]+=1
  nxt=tuple(0 if x>y else 1 if y>x else blocks[i]for i,(x,y)in enumerate(degs));law[nxt]+=1;examples.setdefault(nxt,es)
assert sum(law.values())==1134 and len(law)>1
# New EMLgraph, common prior event: parameter rectangle[-1,1]^2, area densitysqrt(1+144(x2+y2)).
# Exact Dirichlet/simplex common-event separation instead: Beta(1,1) vsBeta(2,2),eventp<1/4.
uniform=Q(1,4);volume_beta=3*Q(1,4)**2-2*Q(1,4)**3;assert volume_beta==Q(5,32)
# Explicit Heisenberg lattice map and all bounded cocycle/metric controls.
def H(a,b):return(a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1])
def F(a):return(2*a[0],2*a[1],4*a[2])
vs=list(product(range(-2,3),repeat=3));checks=0
for a,b in product(vs,repeat=2):assert F(H(a,b))==H(F(a),F(b));checks+=1
# General polynomialidentity is supplied in proof, count notauthority.
# Artin-Schreier changedF7 rank3 withdegree8,9,10;124oldF5case isnotreplayed.
classes=[max(d for c,d in zip(cs,[8,9,10])if c)for cs in product(range(7),repeat=3)if any(cs)];assert len(classes)==342 and all(x%7 for x in classes)
# NewsourceDPretainedhistory control onlength11 ratherthanreplayingold10.
def state(word):
 O=0;I=None;C0=set();D0=set()
 for i,(a,b)in enumerate(zip(word,word[1:]),1):
  val=3 if a+b=='EH'else-1;old=O;oi=I;C0=(C0|{i})if oi is not None and oi>=old-4 else D0|{i};I=max(old-4,oi if oi is not None else-10**6)+val
  if I>=old:D0=set(C0)
  O=max(old,I)
 return(O,max(-4,I-O if I is not None else-10**6),word[-1],sorted(C0),sorted(D0))
seen={};pair=None
for w in map(''.join,product('EH',repeat=11)):
 s=state(w);k=tuple(s[:3])
 if k in seen and seen[k][1][-1]!=s[-1]:pair=[seen[k],(w,s)];break
 seen[k]=(w,s)
assert pair
out=dict(schema='Theory379LiteralChangedReceiverProbes-v1',power2_correction={'nonzero_integer_carry_entries':len(carry),'max_abs':str(max(map(abs,carry.values()))),'carry':[[i,str(q)]for i,q in sorted(carry.items())],'power4_composition_exact':q4==rhs},source_conditioned_graph={'fine_fibre':1134,'law':[dict(next=list(k),count=v,denominator=1134)for k,v in sorted(law.items())],'vertex0_stays_probability':str(Q(sum(v for k,v in law.items()if k[0]==0),1134)),'distinct_next_examples':[dict(edges=examples[k],next=list(k))for k in list(examples)[:2]]},Heisenberg={'map':['2a','2b','4c'],'group_law':'(a,b,c)(u,v,w)=(a+u,b+v,c+w+a*v)','exact_pairs':checks,'index':16,'central_multiplier':4,'horizontal_metric_multiplier':4,'central_metric_multiplier':16,'contact_volume_multiplier':16,'not_property_T_lattice':'AbelianizationZ2 surjects ontoZ; no reductive/arithmeticbuilding receiver supplied'},AS_F7={'rank':3,'leading_degrees':[8,9,10],'nonzero_combinations':342,'cover_degree':343,'ordinary_Frobenius_derivative':0,'prime_to7_mod2_grade':'7^j=1'},same_event_prior={'event':'p<1/4','uniform_simplex':'1/4','Beta2_2':'5/32'},DP_history_collision=pair,automatic_promotions=0)
(D/'receiver-probes-v1.json').write_text(json.dumps(out,indent=2)+'\n');print({k:out[k]for k in['Heisenberg','AS_F7']})
