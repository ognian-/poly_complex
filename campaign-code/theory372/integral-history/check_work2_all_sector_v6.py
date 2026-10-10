from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
import sys,json,random,hashlib
import numpy as np
from scipy.optimize import linprog
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C,theory349_integral as P,theory359_work2 as W
from sage.all import Matrix,ZZ,QQ,vector
cycles=[W.star(v)for v in range(81)]+[C.coordinate_inclusion(3,{I:1},C.RETAINED)for I in C.AXIS_SETS[3]]
mat=np.array([[c.get(a,0)for a in range(324)]for c in cycles],dtype=float)
eq=np.column_stack((mat,np.zeros(85)))
ineq=np.vstack((np.column_stack((np.eye(324),-np.ones(324))),np.column_stack((-np.eye(324),-np.ones(324)))))
weights=[sum(abs(v)for v in c.values())for c in cycles]
def enc(c):return [[a,str(x)]for a,x in sorted(c.items())if x]
def exact_lp(rhs):
 a=linprog(np.r_[np.zeros(324),1.],A_ub=ineq,b_ub=np.zeros(648),A_eq=eq,b_eq=np.array([float(x)for x in rhs]),bounds=[(None,None)]*324+[(0,None)],method='highs',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
 if not a.success:raise ArithmeticError(a.message)
 primal={i:Q(float(v)).limit_denominator(10**9)for i,v in enumerate(a.x[:324])if abs(v)>1e-11}
 dual=[Q(float(v)).limit_denominator(10**7)for v in a.eqlin.marginals]
 combined=C.add(*[(c,q)for c,q in zip(cycles,dual)if q]);norm=sum(abs(v)for v in combined.values());objective=sum((q*v for q,v in zip(dual,rhs)),Q(0));radius=C.inf_norm(primal)
 if [C.evaluate(primal,c)for c in cycles]!=rhs or objective!=radius:
  # Recover a rational vertex from the proposed active face; exact checks alone admit it.
  active=[(i,1 if v>0 else -1)for i,v in enumerate(a.x[:324])if abs(abs(v)-a.fun)<1e-8]
  equations=[[c.get(i,0)for i in range(324)]for c in cycles]+[[int(j==i)for j in range(324)]for i,sign in active]
  target=rhs+[sign*objective for i,sign in active]
  M=Matrix(QQ,equations);pivots=set(M.pivots());freecols=[i for i in range(324)if i not in pivots]
  equations +=[[int(j==i)for j in range(324)]for i in freecols];target +=[Q(str(float(a.x[i])))for i in freecols]
  vertex=Matrix(QQ,equations).solve_right(vector(QQ,target));primal={i:Q(int(x.numerator()),int(x.denominator()))for i,x in enumerate(vertex)if x};radius=C.inf_norm(primal)
 if [C.evaluate(primal,c)for c in cycles]!=rhs or not norm<=1 or objective!=radius:raise ArithmeticError('Exact LP primal/dual attainment failed')
 return dict(radius=radius,primal=primal,dual=dual,dual_cycle=combined,dual_l1=norm,dual_objective=objective,numerical_objective=float(a.fun))
# Required integral-section proof for arbitrary integer periods, not an old-rank trust replay.
B=Matrix(ZZ,84,324,lambda i,j:cycles[i if i<80 else i+1].get(j,0));diag,U,V=B.smith_form();assert all(diag[i,i]==1 for i in range(84)) and B.rank()==84
section=V[:,:84]*U;assert B*section==Matrix.identity(ZZ,84)
def integer_section(n):
 assert sum(n[:81])==0
 m=vector(ZZ,n[:80]+n[81:]);v=section*m;j={i:int(x)for i,x in enumerate(v)if x};assert[C.evaluate(j,c)for c in cycles]==n;return j
rows=[]
for seed in [37211,37212,37213]:
 rng=random.Random(seed)
 base={i:Q(rng.choice([-9,-7,-5,-3,-1,1,3,5,7,9]),500)+Q((i*i+17*i+seed)%97,1000000)for i in range(324)}
 # All actual torus phases substantial; all star coordinates are native nonzero data.
 phases=[Q(1,2),Q(101,200),Q(-49,100),Q(49,100)]
 harmonic=C.add(*[({C.cell_address(v,I):Q(1,27)for v in C.VERTICES},p)for I,p in zip(C.AXIS_SETS[3],phases)])
 integer={i:(11*i+seed)%17-8 for i in range(324)if(11*i+seed)%17!=8};oldprimitive={i:Q((13*i+seed)%31-15,43)for i in range(486)if(13*i+seed)%31!=15}
 f=C.add((base,1),(harmonic,1),(integer,1),(P.arithmetic_delta(2,oldprimitive),1));p=[C.evaluate(f,c)for c in cycles]
 initial=[floor(x+Q(1,2))for x in p[:81]]+[floor(x+Q(1,2))for x in p[81:]]
 assert sum(initial[:81])==0
 first=exact_lp([x-n for x,n in zip(p,initial)]);bound=first['radius'];integer_boxes=[list(range(ceil(x-w*bound),floor(x+w*bound)+1))for x,w in zip(p,weights)]
 assert all(len(s)==1 for s in integer_boxes[:81]);star=[s[0]for s in integer_boxes[:81]];assert sum(star)==0
 alternatives=[]
 for tail in product(*integer_boxes[81:]):
  n=star+list(tail);solution=exact_lp([x-k for x,k in zip(p,n)])
  # Every rational proposal accepted only after exact primal/dual proof.
  alternatives.append((n,solution))
 bestn,best=min(alternatives,key=lambda ns:(ns[1]['radius'],ns[0]));j=integer_section(bestn);r=best['primal'];difference=C.add((f,1),(j,-1),(r,-1));h=P.arithmetic_dual_contraction(3,difference);assert P.arithmetic_delta(2,h)==difference
 assert C.add((f,1),(j,-1),(P.arithmetic_delta(2,h),-1))==r
 assert all(x.denominator==1 for x in P.periods(j).values())
 row=dict(seed=seed,input_f=enc(f),input_periods=[str(x)for x in p],all81_star_values_nonzero=all(x for x in p[:81]),nonzero_star_phase_count=sum(bool(P.centered(x))for x in p[:81]),substantial_torus_phases=[str(P.centered(x))for x in p[81:]],initial_upper_bound=str(bound),integer_candidate_boxes=integer_boxes,allintegerbranches_complete=True,branches=[dict(integer_periods=n,radius=str(s['radius']),primal=enc(s['primal']),dual=[str(q)for q in s['dual']],closed_dual_cycle=enc(s['dual_cycle']),dual_l1=str(s['dual_l1']),exact_objective=str(s['dual_objective']))for n,s in alternatives],selected_integer_periods=bestn,integral_correction=enc(j),full486_primitive=enc(h),residual=enc(r),exact_global_modular_radius=str(best['radius']),all324_equations=True,all85_periods=True,all_integer_period_sectors_covered=True,arbitrary_real_correction_covered=True,source_scalar_or_cut_only_replacement=False)
 rows.append(row);print('global full-phase input',seed,'radius',row['exact_global_modular_radius'],'branches',len(alternatives),'nonzero stars',row['nonzero_star_phase_count'],flush=True)
out=dict(schema='Theory372CompleteIntegerPeriodSectorOptimization-v6',status='PASS',automatic_promotions=0,integral_period_section=dict(matrix_shape=[84,324],Smith_invariants=[1]*84,section_shape=[324,84],all_integer_periods_lift=True,only_relation='sum of81star periods=0'),actual_receiver='324 native C3 entries/486 C2 primitives/all85periods of rank84; retained native C4 absent',general_algorithm='For any rational input f, obtain one finite certified feasible radius U, enumerate all integer n_i within [P_i f-||c_i||1 U,P_i f+||c_i||1 U] subject to sumstar=0, and minimize each fixed-sector rational LP with exact primal/dual certificates. The finite minimum is the full global modular optimum. Integral section supplies actualJ; zero-period contraction supplies actualh. A budget-limited run is not complete.',generic_termination='Finite integer boxes; rational linear programs feasible for every balanced integer-period vector because P has full row rank on balanced rows. Exact rational LP can be solved by finite vertex enumeration, or certified proposals followed by complete exact solver fallback. Script only accepts exact primal/dual certificates and has no unchecked fallback.',implemented_scope='Three current explicit rational inputs where allstar integer boxes are unique and all fourtorus branches exhaustively enumerated. No runtime polynomial bound or universal practical optimization claim.',rows=rows,full_original_parent_closed=False,all_84phase_classification='Finite exact characterization/algorithm now supplied; closed-form classification and practical generic sector enumeration remain pending.',original_polynomial_force_metric_higher_adapters=False)
(O/'all-sector-Work2-receipt-v6.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS')
