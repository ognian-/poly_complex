from pathlib import Path
import json,gzip
from sage.all import matrix,ZZ,QQ,lcm
D=Path(__file__).resolve().parent;r=json.load(gzip.open(D/'lie-weight10-integral-v1.json.gz','rt'));M=matrix(ZZ,r['matrix']);print('torsion',r['smith'].count(2),flush=True)
Sat=M.transpose().row_module().saturation();K=Sat.basis_matrix().transpose();X=M.solve_right(K);assert M*X==K
j=next(j for j in range(K.ncols())if any(x not in ZZ for x in X.column(j)));v=K.column(j);den=lcm([x.denominator()for x in X.column(j)]);assert den==2
# An actual primitive missing weight10 cycle gives a new labelled weight11 face after bracketing x.
s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('ws=[w for w in words(9)')],ns);basis,words,lyndon,sub,faces,add,br,var=[ns[k]for k in('basis','words','lyndon','sub','faces','add','br','var')];ws=sorted(w for w in words(10)if lyndon(w));z={}
for c,w in zip(v,ws):z=add(z,basis(w),c)
assert all(not sub(z,f)for f in faces);nextz=br(z,var('x'));assert nextz and all(not sub(nextz,f)for f in faces)
def enc(x):return[dict(word=list(w),coefficient=int(c))for w,c in sorted(x.items())]
out=dict(schema='Theory384Weight10SaturationWitness-v1',saturated_rank=K.ncols(),quotient_smith=r['smith'],torsion_twos=r['smith'].count(2),index=str(2**r['smith'].count(2)),primitive_cycle_Lyndon=[int(x)for x in v],twice_cycle_boundary_coefficients=[int(2*x)for x in X.column(j)],not_in_old_lattice=any(x not in ZZ for x in X.column(j)),unique_boundary_coordinates=[str(x)for x in X.column(j)],primitive_cycle_associative=enc(z),next_weight11_face=enc(nextz),all_faces_zero=True,next_matching='Add weight10 integral saturation filler S with d0(S)=z,d1=d2=d3=0; then bracket [S,s(x)] has face0=[z,x]. Preserve labels0000 and1111 separately.',saturation_basis=[list(row)for row in K.rows()],full_next_weight11_kernel=False,automatic_promotions=0)
(D/'lie-weight10-saturation-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('primitive denominator',den,'weight11 terms',len(nextz),flush=True)
