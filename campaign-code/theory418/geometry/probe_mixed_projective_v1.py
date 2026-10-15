from sage.all import *
from pathlib import Path
from itertools import product,combinations_with_replacement
import json,time
D=Path(__file__).parent;start=time.time();old=json.load(open('campaign-code/theory417/geometry/mixed-normal-charts-output-v1.json'))
P=PolynomialRing(QQ,'z');zz=P.gen();F=NumberField(zz**2+zz+1,'z');P=PolynomialRing(F,'c');cc=P.gen();K=F.extension(cc**3-3,'c')
chars=list(product([0,1],repeat=2));secs=[a for a in product(range(4),repeat=3)if all(sum(chars[a[i]][h]for i in range(3))%2==0 for h in range(2))];assert len(secs)==16
# Character invariant monomial sections of the retained product |4O| model.
# Exhaust all possible nonzero coordinate supports: nonzero2x2 minors imply at least3 coordinates.
supports=[tuple(range(4))]+[tuple(i for i in range(4)if i!=missing)for missing in range(4)];checks=[]
for sup in product(supports,repeat=3):
 active=[a for a in secs if all(a[i]in sup[i]for i in range(3))];assert active
 # Projective torus character lattice, one anchor coordinate in each factor omitted.
 cols=[(i,a)for i in range(3)for a in sup[i][1:]]
 v=lambda a:vector(ZZ,[int(a[i]==j)for i,j in cols])
 A=matrix(ZZ,[v(a)-v(active[0])for a in active[1:]])
 rank=A.rank();diag=A.smith_form()[0].diagonal();tors=prod(abs(x)for x in diag if x)
 # Retain result honestly: primitive character kernel is diagonalH only iff index4.
 boundary=[]
 for i in range(3):
  for a in range(4):
   if a in sup[i]:continue
   witness=next((s for s in secs if s[i]==a and all(s[j]in sup[j]for j in range(3)if j!=i)),None)
   assert witness is not None;boundary.append(dict(factor=i,missing=a,witness=witness))
 sign_rank=A.change_ring(GF(2)).rank()
 special=(rank<len(cols));assert not special or (all(len(t)==3 for t in sup) and sign_rank==4)
 orbit_separation=(rank==len(cols) and tors==4) or (special and sign_rank==4)
 checks.append(dict(supports=sup,active_sections=len(active),torus_dimension=len(cols),rank=rank,character_lattice_index=int(tors),sign_rank=sign_rank,requires_actual_square_relations=special,actual_H_orbits_separated=orbit_separation,boundary_tangent_witnesses=boundary))
print('support cases',len(checks),'bad',sum(r['rank']!=r['torus_dimension'] or r['character_lattice_index']!=4 for r in checks),flush=True)
# Exact equations degree2 in named P15 coordinates, reducing by actual factor quadrics.
R=PolynomialRing(K,12,'s');s=R.gens();rels=[]
for i,f in enumerate(old['factors']):
 mat=matrix(K,[[K(v)for v in row]for row in f['diagonal_quadric_matrix']]);rels +=[sum(mat[r,j]*s[4*i+j]**2 for j in range(4))for r in range(2)]
replacement={}
for i,f in enumerate(old['factors']):
 mat=matrix(K,[[K(v)for v in row]for row in f['diagonal_quadric_matrix']]);v=-mat.matrix_from_columns([0,1]).inverse()*mat.matrix_from_columns([2,3])
 for j in range(2):replacement[4*i+j]=v[j,0]*s[4*i+2]**2+v[j,1]*s[4*i+3]**2
def red(p):
 out=R(0)
 for exp,coef in p.dict().items():
  term=R(coef)
  for i,n in enumerate(exp):
   term*=replacement[i]**(n//2)*s[i]**(n%2) if i in replacement else s[i]**n
  out+=term
 return out
sm=[prod(s[4*i+a[i]]for i in range(3))for a in secs]
S=PolynomialRing(K,16,'X');X=S.gens();equations=[];mulstats=[]
for n in [2,3]:
 comb=list(combinations_with_replacement(range(16),n));polys=[red(prod(sm[j]for j in a))for a in comb];mons=sorted(set(m for p in polys for m in p.monomials()),key=str);mi={m:i for i,m in enumerate(mons)}
 A=matrix(K,len(mons),len(polys),sparse=True)
 for j,p in enumerate(polys):
  for exp,coef in p.dict().items():A[mi[prod(s[k]**e for k,e in enumerate(exp))],j]=coef
 ker=A.right_kernel().basis_matrix();print('degree',n,'shape',A.dimensions(),'rank',A.rank(),'kernel',ker.nrows(),flush=True)
 ee=[sum(row[j]*prod(X[k]for k in a)for j,a in enumerate(comb)if row[j])for row in ker]
 for e in ee:assert red(R(e(*sm)))==0
 (D/f'mixed-projective-degree{n}-equations-v1.json').write_text(json.dumps(dict(coordinates=secs,equations=list(map(str,ee)),rank=int(A.rank()),target_section_dimension=16*n**3,automatic_promotions=0),indent=2)+'\n')
 mulstats.append(dict(degree=n,monomials=len(comb),rank=int(A.rank()),kernel_dimension=ker.nrows(),target_dimension=16*n**3))
# Dual lattice: source principal-product pairing J; quotientLambda' and E4 transported exactly.
lat=matrix(QQ,[[QQ(v)for v in row]for row in old['polarization']['quotient_lattice']]);J=block_diagonal_matrix([matrix(QQ,[[0,1],[-1,0]])]*3);E=lat*(4*J)*lat.transpose();dual=E.inverse();smith=matrix(ZZ,-4*dual).smith_form()[0].diagonal();assert all(x in ZZ for x in (4*dual).list())
out=dict(schema='Theory418MixedProjective-v1',status='PASS',automatic_promotions=0,coordinate_count=16,coordinates=secs,source_field=old['field'],support_cases=checks,all_supports_separate_H_orbits=all(r['actual_H_orbits_separated']for r in checks),multiplication=mulstats,polarization_dual=dict(original_form=[list(map(str,r))for r in E],rational_inverse=[list(map(str,r))for r in dual],dual_exponent=4,dual_integral_form=[list(map(int,r))for r in -4*dual],dual_polarization_convention='Positive dual form −4E^-1 on dual lattice; composition polarization is[4].',dual_smith=list(map(int,smith))),remaining=['Determine full saturated P15 ideal beyond retained exact degree2/3 kernels if multiplication deficiencies prevent projective-normal claims.','Compare original coupled fivefold polarization and original134 marking. Picard0/Brauer rigidification is separate.'],seconds=time.time()-start)
(D/'mixed-projective-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',time.time()-start)
