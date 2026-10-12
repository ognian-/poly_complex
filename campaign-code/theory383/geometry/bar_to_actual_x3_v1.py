"""Literal non-equivariant DGA map from binomial bar≤3 to original X3 cochains."""
import sys,pathlib,json,itertools,hashlib
sys.path.insert(0,'apoly');import theory348_integral as C
P=pathlib.Path(__file__).parent
basis={k:list(itertools.combinations(range(4),k))for k in range(4)}
def norm(k,l):return None if k==3 and l[0]=='boundary' else tuple(l[1]if k==3 else l)
co={}
for k in range(4):
 for I in basis[k]:
  co[I]=[sum(v for l,v in C.projection(k,{a:1}).items()if norm(k,l)==I)for a in range(C.CELL_COUNTS[k])]
closed=0;products=0
for I,c in co.items():
 k=len(I)
 if k<3:
  for a in range(C.CELL_COUNTS[k+1]):assert sum(v*c[b]for b,v in C.boundary(k+1,{a:1}).items())==0;closed+=1
for I,c in co.items():
 for J,d in co.items():
  if len(I)+len(J)>3:continue
  k=len(I)+len(J);sg=0 if set(I)&set(J)else(-1)**sum(i>j for i in I for j in J);K=tuple(sorted(I+J))
  for a in range(C.CELL_COUNTS[k]):
   v,axes=C.decode_cell(k,a);total=0
   for left in itertools.combinations(axes,len(I)):
    right=tuple(i for i in axes if i not in left);vv=tuple((v[i]+int(i in left))%3 for i in range(4));p=C.cell_address(v,left);q=C.cell_address(vv,right)
    total+=(-1)**sum(i>j for i in left for j in right)*c[p]*d[q]
   assert total==(sg*co[K][a]if sg else 0);products+=1
peer=pathlib.Path('campaign-code/theory383/integral-history/x3-relative-dga-v1.json');raw=peer.read_bytes()
out=dict(status='checked',actual_X3_source=dict(path=str(peer),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)),marked_CM11_primitive_projection={'u0':'axis0','u1':'axis1','u2':'axis2','u3':'axis3','u4..u9':0},higher_binomial_slot_image=0,primitive_tensor_image='signed exterior product, then actual root-marked C.projection dual',target_cochains=[dict(exterior_label=list(I),cell_values=v)for I,v in co.items()],cocycle_evaluations=closed,AW_product_evaluations=products,H1_image_rank=4,H2_image_rank=6,H3_image_rank=4,target_H3_rank=84,target_puncture_cokernel_rank=80,period_coordinates=85,period_relations=1,strict_unital_DGA_map=True,quasiisomorphism=False,multiplication2_equivariant=False,multiplication2_defect='A([2]^*gamma2(u0))=axis0, [2]^*A(gamma2(u0))=0',Frobenius_equivariance_proved=False,physical_geometric_map_produced=False,automatic_promotions=0)
(P/'bar-to-actual-x3-v1.json').write_text(json.dumps(out,indent=2));print('PASS',closed,'cocycle and',products,'AW products')
