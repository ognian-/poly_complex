from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
p='campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json'
x=json.load(open(p));A=matrix(ZZ,x['NS_class_matrix']);M=matrix(ZZ,x['relation_basis']).row_module()
cases=[]
for inds in [list(range(12)),list(range(24)),list(range(48)),list(range(48,60)),list(range(48,96)),list(range(96)),x['subcatalog_indices']]:
 B=A.matrix_from_rows(inds);L=B.left_kernel();missing=[]
 for r in L.basis():
  v=vector(ZZ,A.nrows())
  for j,a in zip(inds,r):v[j]=a
  if v not in M:
   missing.append({'vector':list(map(int,v)),'support':[[int(j),int(v[j])] for j in v.nonzero_positions()],'l1':int(sum(abs(t) for t in v)),'maxabs':int(max(abs(t) for t in v))})
 missing.sort(key=lambda z:(z['l1'],z['maxabs']))
 cases.append({'indices':inds,'rank':int(B.rank()),'kernel_rank':int(L.rank()),'missing_basis_rows':len(missing),'smallest_missing':missing[:5]})
 print('case',len(inds),'rank',B.rank(),'missing',len(missing),[(z['l1'],z['support']) for z in missing[:1]],flush=True)
b=Path(p).read_bytes();o={'schema':'Theory416ProspectiveMissingRelationProbe-v1','status':'PASS','automatic_promotions':0,'input':{'path':p,'bytes':len(b),'sha256':sha256(b).hexdigest()},'authority':'Exact lattice candidates only; no rational function construction yet.','cases':cases}
(D/'missing-relation-selection-v1.json').write_text(json.dumps(o,indent=2)+'\n')
