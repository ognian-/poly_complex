"""Frobenius on actual 112 Hermitian lines; saturated invariant sublattice."""
from sage.all import *
from pathlib import Path
import json,gzip,time
P=Path(__file__).parent;t=time.time();d=json.loads(gzip.decompress(Path('campaign-code/theory386/geometry/hermitian-q3-r2-certificate-v1.json.gz').read_bytes()))
R=PolynomialRing(GF(3),'t');F=GF(9,'a',modulus=R.gen()**2+1);a=F.gen()
lines=[matrix(F,[[sum(F(c)*a**i for i,c in enumerate(x))for x in row]for row in M])for M in d['lines']]
key=lambda M:tuple(M.list());idx={key(M):i for i,M in enumerate(lines)}
perm=[idx[key(M.apply_map(lambda x:x**3).echelon_form())]for M in lines];assert all(perm[perm[i]]==i for i in range(112))
G=matrix(ZZ,d['gram']);U=matrix(ZZ,d['unimodular_row_transform']);B=matrix(ZZ,d['quotient_gram']);coords=U.inverse()[:,:22]
Pmat=matrix(ZZ,112,112,{(i,perm[i]):1 for i in range(112)});M=(U[:22,:]*Pmat*coords).change_ring(ZZ);assert M**2==1 and M*B*M.transpose()==B
Z=(M-1).left_kernel().basis_matrix();H=Z*B*Z.transpose();assert Z.nrows()==12
# Generated F3 cycles: every fixed line and orbit sum. Compare their full integral image with fixed lattice.
seen=set();orbits=[]
for i in range(112):
 if i in seen:continue
 o=sorted({i,perm[i]});seen.update(o);orbits.append(o)
C=matrix(ZZ,[sum((coords[i]for i in o),vector(ZZ,22))for o in orbits]);V=matrix(QQ,[Z.solve_left(v)for v in C.rows()]);assert all(v.denominator()==1 for v in V.list());I=V.change_ring(ZZ).row_module();smith=list(map(int,V.change_ring(ZZ).smith_form()[0].diagonal()));index=abs(prod(smith[:12]));
# Points over F3: direct projective enumeration gives trace consistency with rank12.
pts=[]
for first in range(4):
 for tail in cartesian_product([list(GF(3))]*(3-first)):
  v=[GF(3)(0)]*first+[GF(3)(1)]+list(tail)
  if sum(x**4 for x in v)==0:pts.append(list(map(int,v)))
assert len(pts)==16
out=dict(schema='Theory387HermitianFrobeniusDescent-v1',receiver='sum x_i^4=0 in P3 over F3; actual112 F9 lines',permutation=perm,orbits=orbits,fixed_lines=sum(len(o)==1 for o in orbits),orbit_pairs=sum(len(o)==2 for o in orbits),quotient_basis_transform=d['unimodular_row_transform'][:22],frobenius_matrix=[list(map(int,r))for r in M.rows()],fixed_integral_basis=[list(map(int,r))for r in Z.rows()],fixed_rank=12,anti_rank=10,fixed_gram=[list(map(int,r))for r in H.rows()],fixed_determinant=int(H.det()),fixed_smith=list(map(int,H.elementary_divisors())),orbit_cycle_index_in_fixed_lattice=int(index),orbit_cycle_smith=smith[:12],rational_points_F3=len(pts),trace_Tate_H2=2,geometric_NS_rank22_input=True,field_of_definition_descent='Orbit sums are actual F3 cycles. Equality with all fixed NS depends on displayed index; no characteristic-zero transport.',automatic_promotions=0,seconds=time.time()-t)
(P/'Hermitian-F3-descent-v1.json').write_text(json.dumps(out,indent=2));print('PASS', {k:out[k]for k in ['fixed_lines','orbit_pairs','fixed_rank','fixed_determinant','orbit_cycle_index_in_fixed_lattice','seconds']},flush=True)
