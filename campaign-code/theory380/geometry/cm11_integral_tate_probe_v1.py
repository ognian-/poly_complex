from sage.all import *
import json,pathlib,itertools
P=pathlib.Path(__file__).parent;K=CyclotomicField(11);z=K.gen();rows=[]
for r in json.load(open('campaign-code/theory379/geometry/cm11-frobenius-fatness-v1.json'))['rows']:
 p=r['p'];pi=sum(K(c)*z**i for i,c in enumerate(r['chosen_root_power_basis']));F=matrix(ZZ,10,10,lambda i,j:(pi*z**j).list()[i] if i<len((pi*z**j).list())else 0);assert F.det()==p**5
 pairs=list(itertools.combinations(range(10),2));W=matrix(ZZ,45,45,lambda a,b:F[pairs[a][0],pairs[b][0]]*F[pairs[a][1],pairs[b][1]]-F[pairs[a][0],pairs[b][1]]*F[pairs[a][1],pairs[b][0]])
 A=W-p*identity_matrix(ZZ,45);D=A.smith_form()[0];diag=[int(abs(x))for x in D.diagonal()];assert A.nullity()==5
 mods={str(ell):45-A.change_ring(GF(ell)).rank()for ell in(2,3,5,11,13,17,19,23,67)if ell!=p}
 idx=next(j for j in range(45)if any((A[i,j]//2)%2 for i in range(45)));ob=[int((A[i,idx]//2)%2)for i in range(45)];assert all(x%2==0 for x in A.list())
 rows.append(dict(prime=p,exterior_basis=[list(v)for v in pairs],integral_H2_fixed_operator=[list(map(int,v))for v in A.rows()],nonlift_mod2_vector=[int(j==idx)for j in range(45)],nonlift_mod2_basis_pair=list(pairs[idx]),nonlift_mod4_obstruction_divided_by2=ob,fixed_mod2_dimension=45,liftable_mod2_dimension=5,Frobenius_H1_power_basis_matrix=[list(map(int,v))for v in F.rows()],H2_fixed_operator_smith=diag,rational_fixed_rank=5,modular_fixed_dimensions={k:int(v)for k,v in mods.items()},eleven_primary_nonzero_smith_valuations=[int(ZZ(x).valuation(11))for x in diag if x],integral_cycle_comparison_claimed=False))
(P/'cm11-integral-tate-probe-v1.json').write_text(json.dumps(dict(rows=rows,automatic_promotions=0),indent=2));print([(x['prime'],x['modular_fixed_dimensions'])for x in rows])
