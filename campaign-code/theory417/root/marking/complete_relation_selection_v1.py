"""Find a primitive complement after new mixed-conic pair candidates."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent; ROOT=D.parents[3]
def read(p):return json.loads((ROOT/p).read_text())
x=read('campaign-code/theory416/root/marking/principal114-compilation-v1.json');y=read('campaign-code/theory417/root/marking/full-pair-span-v3.json')
A=matrix(ZZ,x['NS_class_matrix']); L=matrix(ZZ,x['relation_basis']+[r['vector'] for r in y['selected']]).row_module(); K=L.basis_matrix().right_kernel().basis_matrix()
cat=read('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json');G=matrix(ZZ,cat['primitive_NS_Gram']);h=vector(ZZ,read('campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json')['hyperplane_NS_coordinates']);degrees=[int(v*G*h) for v in A.rows()]
N=A.left_kernel(); candidates=[]
for v in N.basis_matrix().LLL().rows():
 if v*K.transpose()!=0:
  NN=matrix(ZZ,list(L.basis())+[v]).row_module();index=NN.index_in(N)
  candidates.append(dict(vector=list(map(int,v)),l1=int(sum(abs(a) for a in v)),weighted_degree=sum(degrees[i]*int(a) for i,a in enumerate(v) if a>0),completion_index=int(index)))
candidates.sort(key=lambda a:(a['completion_index'],a['weighted_degree'],a['l1']))
last=candidates[0];assert last['completion_index']==1
selection=list(y['selected'])
v=last['vector'];pos=[i for i,a in enumerate(v) for _ in range(max(a,0))];neg=[i for i,a in enumerate(v) for _ in range(max(-a,0))]
assert len(set(pos+neg))==len(pos+neg)
support=[dict(catalog_index=i,sheet_sign=1)for i in pos]+[dict(catalog_index=i,sheet_sign=-1)for i in neg]
classes=[tuple(A[i])for i in pos]+[tuple(degrees[i]*h-A[i])for i in neg]
assert len(set(classes))==len(classes)
selection.append(dict(positive=pos,negative=neg,effective_support=support,vector=v,weighted_section_degree=last['weighted_degree']))
for row in selection:row['weighted_section_degree']=sum(degrees[i]for i in row['negative'])
full=matrix(ZZ,x['relation_basis']+[r['vector']for r in selection]).row_module();assert full==N

def pin(p):
 p=ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory417Principal174CandidateSelection-v1',status='ALL174_LATTICE_DIRECTIONS_NO_NEW_FUNCTION_CLAIM',automatic_promotions=0,
 inputs=[pin('campaign-code/theory416/root/marking/principal114-compilation-v1.json'),pin('campaign-code/theory417/root/marking/full-pair-span-v3.json'),pin(str(Path(__file__).relative_to(ROOT)))],
 selected=selection,alternative_complements=candidates,old_rank=114,new_direction_count=60,total_rank=174,full_integral_kernel_equal=True,degrees=degrees,
 guard='Actual restriction/cofactor nonvanishing and full geometric divisor proof still required. Last function degree10; other59 degree4. No original312 comparison.')
p=D/'complete-relation-selection-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS full174 integral candidates; final support',pos,neg,'degree',last['weighted_degree'])
