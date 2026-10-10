from pathlib import Path
from fractions import Fraction as Q
import sys,json,hashlib
R=Path(__file__).resolve().parents[4];O=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'));sys.dont_write_bytecode=True
import theory348_integral as C
labels=C.top_labels();basis=C.top_basis();duals=C.top_dual();zero=Q(0)
def trans(c,t):
 d={}
 for a,n in c.items():
  v,I=C.decode_cell(3,a);w=tuple((x+y)%3 for x,y in zip(v,t));b=C.cell_address(w,I);d[b]=d.get(b,0)+n
 return {a:n for a,n in d.items()if n}
def average(c):
 d={}
 for t in C.VERTICES:
  for a,n in trans(c,t).items():d[a]=d.get(a,zero)+Q(n,81)
 return {a:n for a,n in d.items()if n}
def coordinates(c):return [Q(C.evaluate(duals[l],c))for l in labels]
cols=[];images=[]
for l in labels:
 c=average(basis[l]);assert not C.add(*[(C.boundary(3,{a:1}),n)for a,n in c.items()]);v=coordinates(c);cols.append(v);images.append(c)
 if l[0]=='boundary':assert not c
 else:
  expect={C.cell_address(v,l[1]):Q(1,3)for v in C.VERTICES};assert c==expect
  assert all(trans(c,t)==c for t in C.VERTICES)
for v in cols:
 result=[sum((cols[j][i]*v[j]for j in range(84)),zero)for i in range(84)];assert result==v
assert max(n.denominator for v in cols for n in v)==3
assert [[cols[80+j][80+i]for j in range(4)]for i in range(4)]==[[Q(int(i==j))for j in range(4)]for i in range(4)]
# Exact F3 row reduction of the 80 boundary coordinates of 3e(t_I).
M=[[int(3*cols[80+j][i])%3 for j in range(4)]for i in range(80)];row=0;piv=[]
for col in range(4):
 p=next((i for i in range(row,80)if M[i][col]),None)
 if p is None:continue
 M[row],M[p]=M[p],M[row];f=pow(M[row][col],-1,3);M[row]=[(x*f)%3 for x in M[row]]
 for i in range(80):
  if i!=row:
   f=M[i][col];M[i]=[(x-f*y)%3 for x,y in zip(M[i],M[row])]
 piv.append(col);row+=1
assert row==4
# One specific hostile column has actual denominator3 on the original basis.
example=next((i,j,cols[j][i])for j in range(80,84)for i in range(80)if cols[j][i].denominator==3)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory373ExactNative81TranslationProjector-v1',status='PASS',automatic_promotions=0,native_basis_root=C.DEFAULT_ROOT,native_cell_counts=[81,324,486,324],group='(Z/3)^4 actual grid translations',coefficient_domain='Q for averaged projector; Z for invariant lattice test',projector_columns=[[str(n)for n in v]for v in cols],exact_idempotent=True,rank=4,kernel_rank=80,least_denominator=3,average_boundary_stars_zero=True,invariant_torus_images='one_third sumall81 faces of each of four axis types',full_finite_group_average_checked=True,mod3_boundary_rank=row,invariant_integral_quotient_image='3Z^4',invariant_integral_cokernel='(Z/3)^4',no_integral_equivariant_section=True,denominator_hostile=dict(row=example[0],column=example[1],entry=str(example[2])),authority='Exact receiver-local chain/projector arithmetic plus explicit integral-domain and finite-group arguments. MHS transport needs actual algebraic carrier comparison.',inputs=[pin('apoly/theory348_integral.py'),pin('campaign-code/theory373/root/primary-sources/averaging-question-before-probe-v1.json'),pin('campaign-code/theory373/root/primary-sources/averaging-before-query-v1.json')],native_ports=0,full_original_parent_closed=False)
(O/'native81-translation-projector-v1.json').open('x').write(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n');print(json.dumps(dict(status='PASS',rank=4,kernel=80,least_denominator=3,cokernel='(Z/3)^4',hostile=str(example))))
