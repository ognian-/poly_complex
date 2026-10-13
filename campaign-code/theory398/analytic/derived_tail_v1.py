from pathlib import Path
import json
import sympy as s
D=Path(__file__).parent
rows=[]
for N in [1,2,4,7]:
 # The finite polynomial-tail test includes its final shift coordinate.
 xi=s.symbols('xi');T=s.Matrix([[0,xi**3],[-xi**2,0]]);delta=s.eye(2)-T
 x=s.Matrix(s.symbols('x:2'));us=[s.Matrix(s.symbols('u%d_0:2'%j))for j in range(N)]
 v=[delta*x+us[0]]+[us[j]-us[j-1] for j in range(1,N)]+[-us[-1]]
 total=sum(v,s.zeros(2,1));assert s.simplify(total-delta*x)==s.zeros(2,1)
 Tv=[-sum(v[j+1:],s.zeros(2,1))for j in range(N)]
 assert all(s.simplify(Tv[j]-us[j])==s.zeros(2,1)for j in range(N))
 vv=[s.Matrix(s.symbols('v%d_0:2'%j))for j in range(N+1)];z=[-sum(vv[j+1:],s.zeros(2,1))for j in range(N)]
 diff=[z[0]]+[z[j]-z[j-1]for j in range(1,N)]+[-z[-1]];tar=[vv[0]-sum(vv,s.zeros(2,1))]+vv[1:]
 assert all(s.simplify(a-b)==s.zeros(2,1)for a,b in zip(diff,tar))
 rows.append({'tail_degree':N,'coefficient_dimension':2,'exact_chain_and_homotopy_identities':True})
# Actual coefficient semilinearity: Frobenius xi->xi^3 does not commute with T.
z=s.symbols('z');T=s.Matrix([[0,z**3],[-z**2,0]]);comm=T.subs(z,z**3)-T
assert comm!=s.zeros(2)
# A covariant h-shift can transport F only after an actual transition square exists.
out={'schema':'Theory398DerivedTailCone-v1','tests':[26,27],'receiver':'Actual E=union_m3^-m product_h Ainf^2, delta=1-S with T_h=[[0,xi_h^3],[-xi_h^2,0]]. W=union_m3^-m c0_I(product_h Ainf^2), each tail converges in every product-I-adic seminorm with a common denominator.','complex':'C0=E directsum W, C1=W, d(x,u)=iota delta(x)+(1-R)u with right shift R.','maps':{'i0':'x -> (x,0)','i1':'y -> (y,0,...)','p0':'(x,u)->x','p1':'v -> sum_j v_j','homotopy':'H(v)=(0,(-sum_(k>j)v_k)_j)'} ,'identities':['p i=id','p d=delta p','d i=i delta','d H=id-i p in degree1','H d=id-i p in degree0'],'proof':'Each coordinate Ainf is I-adically complete and nonarchimedean. A c0 tail is summable in each seminorm; its tails converge to zero. A common denominator remains common under summation. Thus p1,H are continuous on each localized lattice and give a strong deformation retract, retaining H0=kerdelta and H1=cokerdelta with quotient topology.','finite_symbolic_checks':rows,'geometric_section_map':'Every supplied compatible compact section x maps explicitly to (x,0); actual geometric sections and comparison from the original geometric complex remain distinct operands.','weighted_hostile':'Weakening the tail condition to 3^j u_j->0 permits the constant integral tailu_j=1. Its partial sums are not3-adically Cauchy, so p1=sum is undefined. Ordinary unweighted c0, weighted completion, and product tails are not interchangeable.','vertical':'For any continuous actual d_v commuting with delta and acting entrywise, all five displayed maps commute with d_v; homotopy gives the graded total equivalence with conventional signs. A supplied Frobenius must satisfy the actual transition square, not merely act on coefficients.','coefficient_frobenius_commutator':[[str(x)for x in row]for row in comm.tolist()],'frobenius_guard':'With xi sent to xi^3 on the same fixed row, F T-T F has entries xi^9-xi^3 and -xi^6+xi^2, nonzero. An h-changing Frobenius or corrected matrix can reopen this exact obstruction; no original F/V/restriction complex or solid tensor exchange is claimed.','automatic_promotions':0,'native_composition':False}
(D/'derived-tail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('tail cone identities',rows,'F obstruction',comm)
