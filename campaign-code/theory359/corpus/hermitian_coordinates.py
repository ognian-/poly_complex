"""New all-generator integral coordinates against the actual dimension4 basis."""
from pathlib import Path
import json,hashlib
from sage.all import GF,matrix,QQ,ZZ,lcm
D=Path(__file__).resolve().parent
x=json.loads((D/'hermitian-fourfold.json').read_text())
F=GF(4,'a');a=F.gen();elts=[F(0),F(1),a,a+1]
P=[matrix(F,[[elts[z]for z in row]for row in A])for A in x['literal_planes']]
B=[P[i]for i in x['chosen_gram_indices']]
G=matrix(QQ,x['integral_intersection_gram']);Gi=G.inverse()
def ip(A,C):return ZZ((1-(-2)**(6-A.stack(C).rank()))//3)
coords=[]
for j,A in enumerate(P):
 v=matrix(QQ,23,1,[ip(C,A)for C in B]);c=Gi*v
 assert (c.transpose()*G*c)[0,0]==3
 coords.append(list(c.column(0)))
D0=lcm([y.denominator()for c in coords for y in c]);M=matrix(ZZ,[[D0*y for y in c]for c in coords]).transpose();ed=list(map(int,M.elementary_divisors()));prod=1
for z in ed:prod*=z
index=int(D0**23//prod)
out=dict(schema='Theory359ActualHermitianAllPlaneCoordinates-v1',input_sha256=hashlib.sha256((D/'hermitian-fourfold.json').read_bytes()).hexdigest(),actual_generator_count=len(P),coordinate_common_denominator=int(D0),integer_coordinate_smith=ed,index_chosen_basis_in_all_generators=index,all_generator_lattice_discriminant=x['gram_determinant']//index**2,coordinates=[[[int(y.numerator()),int(y.denominator())]for y in c]for c in coords],independent_field_arithmetic='Sage GF4 rather than census bit-arithmetic',written_authority_guard='Exact coordinate-selfintersection identities and fullmiddleBetti23 sourceupperbound needed toidentify rational class coordinates; no numericaloverlattice saturation fromdiscriminant4',possible_integral_numerical_overlattice_index_bound=int(ZZ(x['gram_determinant']//index**2).isqrt()),automatic_promotions=0)
(D/'hermitian-all-plane-coordinates.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('D',D0,'basis/fullindex',index,'allgramdisc',out['all_generator_lattice_discriminant'],'possibleambientindex',out['possible_integral_numerical_overlattice_index_bound'],flush=True)
