"""Exact necessary Hodge-multiplicity sieve in a new actual curve family."""
import itertools,json,pathlib,collections
P=pathlib.Path(__file__).resolve().parent
n=19;Phi={1,2,4,5,7,8,9,13,16}
def dims(a):return [-1+sum((-k*b)%n for b in a)//n for k in range(1,n)]
def admissible(a):return all(0<=d-int(k in Phi)<=1 for k,d in enumerate(dims(a),1))
rows=[];failure=collections.Counter();passed=[]
for a,b,c in itertools.product(range(1,n),repeat=3):
 d=(-a-b-c)%n
 if d==0:continue
 row=(a,b,c,d);v=dims(row);assert sum(v)==18 and all(v[k-1]+v[n-k-1]==2 for k in range(1,n))
 bad=[k for k,x in enumerate(v,1)if not 0<=x-int(k in Phi)<=1];failure[len(bad)]+=1
 if not bad:passed.append(row)
a=(1,1,5,12);ds=dims(a);assert a in passed
# Independent finite-branch holomorphic differential degree calculation.
finite=(1,1,5);B=sum(finite)
independent=[]
for k in range(1,n):
 j=(-k)%n;upper=(j*B)//n-sum(j*b//n for b in finite)-1
 independent.append(max(0,upper+1))
assert independent==ds
# The previous three-branch class is still a disjoint hostile control.
three=[]
for a0,b0 in itertools.product(range(1,n),repeat=2):
 c0=(-a0-b0)%n
 if c0:
  v=dims((a0,b0,c0)); assert sum(v)==9
  if {k for k,d in enumerate(v,1)if d==1}==Phi:three.append((a0,b0,c0))
assert not three
out=dict(schema='Theory377CM19FourBranchNecessaryType-v1',actual_family='smooth projective normalization of y^19=x(x-1)(x-lambda)^5; lambda != 0,1',branch_exponents=[1,1,5,12],genus=18,E_rank_H1=2,target_Phi=sorted(Phi),holomorphic_multiplicities=ds,residual_type=[k for k,d in enumerate(ds,1)if d-int(k in Phi)==1],ordered_quadruples=sum(failure.values()),necessary_admissible_ordered=len(passed),necessary_admissible_unordered=len({tuple(sorted(x))for x in passed}),failures_by_number_of_characters=dict(failure),admissible_ordered=passed,three_branch_exact_target_matches=three,independent_differential_check=True,actual_B_factor_supplied=False,actual_period_idempotent_supplied=False,mixed_CH2_seed_supplied=False,ordered_nonzero_mixed_surface_period_supplied=False,proof='cm19-fourbranch-proof-v1.md',automatic_promotions=0,native_ports=0)
eigens=[]
for k in range(1,19):
 j=(-k)%19;dim=ds[k-1];eigens.append(sum((5*j//19+m+1-j)%2==0 for m in range(dim)))
qt=[k for k,x in enumerate(eigens,1)if x];rt=[k for k,x in enumerate(ds,1)if x-eigens[k-1]]
assert len(qt)==len(rt)==9 and not any({u*k%19 for k in qt}==Phi or {u*k%19 for k in rt}==Phi for u in range(1,19))
out['actual_lambda_half_involution_test']=dict(lambda_value='1/2',involution='(x,y)->(1-x,-y)',fixed_points=2,quotient_genus=9,quotient_equation='v^19=u^-7(u-1/4),u=(x-1/2)^2,v=y/(x-1/2)',quotient_type=qt,Prym_type=rt,target_matches_under_any_E_automorphism=False)
(P/'CM19-fourbranch-type-sieve-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='admissible_ordered'}))
