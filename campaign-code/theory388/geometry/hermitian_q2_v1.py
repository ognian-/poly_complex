from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
P=Path(__file__).parent;t=time.time();F=GF(4,'a');a=F.gen();V=VectorSpace(F,4)
lines=[]
for W in V.subspaces(2):
 M=W.basis_matrix();u,v=M.rows()
 if sum(x**3 for x in u)==0 and sum(x**3 for x in v)==0 and sum(u[i]**2*v[i]for i in range(4))==0 and sum(v[i]**2*u[i]for i in range(4))==0:lines.append(M)
assert len(lines)==27
G=matrix(ZZ,27,27,lambda i,j:-1 if i==j else int(lines[i].stack(lines[j]).rank()==3));assert G.rank()==7
# Seven actual lines with unimodular Gram generate Pic of cubic surface.
best=None
for ids in combinations(range(27),7):
 H=G.matrix_from_rows_and_columns(ids,ids)
 if abs(H.det())==1:best=list(ids);break
assert best is not None
H=G.matrix_from_rows_and_columns(best,best);C=G.matrix_from_columns(best)*H.inverse();assert C.denominator()==1 and C*H*C.transpose()==G
key=lambda M:tuple(M.list());idx={key(M):i for i,M in enumerate(lines)};perm=[idx[key(M.apply_map(lambda x:x*x).echelon_form())]for M in lines];T=matrix(ZZ,[C[perm[i]]for i in best]);assert T**2==1 and T*H*T.transpose()==H
I=(T-1).left_kernel_matrix();FI=I*H*I.transpose();seen=set();orbits=[]
for i in range(27):
 if i not in seen:o=sorted({i,perm[i]});seen.update(o);orbits.append(o)
O=matrix(ZZ,[sum((C[i]for i in o),zero_vector(ZZ,7))for o in orbits]);OI=matrix(ZZ,[I.solve_left(r)for r in O]);ind=prod([abs(v)for v in OI.elementary_divisors()if v]);assert ind==1
out={'schema':'theory388-Hermitian-q2-v1','automatic_promotions':0,'receiver':'x0^3+x1^3+x2^3+x3^3=0 overF2; q2 Hermitian cubic surface','lines':[[[str(x)for x in r]for r in M]for M in lines],'line_count':27,'basis_line_indices':best,'gram':[list(map(int,r))for r in H],'full_Picard_rank':7,'Picard_determinant':int(H.det()),'reason_full_integral_Picard':'Smooth cubic surface is blowup ofP2 at6points over algebraic closure, unimodular Picard rank7; actual line sublattice also determinant±1.','frobenius_permutation':perm,'frobenius':[list(map(int,r))for r in T],'fixed_basis':[list(map(int,r))for r in I],'fixed_gram':[list(map(int,r))for r in FI],'fixed_rank':I.nrows(),'fixed_smith':list(map(int,FI.elementary_divisors())),'fixed_det':int(FI.det()),'fixed_orbit_cycle_index':int(ind),'orbits':orbits,'old_q3_transfer_allowed':False,'guard':'Changed characteristic2 cubic rank7 is not characteristic3 K3 rank22 or CM11fivefold.','seconds':time.time()-t}
(P/'Hermitian-q2-v1.json').write_text(json.dumps(out,indent=2)+'\n');print({k:out[k]for k in ['line_count','fixed_rank','fixed_smith','fixed_det','fixed_orbit_cycle_index','seconds']})
