"""Exact new scalar-power maps on the actual marked lifted native cubical complex."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import datetime,gzip,hashlib,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C
ZERO=(0,0,0,0)
def clean(d):return {k:v for k,v in d.items() if v}
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def decode(k,a):return C.decode_cell(k,a,C.COMPLETED)
def boundary(k,x):
 out=defaultdict(int)
 for (a,e),m in x.items():
  v,I=decode(k,a)
  for j,i in enumerate(I):
   J=I[:j]+I[j+1:];w=tuple((v[l]+int(l==i))%3 for l in range(4));r=tuple(int(l==i and v[i]==2) for l in range(4));s=(-1)**j
   out[(C.cell_address(w,J,C.COMPLETED),plus(e,r))]+=m*s
   out[(C.cell_address(v,J,C.COMPLETED),e)]-=m*s
 return clean(out)
def column(n,k,a):
 v,I=decode(k,a);out=defaultdict(int)
 for w in product(range(n),repeat=k):
  offsets=dict(zip(I,w));b=tuple(n*v[i]+offsets.get(i,0) for i in range(4));r=tuple(z%3 for z in b);e=tuple(z//3 for z in b)
  out[(C.cell_address(r,I,C.COMPLETED),e)]+=1
 return clean(out)
def fmap(n,k,x):
 out=defaultdict(int)
 for (a,e),m in x.items():
  ne=tuple(n*z for z in e)
  for (b,r),p in column(n,k,a).items():out[(b,plus(ne,r))]+=m*p
 return clean(out)
def q(I):return {(C.cell_address(tuple(dict(zip(I,w)).get(i,0) for i in range(4)),I,C.COMPLETED),ZERO):1 for w in product(range(3),repeat=len(I))}
def qnorm(n,I):
 out=defaultdict(int)
 for e0 in product(range(n),repeat=len(I)):
  e=tuple(dict(zip(I,e0)).get(i,0) for i in range(4))
  for (a,z),m in q(I).items():out[(a,plus(e,z))]+=m
 return clean(out)
def encode(x):return [[a,list(e),v]for (a,e),v in sorted(x.items())]
def aug(x):
 out=defaultdict(int)
 for (a,e),v in x.items():out[a]+=v
 return clean(out)
rows=[];samples=[]
for n in [1,2,3,4]:
 checks=0;qs=0;terms=0;matrices=[]
 for k in range(5):
  cols=[]
  for a in range(C.CELL_COUNTS[k]):
   x=column(n,k,a);cols.append(encode(x));terms+=len(x)
   if k:assert boundary(k,x)==fmap(n,k-1,boundary(k,{(a,ZERO):1}));checks+=1
  matrices.append(dict(degree=k,columns=cols,source_cells=C.CELL_COUNTS[k]))
  for I in C.AXIS_SETS[k]:assert fmap(n,k,q(I))==qnorm(n,I);qs+=1
 # Restriction-of-scalars rows are (nativecube, deck exponent modulo n).
 supports=[]
 for a in range(81):
  support={(b,tuple(z%n for z in e))for (b,e) in column(n,4,a)}
  assert len(support)==n**4;supports.append(support)
 assert len(set.union(*supports))==81*n**4
 assert sum(map(len,supports))==len(set.union(*supports))
 # Explicit left inverse: choose w=0 in each disjoint scaled source cube.
 selected=[]
 for a in range(81):
  v,I=decode(4,a);b=tuple(n*z for z in v);key=(C.cell_address(tuple(z%3 for z in b),I,C.COMPLETED),tuple((z//3)%n for z in b));assert key in supports[a];selected.append([key[0],list(key[1])])
 # All84 H3 columns computed by the actual native integral projection.
 homology=[]
 for label,chain in C.top_basis().items():
  image=aug(fmap(n,3,{(a,ZERO):v for a,v in chain.items()}));assert not C.boundary(3,image)
  homology.append(dict(label=str(label),image=C.encode(image),coordinates=C.encode(C.top_coordinates(image))))
 rows.append(dict(n=n,signed_chain_squares=checks,exact_Koszul_naturality_squares=qs,all_degree_matrices=matrices,term_count=terms,restriction_of_scalars_rank_source=81,restriction_of_scalars_rank_target=81*n**4,disjoint_supports=True,each_support_size=n**4,explicit_split_projection_selected_rows=selected,free_cokernel_Rn_rank=81*(n**4-1),all84_homology_columns=homology,ambient_C4_is_comparison_only=True))
for k in range(5):
 for a in range(C.CELL_COUNTS[k]):assert fmap(2,k,fmap(3,k,{(a,ZERO):1}))==column(6,k,a)
samples.append(dict(composition='F2F3=F6 with semilinear coefficients',all_cell_squares=sum(C.CELL_COUNTS)))
for a in range(81):
 v,I=decode(4,a);expected={(b,v):1 for b in range(81)};assert column(3,4,a)==expected
out=dict(schema='Theory375NativeSignedSemilinearPower-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',scalar_positive_integer_samples=[1,2,3,4],rows=rows,composition=samples,formula='F_n c(v,I)=sum_(w in[0,n)^I) t^floor((nv+w)/3) c((nv+w)mod3,I); F_n(a c)=phi_n(a)F_n(c)',semilinearity='phi_n(t_i)=t_i^n',extension_naturality='F_n q_I=q_I product_(i in I)(1+t_i+...+t_i^(n-1)) exactly. Pushed source four-extension equals pulled target four-extension in Ext_R^4(Z,phi_n^*M).',twisted_Ext4='M/sum_i(t_i^n-1)M, free abelian rank81*n^4; the natural representative is primitive allones in all81*n^4 residue coordinates.',ordinary_augmented_extension='n^4 all81ones in ordinary target coinvariants; this forgets the twist',n3=dict(ordinary_Rlinear_matrix_rank=1,actual_semilinear_map_split_injective=True,source_R3_rank=81,target_R3_rank=6561,cokernel_R3_rank=6480,downstairs_puncture_lattice_map='zero because sum81B=0',compact_H3_map='27 times identity',ordinary_H3_rank=4),guards=['Original coordinate origin0 and gridv/3','Positive scalar powers preserve every fixed grid coordinate; non-scalar lattice maps not inferred','Native C4 remains absent','Full deck/whisker/tensor signs retained; no ambient fixed-puncture self-map','Source coefficient2/leftfield/filtration/native-force interfaces remain distinct'],automatic_promotions=0,native_ports=0,full_parent_closed=False)
p=OUT/'native-signed-semilinear-power-receipt-v1.json.gz';assert not p.exists();p.write_bytes(gzip.compress((json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0))
print(json.dumps(dict(status='PASS',samples=[1,2,3,4],signed_squares=sum(r['signed_chain_squares']for r in rows),Koszul_squares=sum(r['exact_Koszul_naturality_squares']for r in rows),composition_squares=sum(C.CELL_COUNTS),n3=out['n3'],artifact=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
