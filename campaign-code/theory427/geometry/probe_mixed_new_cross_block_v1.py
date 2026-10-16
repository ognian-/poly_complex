from sage.all import *
from pathlib import Path
from collections import defaultdict,Counter
import json,gzip,time
D=Path(__file__).parent;start=time.time();P=PolynomialRing(QQ,'z');z=P.gen();F=NumberField(z*z+z+1,'z');P=PolynomialRing(F,'c');c=P.gen();K=F.extension(c**3-3,'c');
with gzip.open('campaign-code/theory423/geometry/mixed-degree5-exact-kernel-v2.jsonl.gz','rt')as f:old=[x for line in f if (x:=json.loads(line))['block'] in [8,9,10,11,12,13,14,15,72,73,74,75,76,77,78,79]]
relations=[(b['block'],i,r)for b in old for i,r in enumerate(b['kernel_basis'])];cols=[];parent=[];seen={}
def find(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
def join(i,j):
 i,j=find(i),find(j)
 if i!=j:parent[j]=i
for bi,ri,r in relations:
 for var in range(16):
  terms={}
  for term in r:
   key=(term['relation_index'],tuple(sorted([var,term['multiplier_variable']])));terms[key]=terms.get(key,K(0))+K(term['coefficient'])
  terms={key:a for key,a in terms.items()if a};i=len(cols);parent.append(i);cols.append(terms)
  for key in terms:
   if key in seen:join(i,seen[key])
   else:seen[key]=i
blocks=defaultdict(list)
for i in range(len(cols)):blocks[find(i)].append(i)
print('components',Counter(len(v)for v in blocks.values()),time.time()-start,flush=True)
rows=[];outbasis=[]
for bi,b in enumerate(sorted(blocks.values(),key=lambda a:(len(a),a[0]))):
 keys=sorted({k for i in b for k in cols[i]});ix={k:j for j,k in enumerate(keys)};A=matrix(K,len(b),len(keys),sparse=True)
 for j,i in enumerate(b):
  for key,a in cols[i].items():A[j,ix[key]]=a
 ker=A.left_kernel().basis_matrix();assert ker*A==0
 rows.append(dict(component=bi,rows=len(b),columns=len(keys),rank=A.nrows()-ker.nrows(),kernel_dimension=ker.nrows()))
 for vv in ker:
  rr=[]
  for j,a in vv.dict().items():
   ix0=b[j];block,rel,_=relations[ix0//16];rr.append(dict(second_syzygy_block=block,second_syzygy_index=rel,multiplier_variable=ix0%16,coefficient=str(a)))
  outbasis.append(rr)
 print(bi,len(b),'kernel',ker.nrows(),time.time()-start,flush=True)
(D/'mixed-new-cross-block-output-v1.json').write_text(json.dumps(dict(schema='Theory427ChangedMixedCrossBlockThirdSyzygies-v1',status='PASS',selected_original_second_blocks=[8,9,10,11,12,13,14,15,72,73,74,75,76,77,78,79],original_second_generators=len(relations),degree6_multiplier_count=len(cols),third_kernel_dimension=len(outbasis),components=rows,exact_basis=outbasis,all_products_zero=True,guard='Exact next-map relations among1184 of the original9472 second generators. No assertion of complete third Betti count or whole minimal resolution.',automatic_promotions=0,seconds=time.time()-start),indent=2)+'\n')
