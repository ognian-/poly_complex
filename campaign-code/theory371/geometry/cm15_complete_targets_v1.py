"""Actual genus-seven A15, all12 rational exceptional directions and joint lattice."""
import pathlib,json,hashlib,itertools,math,datetime
from sage.all import matrix,ZZ,QQ,CyclotomicField
P=pathlib.Path(__file__).parent

def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ram(k):return {1:1,3:-2,5:-4,15:8}[math.gcd(k,15)]
def sg(v):return (-1)**sum(v[i]>v[j]for i in range(len(v))for j in range(i+1,len(v)))
U=[1,2,4,7,8,11,13,14];H=matrix(ZZ,[[1 if (u*a)%15<=7 else -1 for a in range(1,15)]for u in U]);labels=list(range(1,15));subs=list(itertools.combinations(range(14),4));perms=list(itertools.permutations(range(4)))
inv=[w for w in itertools.combinations(labels,4)if all(sum(H[r,a-1]for a in w)==0 for r in range(8))]
div=[w for w in inv if all(15-a in w for a in w)];exceptional=[w for w in inv if w not in div];assert len(inv)==33 and len(div)==21 and len(exceptional)==12
orbits=[];left=set(exceptional)
while left:
 w=min(left);orb=sorted({tuple(sorted((u*a)%15 for a in w))for u in U});st=[dict(u=u,ordered=[(u*a)%15 for a in w],sign=sg([(u*a)%15 for a in w]))for u in U if tuple(sorted((u*a)%15 for a in w))==w];orbits.append(dict(representative=list(w),supports=[list(a)for a in orb],stabilizer=st));left.difference_update(orb)
assert sorted(len(o['supports'])for o in orbits)==[4,8]
K=CyclotomicField(15);z=K.gen();anti=[];anti_vectors=[];rank=0
for k in range(1,8):
 c=z**k-z**(11*k);vec=list(c)
 if matrix(QQ,anti_vectors+[vec]).rank()>rank:anti.append(k);anti_vectors.append(vec);rank+=1
assert rank==4
rows=[];names=[];rawg=[];rawrows=[]
for orb in orbits:
 w=orb['representative'];ks=range(8)if len(orb['supports'])==8 else anti
 for k in ks:
  v=[]
  for js in subs:
   if len(orb['supports'])==8:coef=sum(sg(perm)*ram(k+sum(w[i]*js[perm[i]]for i in range(4)))for perm in perms)
   else:coef=sum(sg(perm)*(ram(k+sum(w[i]*js[perm[i]]for i in range(4)))-ram(11*k+sum(w[i]*js[perm[i]]for i in range(4))))for perm in perms)
   v.append(coef)
  g=math.gcd(*[abs(a)for a in v]);assert g>0;rawrows.append(v);rawg.append(g);rows.append([a//g for a in v]);names.append(dict(orbit_size=len(orb['supports']),representative=w,coefficient_power=k,coefficient='zeta^k'if len(orb['supports'])==8 else'zeta^k-zeta^(11k)',individual_trace_gcd=g))
M=matrix(ZZ,rows);assert M.rank()==12
print('12 exact targets; saturating actual1001-coordinate row lattice',flush=True)
B=M.row_module().saturation().basis_matrix();assert B.nrows()==12 and B.ncols()==1001 and B.rank()==12
D=M.smith_form(transformation=False);Db=B.smith_form(transformation=False);diagonal=[abs(int(D[i,i]))for i in range(12)];bd=[abs(int(Db[i,i]))for i in range(12)];assert bd==[1]*12
piv=list(B.change_ring(QQ).pivots());assert len(piv)==12
T=M.matrix_from_columns(piv)*B.matrix_from_columns(piv).inverse();assert all(a.denominator()==1 for a in T.list()) and T*B==M
Tb=B.matrix_from_columns(piv)*M.matrix_from_columns(piv).inverse();assert Tb*M==B
# A distinct cyclotomic determinant/field-trace calculation checks every selected pivot.
fieldchecks=[]
for r,name in enumerate(names):
 w=name['representative'];k=name['coefficient_power'];c=z**k if name['orbit_size']==8 else z**k-z**(11*k)
 for j in piv:
  js=subs[j];value=int((c*matrix(K,[[z**(a*t)for t in js]for a in w]).det()).trace());assert value==rawrows[r][j];fieldchecks.append(dict(target=r,coordinate=j,exact_trace=value))
primitive_labels=U;primitive_half=[1,2,4,7];HP=matrix(ZZ,[[1 if (u*a)%15 in primitive_half else-1 for a in primitive_labels]for u in U]);assert HP.rank()==4
out=dict(schema='Theory371CM15CompleteExceptionalLattice-v1',status='PASS',before_constructor=pin(P/'before-constructor-seal-v3.json'),timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),carrier='FULL A15=Jac(smooth projective y²=x15−1), genus7/H1rank14; primitive factorX15 dimension4 distinct',actual_marking='delta0,...,delta13 adjacent finite branch arcs, inherited physically integral unimodularA14 marking; dual wedge coordinates lexicographic increasing indices',Hodge_sign_matrix=[list(map(int,row))for row in H],full_Hg_rank=int(H.rank()),all_H4_invariant_supports=[list(w)for w in inv],divisor_generated_supports=[list(w)for w in div],exceptional_support_orbits=orbits,anti_sigma11_basis_powers=anti,targets=names,coordinate_subsets=[list(w)for w in subs],primitive_individual_targets=rows,raw_trace_gcds=rawg,row_rank=12,individual_target_lattice_smith=diagonal,index_in_joint_saturation=int(math.prod(diagonal)),joint_saturated_exceptional_basis=[list(map(int,row))for row in B],joint_basis_smith=bd,individual_to_saturated=[list(map(int,row))for row in T],saturated_to_individual=[[str(a)for a in row]for row in Tb],exact_saturation_identity='T*B=M; Tb*M=B; B Smith invariants all1 in actualZ^1001, so B spans rational exceptional space intersectZ^1001',selected_independent_coordinate_columns=piv,independent_cyclotomic_trace_checks=fieldchecks,primitive_factor_Hodge_sign_matrix=[list(map(int,row))for row in HP],primitive_factor_Hg_rank=int(HP.rank()),primitive_factor_NS_power_dimension='4*n^2',primitive_factor_Hodge_polynomial='(sum_{k=0}^n binomial(n,k)^2 t^k)^4',all_power_claims_are_rational_cycle_classes_not_Chow_ring=True,integral_isogeny_splitting_claimed=False,algebraic_exceptional_cycles_supplied=False,native_standing_Hodge_gate_discharge=False,automatic_promotions=0)
(P/'CM15-complete-exceptional-lattice-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='PASS',orbit_sizes=[len(o['supports'])for o in orbits],anti_basis=anti,target_rank=12,joint_index=out['index_in_joint_saturation'],smith=diagonal,pins=pin(P/'CM15-complete-exceptional-lattice-v1.json'))))
