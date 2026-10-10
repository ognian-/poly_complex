"""Independent certificate reconstruction: no producer, Sage, LP or floating point."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
from copy import deepcopy
import json,sys,hashlib
O=Path(__file__).resolve().parent;R=O.parents[2];sys.path.insert(0,str(R/'apoly'))
import theory348_integral as C,theory349_integral as P
cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
def dec(rows,N):
 out={};previous=-1
 for a,t in rows:
  if type(a)is not int or not previous<a<N or type(t)is not str:raise ValueError('Literal ordered nativeaddress/rational')
  q=Q(t)
  if not q or str(q)!=t:raise ValueError('Canonical nonzerorational')
  out[a]=q;previous=a
 return out
def check(row):
 f=dec(row['input_f'],324);w=[Q(x)for x in row['weights']]
 if len(w)!=324 or any(x<=0 for x in w):raise ValueError('Actualpositive324weights')
 p=[C.evaluate(f,c)for c in cycles]
 if list(map(str,p))!=row['periods']:raise ValueError('Actualperiodbinding')
 U=Q(row['initial_upper_bound']);norms=[sum((abs(v)*w[a]for a,v in c.items()),Q())for c in cycles]
 boxes=[list(range(ceil(x-U*n),floor(x+U*n)+1))for x,n in zip(p,norms)]
 if boxes!=row['integer_boxes']:raise ValueError('Originalintegerboxbinding')
 solved={};count=0
 for branch in row['solved_sectors']:
  n=branch['integer_periods']
  if len(n)!=85 or any(type(k)is not int for k in n)or sum(n[:81]):raise ValueError('Integersectorbalance')
  r=dec(branch['primal'],324);y=[Q(x)for x in branch['dual']]
  if len(y)!=85:raise ValueError('Full85dual')
  rhs=[x-k for x,k in zip(p,n)];actual=[C.evaluate(r,c)for c in cycles]
  if actual!=rhs:raise ValueError('Primal85equations')
  cyc=C.add(*[(c,q)for c,q in zip(cycles,y)if q]);norm=sum((abs(q)*w[a]for a,q in cyc.items()),Q());objective=sum((a*b for a,b in zip(rhs,y)),Q());rad=max((abs(r.get(i,0))/w[i]for i in range(324)),default=Q())
  if norm>1 or objective!=rad or str(rad)!=branch['radius']:raise ValueError('Exactdualattainment')
  key=tuple(n)
  if key in solved:raise ValueError('Repeatedsector')
  solved[key]=rad;count+=1
 final=Q(row['feasible_radius']);n=row['selected_integer_periods'];j=dec(row['integral_J'],324);h=dec(row['full486_primitive'],486);r=dec(row['full324_residual'],324)
 if any(q.denominator!=1 for q in j.values())or[C.evaluate(j,c)for c in cycles]!=n:raise ValueError('Actualintegralsection')
 if C.add((f,1),(j,-1),(P.arithmetic_delta(2,h),-1))!=r:raise ValueError('Actual324equations/486primitive')
 if max((abs(r.get(i,0))/w[i]for i in range(324)),default=Q())!=final:raise ValueError('Actualradius')
 cuts={}
 for cut in row['cut_families']:
  y=[Q(q)for q in cut['dual_period_coefficients']];cyc=C.add(*[(c,q)for c,q in zip(cycles,y)if q]);norm=sum((abs(q)*w[a]for a,q in cyc.items()),Q())
  if cyc!=dec(cut['closed_native_cycle'],324)or str(norm)!=cut['weighted_cycle_norm']:raise ValueError('Actualcutcycle/norm')
  if C.boundary(3,{a:int(q)for a,q in cyc.items()})!={}:raise ValueError('Nativecutclosedness')
  cuts[cut['name']]=(y,norm)
 pruned={}
 for pr in row['cut_pruned_sectors']:
  nn=pr['integer_periods'];c=pr['exact_cut'];y,norm=cuts[c['cut']];value=abs(sum((a*(x-k)for a,x,k in zip(y,p,nn)),Q()));incumbent=Q(c['incumbent'])
  if str(value)!=c['value']or str(norm)!=c['norm']or not value>norm*incumbent or incumbent<final:raise ValueError('Exactcutprune')
  key=tuple(nn)
  if key in solved or key in pruned:raise ValueError('Repeatedprunedorsector')
  pruned[key]=True
 if row['all_sectors_exhausted']:
  if row['status']!='EXACT_GLOBAL_OPTIMUM':raise ValueError('Completionstatus')
  # This finite checker scope is the new pilots, with unique81starboxes.
  if any(len(b)!=1 for b in boxes[:81]):raise ValueError('Independentpilotportfoliooutsidefrozencheapbudget')
  alln={tuple([b[0]for b in boxes[:81]]+list(tail))for tail in product(*boxes[81:])}
  if set(solved)|set(pruned)!=alln or final!=min(solved.values()):raise ValueError('Incompleteexactintegercoverage')
 else:
  if row['status']=='EXACT_GLOBAL_OPTIMUM':raise ValueError('Budgetpartialpromoted')
 return dict(status='PASS',exact_primal_dual_branches=count,exact_cut_prunes=len(pruned),global_optimality_verified=row['all_sectors_exhausted'],actual_feasible_radius=str(final),all324equations=True,all85periods=True)
receipt=json.loads((O/'work2-generic-solver-receipt-v1.json').read_bytes());checks=[check(r)for r in receipt['rows']];hostiles=[]
for label,mut in [('falsepartialpromotion',lambda r:r.update(status='EXACT_GLOBAL_OPTIMUM')),('alteredinput',lambda r:r['input_f'][0].__setitem__(1,'7')),('alteredprimitive',lambda r:r['full486_primitive'][0].__setitem__(1,'7')),('wrongdual',lambda r:r['solved_sectors'][0].update(dual=['0']*85))]:
 r=deepcopy(receipt['rows'][2]if label=='falsepartialpromotion'else receipt['rows'][1]);mut(r)
 try:check(r)
 except(ValueError,AssertionError)as e:hostiles.append(dict(label=label,rejected=True,reason=str(e)));continue
 raise AssertionError('Hostileaccepted')
out=dict(schema='Theory373FreshWork2IndependentExactReconstruction-v1',status='PASS',checks=checks,hostiles=hostiles,no_LP_or_Sage_or_producer=True,automatic_promotions=0,checker_scope='Newdensepilots,all81starintegerboxesunique; generic arbitraryportfolio solver remains a separate implementation with explicitbudgets',cost='Certificatebranch/prunecounts only; not total rationaloperations orbitcomplexity')
(O/'new-work2-independent-reconstruction-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(out))
