from sage.all import *
from pathlib import Path
from collections import defaultdict
import json,time
D=Path(__file__).parent;start=time.time();o=json.load(open('campaign-code/theory420/geometry/mixed-minimal-output-v1.json'))
P=PolynomialRing(QQ,'z');z=P.gen();F=NumberField(z*z+z+1,'z');P=PolynomialRing(F,'c');c=P.gen();K=F.extension(c**3-3,'c');S=PolynomialRing(K,16,'X',order='lex');X=S.gens();pol=list(map(S,o['equations']));q,cc=pol[:8],pol[8:];assert all(q[i].lm()==X[i]**2 for i in range(8));gb=q
red=[(f*x).reduce(gb)for f in cc for x in X];print('reduced',len(red),time.time()-start,flush=True)
# Bipartite connected components identify exact independent coefficient blocks.
parent=list(range(len(red)));seen={}
def find(x):
 while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
 return x
def join(a,b):
 a,b=find(a),find(b)
 if a!=b:parent[b]=a
for i,f in enumerate(red):
 for e in f.dict():
  if e in seen:join(i,seen[e])
  else:seen[e]=i
blocks=defaultdict(list)
for i in range(len(red)):blocks[find(i)].append(i)
bs=sorted(blocks.values(),key=lambda a:(len(a),a[0]));print('blocks',[(len(b),len({e for i in b for e in red[i].dict()}))for b in bs],flush=True)
(D/'mixed-syzygy-blocks-v1.json').write_text(json.dumps(dict(blocks=bs,regular_sequence_reason='q_i=X_i²+tail(X8..X15), pairwise coprime leading monomials, so exact Groebner regularsequence and free rank256 over last8variables',automatic_promotions=0),indent=2)+'\n')
# Each block kernel is computed over the original number field. Save sparse
# exact syzygies after independently checking polynomial sum and lifting q.
sy=[];rank=0;details=[]
for bi,b in enumerate(bs):
 ex=sorted({e for i in b for e in red[i].dict()});ix={e:i for i,e in enumerate(ex)};A=matrix(K,len(b),len(ex),sparse=True)
 for j,i in enumerate(b):
  for e,c in red[i].dict().items():A[j,ix[e]]=c
 ker=A.left_kernel().basis_matrix();rank+=len(b)-ker.nrows();details.append(dict(block=bi,rows=len(b),columns=len(ex),rank=len(b)-ker.nrows(),kernel=ker.nrows()));print(details[-1],time.time()-start,flush=True)
 for r in ker:
  terms={};total=S(0)
  for j,c in r.dict().items():
   gi,xi=divmod(b[j],16);coeff=c*X[xi];terms[gi+8]=terms.get(gi+8,S(0))+coeff;total+=coeff*cc[gi]
  # Division by monic GB tracks exact q coefficients, bounded degree2.
  while total:
   lm=total.lm();lc=total.lc();idx=next((i for i in range(8)if lm.exponents()[0][i]>=2),None)
   assert idx is not None,(bi,str(total))
   co=lc*(lm//(X[idx]**2));terms[idx]=terms.get(idx,S(0))-co;total-=co*q[idx]
  assert sum(v*pol[i]for i,v in terms.items())==0
  sy.append(dict(terms=[dict(generator=i,coefficient=str(v))for i,v in sorted(terms.items())if v]))
assert rank==1792 and len(sy)==2304
out=dict(schema='Theory421MixedExactSyzygies-v1',status='PASS',field='Q(zeta3,c),c³=3',quadrics_regular_sequence=True,coefficient_rank=rank,nonKoszul_syzygies=sy,nonKoszul_count=len(sy),Koszul_count=28,total_degree4_dimension=2332,block_details=details,all_relations_exact_polynomial_identities=True,independence='Kernelbasis per disjoint coefficient block gives independent cubiccomponents; prior28Koszul have zero cubiccomponents; together dimensions2332 exhaust degree4.',source='2609.17513v2 exactgeneration/Hilbertalternatingguard, actual directsyzygymodule implementation',remaining='Higherdegree minimal syzygies,resolution and originalcoupled polarization/134marking',automatic_promotions=0,seconds=time.time()-start)
(D/'mixed-syzygies-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',time.time()-start)
