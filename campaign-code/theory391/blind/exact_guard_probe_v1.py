from fractions import Fraction
from pathlib import Path
import sys,json,hashlib
view=Path(sys.argv[1]);out=Path(sys.argv[2]);sys.path.insert(0,str(view/'apoly'))
import theory368_live_search_current as backend
from theory261_search import ObjectRegistry
engine=backend.legacy.native_engine([])
rows=[]
for client,target in [('classical-hodge','GlobalAlgebraicCycleRealization'),('categorical-kahler','NativeCategoricalKahlerComparison'),('discrete-lie','EquivariantGlobalization'),('condensed-perfectoid','PerfectoidComparisonNerve')]:
 for sort in ['SourceCard',target]:
  try:
   ObjectRegistry([{'id':'hostile','type':sort,'value':{'claimed_target':target,'certificate':True}}],extra_raw_types=engine.registry.raw_types)
   rows.append({'client_id':client,'input_sort':sort,'rejected':False})
  except ValueError as e:rows.append({'client_id':client,'input_sort':sort,'rejected':True,'reason':str(e)})
positive=backend.legacy.native_engine([{'id':'endpoint','type':'EndpointChartInput','value':{'block':'first','chart':'slope'}}])
bound=positive.translate({'interface':'endpoint-chart','inputs':['endpoint']})
mismatch=positive.translate({'interface':'finite-Jordan-Roos','inputs':['endpoint']})
a=Fraction(1,2);det=1-a*a
math_controls={
 'categorical-kahler':{'same_diagonal':[1,1],'off_diagonal_pair':[str(a),str(-a)],'positive_principal_minors':['1',str(det)],'distinct_full_matrices':a!=-a,'meaning':'Exact equal-diagonal positive matrices do not determine a unique full response.'},
 'discrete-lie':{'group':'C2','free_two_point_action':{'orbit_count':1,'stabilizer_orders':[1,1]},'trivial_one_point_action':{'orbit_count':1,'stabilizer_orders':[2]},'same_orbit_count':True,'different_isotropy':True,'meaning':'An orbit singleton does not determine the action groupoid.'},
 'condensed-perfectoid':{'authority':'elementary symbolic argument, with finite samples only illustrative','finite_distinct_primes':[2,3,5,7,11],'argument':'Every finite sum in Q tensor_Z product_n Z has one common denominator D, so every image coordinate lies in D^{-1}Z. For infinitely many distinct primes p_n, the sequence 1/p_n has no such D, since only finitely many primes divide D. Hence the ordinary tensor/product exchange is not surjective.','guard':'This concerns ordinary Z-modules; it neither proves nor refutes a completed/solid exchange with extra hypotheses.'},
 'classical-hodge':{'authority':'typed guard only','meaning':'The raw registry rejects SourceCard and the desired cycle-realization certificate as supplied input. No algebraicity theorem follows from this software guard.'}}
result={'schema':'Theory391ExactGuardAdvisory-v1','automatic_promotions':0,'backend':'theory368_live_search_current','backend_native_engine':'theory368_live_search_current.legacy.native_engine','native_rules':len(engine._rules),'native_interfaces':len(engine._interfaces),'raw_input_guard_results':rows,'positive_registered_interface_binding':bound,'wrong_registered_sort_binding':mismatch,'mathematical_hostile_controls':math_controls,'authority':'exact raw registry/type binding checks and elementary independent hostile witnesses; no benchmark obligation discharged','scope':'Separately callable exact native engine shared by pinned current backend, executed in documented policy-bound view; full public-operator target-sort probes recorded separately.'}
assert all(r['rejected'] for r in rows)
assert bound['status']=='bound'
assert mismatch['status']!='bound'
assert det>0
(out/'exact-guards-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({'raw_guards_rejected':len(rows),'positive_binding':bound['status'],'wrong_sort_status':mismatch['status'],'native_rules':len(engine._rules),'native_interfaces':len(engine._interfaces),'automatic_promotions':0}))
