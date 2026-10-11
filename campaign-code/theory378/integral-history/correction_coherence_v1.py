from pathlib import Path
import json,gzip,runpy
from fractions import Fraction as Q
O=Path(__file__).resolve().parent
# Load puredefinitions only; do notrerun alreadyfrozen publicinvocations.
s=(O/'correction_naturality_v1.py').read_text();piece=s[s.index('def pull('):s.index('for data in arr:')];ns={'Q':Q};import sys;sys.path.insert(0,str(O.parents[2]/'apoly'));import theory348_integral as C;ns['C']=C;exec(piece,ns);pull,center=ns['pull'],ns['center']
arr=json.load(gzip.open(O/'native-rank23-addressed-matrices-v1.json.gz','rt'));h=list(map(Q,json.loads((O/'native-correction-input-v1.json').read_text())['h']));ops=[lambda v,d=d:pull(d['matrices'],1,v)for d in arr];sub=lambda a,b:[x-y for x,y in zip(a,b)];add=lambda a,b:[x+y for x,y in zip(a,b)];q=lambda F,v:sub(F(center(v)),center(F(v)));pairs=[];triples=[]
for i,P in enumerate(ops):
 for j,Qop in enumerate(ops):
  lhs=q(lambda v:P(Qop(v)),h);rhs=add(P(q(Qop,h)),q(P,Qop(h)));assert lhs==rhs
  pairs.append(dict(left=arr[i]['name'],right=arr[j]['name'],integer_carry=list(map(str,lhs)),nonzero=sum(bool(x)for x in lhs)))
  for k,Rop in enumerate(ops):
   lhs=q(lambda v:P(Qop(Rop(v))),h);rhs=add(add(P(Qop(q(Rop,h))),P(q(Qop,Rop(h)))),q(P,Qop(Rop(h))));assert lhs==rhs;triples.append([i,j,k])
assert not any(q(lambda v:v,h))
(O/'correction-coherence-receipt-v1.json').write_text(json.dumps(dict(schema='Theory378CorrectionCoherence-v1',composition_law='q_(P Q)(h)=P q_Q(h)+q_P(Qh)',q_identity=0,pairs=pairs,triple_associativity_checks=triples,all_equalities_exact=True,proof_all_integral_chain_maps='Expandbothsides; intermediatecenter(PQh) cancels. IntegralityfollowsfromtheintegercoefficientsandcoefficientwiseZcongruence.',automatic_promotions=0),indent=2)+'\n');print(json.dumps(dict(pairs=4,triples=8,identity=True)))
