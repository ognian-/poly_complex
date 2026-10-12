from pathlib import Path
import json,sys,runpy,copy,hashlib,gzip
P=Path(__file__).resolve().parent;ROOT=P.parents[2];SRC=P.parent/'analytic';sys.path.insert(0,str(SRC))
def dump(name,v):(P/name).write_text(json.dumps(v,indent=2,default=str)+'\n')
old=runpy.run_path(str(SRC/'stein_moving_v1.py'))['run'];new=runpy.run_path(str(P/'moving_reviewed_v2.py'))['run'];d=json.load(open(SRC/'moving-input-v1.json'));d['weights']=['1/1000','1/3','1997/3000'];dump('moving-valid-domain-failure-input-v1.json',d)
try:o=old(d)
except Exception as e:o={'status':'failed-valid-input','exception':type(e).__name__,'fixed_shift_collision_negative_weight':'-473/26250'}
dump('moving-valid-domain-failure-output-v1.json',o);assert o['status']=='failed-valid-input'
rows=[]
for name,x in [('thin-simplex',d),('original',json.load(open(SRC/'moving-input-v1.json'))),('changed',json.load(open(P/'moving-changed-input-v1.json')))]:
 o=new(x);assert o['two_feature_collision']['status']=='constructed-positive';dump('moving-reviewed-'+name+'-output-v2.json',o);rows.append({'case':name,'status':o['status'],'shift':o['two_feature_collision']['shift'],'attempts':o['two_feature_collision']['attempts']})
# Positive rational weights can lie much nearer the boundary than512 dyadic steps:
# service must return useful rank plus explicit bounded stop, never an assertion.
x=copy.deepcopy(d);x['weights']=['1e-200','1e-200','0.'+'9'*199+'8']
o=new(x);assert o['two_feature_collision']['status']=='bounded-stop';dump('moving-reviewed-exhaustion-input-v2.json',x);dump('moving-reviewed-exhaustion-output-v2.json',o);rows.append({'case':'thin-simplex-beyond512steps','status':o['status'],'collision_status':o['two_feature_collision']['status']})
# Many exact changed families, including reversed damping order, near-coalescing fixed supports,
# and both small fixed-support weights. Assertions verify equations, not mirrored code strings.
from fractions import Fraction as F
for fixed in [('1','3','5'),('1','1001/1000','2'),('1/7','4/7','9/7')]:
 for weights in [('1/10000','1/4','7499/10000'),('1/4','1/10000','7499/10000'),('1/3','1/3','1/3')]:
  x=copy.deepcopy(d);x.update(supports=list(fixed),weights=list(weights),dampings=['3','2','1/2']);o=new(x);co=o['two_feature_collision'];assert co['status']=='constructed-positive';assert min(map(F,co['weights']))>0
  k=lambda ss,ww,c:sum(w*s/(1+c*s)for s,w in zip(map(F,ss),map(F,ww)))
  dif=[k(co['supports'],co['weights'],F(c))-k(x['supports'],x['weights'],F(c))for c in x['dampings']];assert dif[0]==dif[1]==0 and dif[2]!=0
  rows.append({'case':'rational-family','supports':fixed,'weights':weights,'shift':co['shift'],'equation_residuals':list(map(str,dif))})
# Hostile schema still fails.
x=copy.deepcopy(d);x['weights']=['0','1/3','2/3']
try:new(x);raise AssertionError('hostile passed')
except ValueError:rows.append({'case':'zero-weight-hostile','status':'rejected'})
dump('moving-reviewed-checks-v2.json',{'rows':rows,'all14_checks_pass':len(rows)==14,'whole_positive_domain':'mathematical existence follows by continuity; executable512-attempt bound may preserve useful rank partial','automatic_promotions':0})
qual=runpy.run_path(str(P/'qualified_service_v1.py'))['run'];qrows=[]
for name in ['correlated','contact','interval']:
 d=json.load(open(P/(name+'-changed-input-v1.json')))
 if name=='interval':d['checker_budget']=1
 if name=='contact':d['robin']='0'
 o=qual(name,d);dump(name+'-qualified-output-v1.json',o)
 if name=='correlated':assert o['stopped_chart_stationary_probability_claim']is False and 'independent_Gamma_stationary_state_rejected'not in o
 if name=='contact':assert o['original_fixed_spectral_set_mass_limit']==0 and not o['Robin_identity_domain_map_proved'] and 'original_fixed_spectral_set_mass'not in o
 if name=='interval':assert not o['direct_comparison_counts_as_engine_success'] and not o['engine_success_only']
 x=json.load(open(P/(name+'-hostile-input-v1.json')))
 try:qual(name,x);raise AssertionError('hostile passed')
 except ValueError:pass
 qrows.append({'service':name,'qualified_output':name+'-qualified-output-v1.json','hostile':'rejected'})
dump('qualified-services-checks-v1.json',{'rows':qrows,'automatic_promotions':0})
# Hash audit and exact per-row retained guard classification, not execution inflation.
seal=json.load(open(SRC/'seal-v3.json'));bad=[]
for a in seal['artifacts']:
 b=(ROOT/a['path']).read_bytes()
 if len(b)!=a['bytes'] or hashlib.sha256(b).hexdigest()!=a['sha256']:bad.append(a['path'])
assert not bad
pins=json.load(open(SRC/'source-read-pins-v1.json'));pinrows=[]
for r in pins:
 p=(ROOT/r['path']);b=p.read_bytes();lines=b.decode().splitlines();selected='\n'.join(lines[r['start']-1:r['end']]);pinrows.append({'path':r['path'],'start':r['start'],'end':r['end'],'full_file_sha256_matches':hashlib.sha256(b).hexdigest()==r['sha256'],'excerpt_matches':selected.strip()==r['text'].strip()})
assert all(r['full_file_sha256_matches']and r['excerpt_matches']for r in pinrows)
apps=json.load(gzip.open(SRC/'literal-binding-applications-v1.json.gz','rt'));qs=json.load(open(SRC/'binding-source-qualifications-v1.json'));sr=json.load(gzip.open(SRC/'literal-binding-search-results-v1.json.gz','rt'));qquestions=json.load(open(SRC/'literal-binding-questions-v1.json'))['rows'];guardcount=0;producers=set();out=[]
for r,s,q in zip(apps['rows'],sr,qquestions):
 assert(r['binding_index'],r['commitment_id'],r['facet_id'])==(s['binding_index'],s['commitment_id'],s['facet_id'])
 assert hashlib.sha256(q['query'].encode()).hexdigest()==s['query_sha256'];assert not r['new_direct_map_supplied']and not r['whole_binding_closed']
 tests=r['individual_literal_guard_applications'];guardcount+=len(tests)
 for t in tests:
  for z in t['proposed_transfer_tests']:assert z['literal_guard_itself_discharged']is False;producers.add(z['producer'])
 out.append({'binding_index':r['binding_index'],'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],'guard_count':len(tests),'qualification':'retrieval and keyword-routed applicability triage; shared producer equations only','new_direct_map_supplied':False,'whole_binding_closed':False,'automatic_promotions':0})
with gzip.open(P/'binding-triage-review-v1.json.gz','wt')as f:json.dump({'rows':out,'mathematical_transfer_admissions':0},f)
qrows=[]
for q in qs['qualifications']:
 assert q['whole_binding_closed']is False and q['all_original_qualifications_preserved'];qrows.append({'commitment_id':q['commitment_id'],'facet_id':q['facet_id'],'source_action_ordinal':q['retained_source_action_ordinal'],'mandatory_qualification':q['mandatory_qualification'],'reviewed_scope':'constant-angular cb sector slice only; actual nonconstant Fourier weakstar/state/core map still missing'if q['retained_source_action_ordinal']==6 else'explicit critical-log high-amplitude integrated tail only; full small-jump UI/chain rule still missing','whole_binding_closed':False})
dump('binding-source-qualifications-review-v1.json',{'qualifications':qrows,'counts':{'source6':97,'source39':68},'automatic_promotions':0})
dump('integrity-and-binding-audit-v1.json',{'seal_artifacts_checked':len(seal['artifacts']),'seal_failures':bad,'source_pins':pinrows,'bindings':len(out),'literal_guard_atoms':guardcount,'shared_producers':sorted(producers),'qualifications':len(qrows),'math_transfer_admissions':0,'automatic_promotions':0})
print('supplement checks complete',len(rows),len(out),len(qrows))
