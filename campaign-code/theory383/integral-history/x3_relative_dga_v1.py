"""Full marked coalgebra quasi-isomorphism, integral DGA inclusion, relative punctures."""
from pathlib import Path
from itertools import combinations
import runpy,json,sys
from sage.all import matrix,ZZ
sys.path.insert(0,'apoly');import theory348_integral as C
O=runpy.run_path('campaign-code/theory381/integral-history/cubical_ternary_v1.py');D=Path(__file__).resolve().parent
labels={k:list(C.top_labels()if k==3 else C.AXIS_SETS[k])for k in range(4)}
def normlabel(k,l):return ('p',l[1])if k==3 and l[0]=='boundary'else ('e',)+(l[1]if k==3 else l)
def proj(c):
 v,I=c;k=len(I);a=C.cell_address(tuple(t%3 for t in v),I)
 return{normlabel(k,l):z for l,z in C.projection(k,{a:1}).items()}
def coprod(l):
 if l[0]=='p':return{(l,('e',)):1,(('e',),l):1}
 I=l[1:];out={}
 for n in range(len(I)+1):
  for J in combinations(I,n):
   K=tuple(i for i in I if i not in J);out[(('e',)+J,('e',)+K)]=(-1)**sum(a>b for a in J for b in K)
 return out
checks=0;homotopies=0
for k in range(4):
 for a in range(C.CELL_COUNTS[k]):
  c=C.decode_cell(k,a);lhs={};rhs={}
  for(x,y),v in O['diagonal'](c).items():
   for l,b in proj(x).items():
    for m,e in proj(y).items():lhs[l,m]=lhs.get((l,m),0)+v*b*e
  for l,b in proj(c).items():
   for lm,e in coprod(l).items():rhs[lm]=rhs.get(lm,0)+b*e
  assert {x:v for x,v in lhs.items()if v}=={x:v for x,v in rhs.items()if v};checks+=1
  z={a:1};ip=C.inclusion(k,C.projection(k,z));dh=C.boundary(k+1,C.contraction(k,z))if k<3 else{};hd=C.contraction(k-1,C.boundary(k,z))if k else{}
  assert C.add((z,1),(ip,-1))==C.add((dh,1),(hd,1));homotopies+=1
for k in range(4):
 for l in labels[k]:assert C.projection(k,C.inclusion(k,{l:1}))=={l:1}
B=matrix(ZZ,324,81,{(a,j):z for j in range(81)for a,z in C.boundary(4,{j:1},C.COMPLETED).items()});S=B.smith_form()[0];sm=[abs(int(S[i,i]))for i in range(81)if S[i,i]];assert sm==[1]*80 and B*matrix(ZZ,81,1,[1]*81)==0
out=dict(schema='Theory383X3RelativeDGA-v1',status='checked',chain_cell_counts=C.CELL_COUNTS[:4],all_cell_coalgebra_checks=checks,all_cell_contraction_checks=homotopies,H_ranks=[1,4,6,84],relative_T4_X3_C4_rank=81,relative_boundary_smith=sm,relative_boundary_columns=[list(r)for r in B.rows()],relative_H4_T4_fundamental_diagonal=[1]*81,puncture_kernel_rank=80,period_coordinates=85,period_relations=1,coefficient_ring='Z',target_coalgebra='Lambda^{<=3} Z4 plus80 primitive degree3 generators',map='Actual theory348 projection: seam coordinates below3, full root-marked puncture and seam coordinates at3',strict_counital_coalgebra_quasiisomorphism=True,dual_unital_DGA_quasiisomorphism=True,integral_cellular_DGA_formality=True,relative_exact_sequence='0 -> H3(T4)=Z4 -> H3(X3)=Z84 -> H4(T4,X3)=Z81 -> H4(T4)=Z ->0 (cohomology orientation dual)',homological_exact_sequence='0 -> H4(T4)=Z -> H4(T4,X3)=Z81 -> H3(X3)=Z84 -> H3(T4)=Z4 ->0',chain_inverse_is_coalgebra=False,twisted_local_system_version=False,ambient_higher_filler=False,native_composable=False,automatic_promotions=0)
# spell the cohomological sequence without swapping covariant labels
out['cohomological_exact_sequence']='0 -> H^3(T4)=Z4 -> H^3(X3)=Z84 -> H^4(T4,X3)=Z81 -> H^4(T4)=Z ->0'
out.pop('relative_exact_sequence')
(D/'x3-relative-dga-v1.json').write_text(json.dumps(out,indent=2,default=int));print('X3 full strict coalgebra',checks,homotopies,'relativeSmith',len(sm),flush=True)
