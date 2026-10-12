"""Packet integrity and mathematical-output predicates, not automatic promotion."""
import json,gzip,hashlib,pathlib,fractions
P=pathlib.Path(__file__).parent;checks=[];F=fractions.Fraction
def add(n,v):
 assert v,n
 checks.append(n)
r=json.load(open(P/'proposed-records-v1.json'))['records'];add('all20 assigned tests',sorted(x['ordinal']for x in r)==[8,9,10,11,12,13,14,26,27,30,34,35,41,45,49,52,59,62,64,65]);add('all parents remain open',all(not x['full_parent_closed']for x in r))
s=json.load(open(P/'source-action-results-v1.json'));add('12 owned source actions',sorted(x['source_action_ordinal']for x in s['rows'])==[3,4,5,6,7,14,28,29,38,39,40,45]);add('source13 no duplicated credit',s['coordinated_source13']['analytic_paper_execution_credit']==0)
for k in [1,2]:
 x=json.load(open(P/f'thorin-refine{k}-output-v1.json'));add(f'original Hessian{k} indefinite determinant',F(x['Hessian_det'][1])<0);add(f'original Hessian{k} positive weight',F(x['fixed_support_weight_hessian'][0])>0);add(f'near-endpoint moment{k} positive',F(x['moments'][0]['moment'][0])>0)
x=json.load(open(P/'angular-certificate-v1.json'));add('actual nonconstant epsilon',x['epsilon']=='1/1000000');add('all angular gradients negative',all(F(z['full_gradient_numerator'][1])<0 for z in x['certified_rows']))
x=json.load(open(P/'population-output-v1.json'));add('new population upper below1.987',F(x['binary_reset_ratio'][1])<F(1987,1000));add('source actual stationary endpoints',F(x['stationary_derivative_numerator_endpoints'][0][1])<0<F(x['stationary_derivative_numerator_endpoints'][1][0]))
for name in ['positive','changed']:
 x=json.load(open(P/f'pb-{name}-output-v1.json'));add('PB actual form '+name,x['eigenbasis_rank']in[8,16])
for name in ['hostile','zero']:add('PB hostile '+name,json.load(open(P/f'pb-{name}-output-v1.json'))['status']=='rejected')
for i in range(6):add('jointGamma contract'+str(i),json.load(open(P/f'law-contract-{i}-output-v1.json'))['status']==('checked-shared-Gamma-ratio-law'if i<2 else'rejected'))
x=json.load(open(P/'trajectory-probe-v2.json'));add('actual equal ranked/symbolic calls',x['actual_calls_each_arm']==6);add('no fabricated learned gain',not x['ranking_gain_claimed']and not x['readiness'])
x=json.load(open(P/'native-receipt-v1.json'));add('actual current native3calls',x['checker_calls']==3);add('compressed native below100MB',(P/'native-output-v1.json.gz').stat().st_size<100_000_000)
x=json.load(open(P/'binding-handoff-v1.json'));add('950 bindings preserved',x['count']==950);add('950 no fictional executions',all(not r['new_original_literal_predicate_executed']for r in x['rows']))
# Verify all literal local/source evidence pins recursively with content caching.
cache={};np=0
for name in ['proposed-records-v1.json','source-action-results-v1.json','supplemental-source-results-v1.json','callable-contracts-v1.json','successor-v1.json','binding-handoff-v1.json','source-read-pins-v1.json']:
 def walk(x):
  global np
  if isinstance(x,dict):
   if isinstance(x.get('path'),str)and 'sha256'in x and 'bytes'in x:
    p=pathlib.Path(x['path'])
    if p not in cache:
     b=p.read_bytes();cache[p]=(hashlib.sha256(b).hexdigest(),len(b))
    assert cache[p]==(x['sha256'],x['bytes']),(name,p)
    np+=1
   for v in x.values():walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(json.load(open(P/name)))
add('all referenced pins exact',True)
files=[]
for p in P.rglob('*'):
 if p.is_file()and '__pycache__'not in str(p):
  add('size '+p.name,p.stat().st_size<100_000_000)
  if p.suffix=='.json':json.load(open(p))
  files.append(p)
report={'schema':'Theory391AnalyticValidation-v1','status':'PASS','checks':checks,'check_count':len(checks),'verified_pin_occurrences':np,'distinct_pin_files':len(cache),'all_files_below100MB':True,'automatic_promotions':0}
(P/'validation-v1.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items()if k!='checks'}))
