from sage.all import *
from pathlib import Path
from collections import defaultdict,Counter
import json,time,hashlib
D=Path(__file__).parent;start=time.time();o=json.load(open('campaign-code/theory420/geometry/mixed-minimal-output-v1.json'));sy=json.load(open('campaign-code/theory421/geometry/mixed-syzygies-output-v1.json'));P=PolynomialRing(QQ,'z');z=P.gen();F=NumberField(z*z+z+1,'z');P=PolynomialRing(F,'c');c=P.gen();k=F.extension(c**3-3,'c');R=PolynomialRing(k,16,'X');Y=R.gens()
def ev(ss):return R(ss)
rels=sy['nonKoszul_syzygies']+o['explicit_exact_degree4_Koszul_syzygies'];cols=[];seen={};parent=[]
def find(x):
 while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
 return x
def join(a,b):
 a,b=find(a),find(b)
 if a!=b:parent[b]=a
for ri,row in enumerate(rels):
 terms=[(t['generator'],ev(t['coefficient']))for t in row['terms']]
 for j in range(16):
  v={}
  for gen,f in terms:
   for e,a in f.dict().items():
    ee=list(e);ee[j]+=1;key=(gen,tuple(ee));v[key]=v.get(key,k(0))+a
  v={key:a for key,a in v.items()if a};ii=len(cols);parent.append(ii);cols.append(v)
  for key in v:
   if key in seen:join(ii,seen[key])
   else:seen[key]=ii
print('built',len(cols),'coefficients',len(seen),'sec',time.time()-start,flush=True)
blocks=defaultdict(list)
for i in range(len(cols)):blocks[find(i)].append(i)
print('blocksizes',sorted(Counter(len(v)for v in blocks.values()).items()),flush=True)
rank=0;details=[];kernel_total=0
import gzip
artifact=D/'mixed-degree5-exact-kernel-v2.jsonl.gz'
import zlib
partial=D/'mixed-degree5-exact-kernel-v1.jsonl.gz'
raw=zlib.decompressobj(16+zlib.MAX_WBITS).decompress(partial.read_bytes())
prior=[json.loads(x) for x in raw.splitlines() if x.endswith(b'}')]
assert [r['block']for r in prior]==list(range(len(prior)))
print('Recovered exact completed blocks',len(prior),flush=True)
with gzip.open(artifact,'wt',encoding='utf8') as outrows:
 for bi,b in enumerate(sorted(blocks.values(),key=lambda a:(len(a),a[0]))):
  keys=sorted({e for i in b for e in cols[i]});ix={e:i for i,e in enumerate(keys)};A=matrix(k,len(b),len(keys),sparse=True)
  for j,i in enumerate(b):
   for e,a in cols[i].items():A[j,ix[e]]=a
  if bi<len(prior):
   row=prior[bi];assert row['column_indices']==b
   rk=row['rank'];kn=len(row['kernel_basis']);rank+=rk;kernel_total+=kn
   outrows.write(json.dumps(row,separators=(',',':'))+'\n');outrows.flush()
   details.append(dict(block=bi,rows=len(b),columns=len(keys),rank=int(rk),kernel_dimension=kn,all_kernel_identities_exact=True,provenance='Completed and verified before timeout in v1; lossless recovered gzip prefix'))
   continue
  ker=A.left_kernel().basis_matrix();assert ker*A==0;rk=len(b)-ker.nrows();rank+=rk;kernel_total+=ker.nrows()
  rows=[]
  for rr in ker:
   terms=[dict(relation_index=int(b[j]//16),multiplier_variable=int(b[j]%16),coefficient=str(a))for j,a in rr.dict().items()if a]
   rows.append(terms)
  outrows.write(json.dumps(dict(block=bi,column_indices=b,rank=int(rk),kernel_basis=rows),separators=(',',':'))+'\n');outrows.flush()
  details.append(dict(block=bi,rows=len(b),columns=len(keys),rank=int(rk),kernel_dimension=ker.nrows(),all_kernel_identities_exact=True));print(bi,len(b),len(keys),rk,'sec',time.time()-start,flush=True)
assert rank==27840 and kernel_total==9472
out=dict(recovered_completed_blocks=len(prior),partial_run_pin={'path':str(partial),'bytes':partial.stat().st_size,'sha256':hashlib.sha256(partial.read_bytes()).hexdigest()},schema='Theory423MixedExactSecondSyzygies-v1',status='PASS',receiver='ActualmixedP15threefoldideal overQ(zeta3,c),c³3; original2332degree4relations retained',coefficient_field='Q(zeta3,c),zeta3²+zeta3+1=0,c³=3',degree5_multiplier_count=len(cols),exact_rank=int(rank),exact_minimal_second_syzygies=kernel_total,kernel_artifact={'path':str(artifact),'bytes':artifact.stat().st_size,'sha256':hashlib.sha256(artifact.read_bytes()).hexdigest()},basis_encoding='Eachrow givesrelation_index among2304nonKoszul then28Koszul421relations, multiplier_variable0..15 andexactfieldcoefficient; sum coefficient*X_variable*relation=0.',all_identities_checked=True,independence='Exactleftkernelbasis ineachdisjointcoefficientblock. Theirunionhasdimension9472andisindependent. Inheriteddegree4relationsindependentandnoearliersecondrelation, soallareminimaldegree5.',block_details=details,hostiles=['No modularkernelpromotion; allcoefficientsinoriginalnumberfield','Do notreplaceoriginalcoupledtype(1,1,2,6,24) bythismixed(1,4,4) receiver','No fullminimalresolutionbeyonddegree5'],remaining='Higherdegreesandfullminimalresolution, original134/Work2period/cup/cochainandcoupledpolarizationcomparison.',automatic_promotions=0,seconds=time.time()-start)
(D/'mixed-degree5-exact-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS exact9472',time.time()-start)
