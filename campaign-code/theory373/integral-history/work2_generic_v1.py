"""Generic bounded native rational solver. Numerical proposals never certify."""
from pathlib import Path
from fractions import Fraction as Q
from math import ceil,floor
from itertools import product,combinations
import json,sys,time,random,hashlib
import numpy as np
from scipy.optimize import linprog
from sage.all import Matrix,QQ,vector
from sage.numerical.mip import MixedIntegerLinearProgram
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;R=O.parents[2]
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C,theory349_integral as P
cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
matrix=np.array([[c.get(a,0)for a in range(324)]for c in cycles],dtype=float)
labels=C.top_labels(C.DEFAULT_ROOT);sections=C.top_dual(C.DEFAULT_ROOT)
def enc(c):return [[a,str(q)]for a,q in sorted(c.items())if q]
def integer_section(n):
 if len(n)!=85 or any(type(x)is not int for x in n)or sum(n[:81]):raise ValueError('Balanced85literal integer vector')
 coefficients={L:n[L[1]]if L[0]=='boundary'else n[81+C.AXIS_SETS[3].index(L[1])]for L in labels}
 j=C.add(*[(sections[L],q)for L,q in coefficients.items()if q])
 if any(Q(q).denominator!=1 for q in j.values())or[C.evaluate(j,c)for c in cycles]!=n:raise ArithmeticError('Actual section failed')
 return j
def primal_dual_check(rhs,r,y,weights):
 radius=max((abs(r.get(i,0))/weights[i]for i in range(324)),default=Q(0))
 combination=C.add(*[(c,q)for c,q in zip(cycles,y)if q]);norm=sum((abs(q)*weights[i]for i,q in combination.items()),Q(0));objective=sum((a*b for a,b in zip(rhs,y)),Q(0))
 if[C.evaluate(r,c)for c in cycles]!=rhs or norm>1 or objective!=radius:raise ArithmeticError('Exact primal/dual certificate fails')
 return dict(radius=radius,primal=r,dual=y,dual_cycle=combination,dual_norm=norm,objective=objective)
def exact_sector(rhs,weights,allow_ppl=True):
 eq=np.column_stack((matrix,np.zeros(85)));w=np.array([float(x)for x in weights]);ineq=np.vstack((np.column_stack((np.eye(324),-w)),np.column_stack((-np.eye(324),-w))))
 proposal=linprog(np.r_[np.zeros(324),1],A_ub=ineq,b_ub=np.zeros(648),A_eq=eq,b_eq=np.array([float(x)for x in rhs]),bounds=[(None,None)]*324+[(0,None)],method='highs')
 if not proposal.success:raise ArithmeticError('Numerical proposal failed; no mathematical infeasibility inferred')
 y=[Q(float(v)).limit_denominator(10**8)for v in proposal.eqlin.marginals];r={i:Q(float(v)).limit_denominator(10**10)for i,v in enumerate(proposal.x[:324])if abs(v)>1e-12}
 try:return primal_dual_check(rhs,r,y,weights)
 except ArithmeticError:pass
 objective=sum((a*b for a,b in zip(rhs,y)),Q(0))
 active=[(i,1 if x>0 else -1)for i,x in enumerate(proposal.x[:324])if abs(abs(x)-float(weights[i])*proposal.fun)<1e-8]
 equations=[[c.get(i,0)for i in range(324)]for c in cycles]+[[int(j==i)for j in range(324)]for i,s in active];target=rhs+[s*weights[i]*objective for i,s in active]
 try:
  M=Matrix(QQ,equations);pivots=set(M.pivots());free=[i for i in range(324)if i not in pivots]
  equations +=[[int(j==i)for j in range(324)]for i in free];target +=[Q(float(proposal.x[i])).limit_denominator(10**10)for i in free]
  vertex=Matrix(QQ,equations).solve_right(vector(QQ,target));r={i:Q(int(x.numerator()),int(x.denominator()))for i,x in enumerate(vertex)if x}
  return primal_dual_check(rhs,r,y,weights)
 except (ArithmeticError,ValueError):pass
 if not allow_ppl:raise ArithmeticError('Exact active reconstruction failed; bounded proposal abstains')
 # Exact rational optimization is a fallback, with an independently checked dual.
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');z=lp.new_variable(nonnegative=False)
 for c,b in zip(cycles,rhs):lp.add_constraint(sum(v*z[i]for i,v in c.items())==QQ(b))
 lp.add_constraint(z[324]>=0)
 for i,w in enumerate(weights):lp.add_constraint(z[i]<=QQ(w)*z[324]);lp.add_constraint(-z[i]<=QQ(w)*z[324])
 lp.set_objective(z[324]);lp.solve();values=lp.get_values(z);r={i:Q(int(values[i].numerator()),int(values[i].denominator()))for i in range(324)if values.get(i,0)}
 return primal_dual_check(rhs,r,y,weights)
def cut_families(weights):
 cuts=[]
 subsets=[([v],f'single-star.{v}')for v in range(81)]
 for a in range(4):
  for t in range(3):subsets.append(([i for i,v in enumerate(C.VERTICES)if v[a]==t],f'axis-plane.{a}.{t}'))
 for a,b in combinations(range(4),2):
  for s,t in product(range(3),repeat=2):subsets.append(([i for i,v in enumerate(C.VERTICES)if v[a]==s and v[b]==t],f'axis-block.{a}.{b}.{s}.{t}'))
 for subset,name in subsets:
  y=[Q(int(i in subset))for i in range(81)]+[Q(0)]*4;cyc=C.add(*[(cycles[i],1)for i in subset]);norm=sum((abs(q)*weights[a]for a,q in cyc.items()),Q(0));cuts.append((name,y,cyc,norm))
 for i in range(4):
  y=[Q(0)]*85;y[81+i]=1;cuts.append((f'coordinate.{i}',y,cycles[81+i],sum(weights[a]for a in cycles[81+i])))
 return cuts
def solve(f,sector_budget=256,node_budget=100000,weights=None,allow_ppl=True):
 C.chain_guard(3,f,integral=False)
 if type(sector_budget)is not int or sector_budget<1 or type(node_budget)is not int or node_budget<1:raise ValueError('Positive literal budget')
 weights=[Q(1)]*324 if weights is None else list(weights)
 if len(weights)!=324 or any(type(q)not in(int,Q)or q<=0 for q in weights):raise ValueError('324positive rational weights')
 weights=list(map(Q,weights));p=[Q(C.evaluate(f,c))for c in cycles];n=[floor(x+Q(1,2))for x in p]
 balance=sum(n[:81])
 # Initialization repairs the only star relation, then exact sector optimization.
 if balance:
  sign=1 if balance>0 else -1
  for j in range(abs(balance)):
   i=min(range(81),key=lambda i:(abs(p[i]-(n[i]-sign))-abs(p[i]-n[i]),i));n[i]-=sign
 first=exact_sector([x-k for x,k in zip(p,n)],weights,allow_ppl);U=first['radius'];best=(n,first)
 cnorm=[sum((abs(v)*weights[a]for a,v in c.items()),Q())for c in cycles];boxes=[list(range(ceil(x-w*U),floor(x+w*U)+1))for x,w in zip(p,cnorm)]
 cuts=cut_families(weights);lowercuts=[]
 for name,y,cyc,norm in cuts:
  phase=sum((a*b for a,b in zip(y,p)),Q());distance=abs(P.centered(phase));lower=distance/norm if norm else Q(0)
  lowercuts.append(dict(name=name,dual_period_coefficients=[str(a)for a in y],closed_native_cycle=enc(cyc),weighted_cycle_norm=str(norm),phase=str(phase),modular_lower_bound=str(lower)))
 suffixlo=[0]*82;suffixhi=[0]*82
 for i in reversed(range(81)):suffixlo[i]=suffixlo[i+1]+min(boxes[i]);suffixhi[i]=suffixhi[i+1]+max(boxes[i])
 sectors=[];pruned=[];nodes=0;limited=False;errors=[]
 def visit(i,ns,total):
  nonlocal nodes,limited,best
  nodes+=1
  if nodes>node_budget:limited=True;return
  if i<81:
   if not total+suffixlo[i]<=0<=total+suffixhi[i]:return
   for k in boxes[i]:
    if limited:return
    visit(i+1,ns+[k],total+k)
   return
  if total:return
  for tail in product(*boxes[81:]):
   nn=ns+list(tail);rhs=[x-k for x,k in zip(p,nn)];bound=best[1]['radius'];killer=None
   for name,y,cyc,norm in cuts:
    value=abs(sum((a*b for a,b in zip(y,rhs)),Q()))
    if value>norm*bound:killer=dict(cut=name,value=str(value),norm=str(norm),incumbent=str(bound));break
   if killer is not None:pruned.append(dict(integer_periods=nn,exact_cut=killer));continue
   if len(sectors)>=sector_budget:limited=True;return
   try:s=first if nn==n else exact_sector(rhs,weights,allow_ppl)
   except (ArithmeticError,ValueError)as e:limited=True;errors.append(str(e));return
   sectors.append(dict(integer_periods=nn,radius=str(s['radius']),primal=enc(s['primal']),dual=[str(q)for q in s['dual']],dual_cycle=enc(s['dual_cycle']),dual_norm=str(s['dual_norm'])))
   if(s['radius'],nn)<(best[1]['radius'],best[0]):best=(nn,s)
 visit(0,[],0)
 nn,s=best;j=integer_section(nn);difference=C.add((f,1),(j,-1),(s['primal'],-1));h=P.arithmetic_dual_contraction(3,difference)
 if P.arithmetic_delta(2,h)!=difference:raise ArithmeticError('All486primitive comparison failed')
 return dict(status='PARTIAL_BUDGET_OR_EXACT_ORACLE_STOP'if limited else'EXACT_GLOBAL_OPTIMUM',input_f=enc(f),weights=[str(w)for w in weights],periods=[str(x)for x in p],initial_upper_bound=str(U),integer_boxes=boxes,balanced_DFS_nodes=nodes,sector_budget=sector_budget,node_budget=node_budget,all_sectors_exhausted=not limited,solved_sectors=sectors,cut_pruned_sectors=pruned,cut_families=lowercuts,selected_integer_periods=nn,feasible_radius=str(s['radius']),integral_J=enc(j),full486_primitive=enc(h),full324_residual=enc(s['primal']),all324_equations_verified=True,all85_periods_verified=True,oracle_errors=errors,numerical_oracle_authority='proposal only; every result accepted through exact primal/dual equations and exact native section/contraction',cost='Sector and DFS counts plus wall clock only; no total rational arithmetic or bit complexity claim',automatic_promotions=0,full_parent_closed=False)
def run_pilots():
 rows=[]
 for seed,phases in [(37301,[Q(9,20),Q(-7,20),Q(3,10),Q(2,5)]),(37302,[Q(1,2),Q(51,100),Q(-1,2),Q(49,100)])]:
  rng=random.Random(seed);small={a:Q(rng.randrange(-19,20),10000)+Q((13*a+seed)%101,1000000)for a in range(324)}
  harmonic=C.add(*[({C.cell_address(v,I):p/27 for v in C.VERTICES},1)for I,p in zip(C.AXIS_SETS[3],phases)])
  primitive={a:Q((a*19+seed)%37-18,29)for a in range(486)if(a*19+seed)%37!=18};integers={a:(a*5+seed)%13-6 for a in range(324)}
  f=C.add((small,1),(harmonic,1),(P.arithmetic_delta(2,primitive),1),(integers,1));start=time.monotonic();row=solve(f,sector_budget=64,node_budget=100000,allow_ppl=True);row['elapsed_seconds']=time.monotonic()-start;row['seed']=seed;rows.append(row)
  print(seed,row['status'],row['feasible_radius'],len(row['solved_sectors']),len(row['cut_pruned_sectors']),flush=True)
  if seed==37302:
   limited=solve(f,sector_budget=1,node_budget=100000,allow_ppl=True);limited['purpose']='Budget stop is retained as a useful feasible construction and cannot certify global optimality';rows.append(limited)
 out=dict(schema='Theory373GenericBoundedFull84Work2Solver-v1',rows=rows,generic_callable='solve(actual324rationalcochain,sector_budget,node_budget,positive324weightsoptional)',scope='Generic actual rational input; practical certified proposals and balanced DFS/cut pruning. Complete exhaustion proves global optimum; incomplete budgets return only actual feasibleJ/h/residual.',weighted_variants='Weights1 are original native infinity norm; positive rational weights give a separately declared changed norm, retaining the full tensor/observer comparison question.',automatic_promotions=0,full_parent_closed=False)
 (O/'work2-generic-solver-receipt-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':run_pilots()
