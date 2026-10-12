"""Marked actual cellular power and relative sequence, with coefficient obstruction."""
from pathlib import Path
import sys,runpy,json
from itertools import product
from sage.all import matrix,ZZ
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
O=runpy.run_path('campaign-code/theory383/integral-history/cubical_fiveary_v1.py')
def power(k,a,m):
 v,I=C.decode_cell(k,a,C.COMPLETED if k==4 else C.RETAINED);out={}
 for steps in product(range(m),repeat=k):
  w=[m*x%3 for x in v]
  for i,t in zip(I,steps):w[i]=(w[i]+t)%3
  b=C.cell_address(tuple(w),I,C.COMPLETED if k==4 else C.RETAINED);out[b]=out.get(b,0)+1
 return out
def apply(k,z,m):return C.add(*[(power(k,a,m),v)for a,v in z.items()])
labels=C.top_labels();n=len(labels)
B=matrix(ZZ,324,81,{(a,j):v for j in range(81)for a,v in C.boundary(4,{j:1},C.COMPLETED).items()})
rows=[]
for m in (2,4):
 P=matrix(ZZ,81,81,{(a,j):v for j in range(81)for a,v in power(4,j,m).items()});F=matrix(ZZ,324,324,{(a,j):v for j in range(324)for a,v in power(3,j,m).items()});assert B*P==F*B
 assert (P*matrix(ZZ,81,1,[1]*81)).list()==[m**4]*81
 H=matrix(ZZ,n,n,{(labels.index(l),j):v for j,label in enumerate(labels)for l,v in C.projection(3,apply(3,C.inclusion(3,{label:1}),m)).items()})
 assert n==84
 # The last four seam quotient coordinates transform by m^3, while the full matrix retains punctures.
 seam=[i for i,l in enumerate(labels)if l[0]!='boundary'];punct=[i for i,l in enumerate(labels)if l[0]=='boundary']
 assert len(punct)==80 and len(seam)==4
 assert H.matrix_from_rows_and_columns(seam,punct)==0
 assert H.matrix_from_rows_and_columns(seam,seam)==m**3*matrix.identity(ZZ,4)
 homotopies=0
 for a in range(324):
  z={a:1};lhs=C.add((apply(3,z,m),1),(C.inclusion(3,C.projection(3,apply(3,z,m))),-1));hd=C.contraction(2,C.boundary(3,apply(3,z,m)));assert lhs==hd;homotopies+=1
 rows.append(dict(power=m,relative_matrix=[list(r)for r in P.rows()],H3_labels=labels,H3_matrix=[list(r)for r in H.rows()],relative_boundary_square=True,fundamental_class_scale=m**4,compact_quotient_scale=m**3,puncture_rank=80,all_top_contraction_squares=homotopies,puncture_kernel_rank=H.matrix_from_rows_and_columns(punct,punct).rank()))
out=dict(schema='Theory384X3RelativePower-v1',rows=rows,homological_sequence='0 -> Z -> Z81 -> Z84 -> Z4 -> 0',twisted_character=dict(ring='Z',monodromy=[-1,1,1,1],one_cell_boundary=-2,ordinary_H0_rank1_contraction_rejected=True,reason='Augmentation p0(vertex)=1 gives p0 d(edge)=-2, whereas target ordinary differential is0. An ordinary untwisted p cannot be a twisted chain map.'),attaching_control=dict(commutator='[x,y]',constant='1',same_ordinary_incidence=[0,0],distinct_groups=['Z2','F2'],missing_datum='Equivariant attaching words / Fox derivatives over the marked group ring, and higher extension class.'),ordinary_DGA_only=True,native_composable=False,automatic_promotions=0)
(D/'x3-relative-power-v1.json').write_text(json.dumps(out,indent=2,default=int));print('actual X3 powers',[(r['power'],r['puncture_kernel_rank'])for r in rows],flush=True)
