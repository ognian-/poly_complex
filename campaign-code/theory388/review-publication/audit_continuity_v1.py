"""Independent literal-preservation and prospective-probe audit, no math promotion."""
import json,gzip,hashlib,collections,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;version=sys.argv[1]if len(sys.argv)>1 else'v3';D='campaign-code/theory388/continuity-review/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ptr(o,p):
 for t in p.split('/')[1:]:o=o[int(t)]if isinstance(o,list)else o[t.replace('~1','/').replace('~0','~')]
 return o
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
checks=[]
def ck(n,v):checks.append(dict(check=n,passed=bool(v)))
sp=D+'complete-binding-supplement-'+version+'.json.gz';summary=read(D+'summary-'+version+'.json');S=read(sp)['rows'];W=read('campaign-code/theory387/successor-prep/whole-view-assignment-v2.json');B=W['operative_binding_assignments']
ck('2290 literal binding pairs and order retained',len(S)==len(B)==2290 and all((s['commitment_id'],s['facet_id'],s['operative_incidence_index'])==(b['commitment_id'],b['facet_id'],b['operative_incidence_index'])for s,b in zip(S,B)))
ck('63 parents and556 facets',len({s['commitment_id']for s in S})==63 and len({s['facet_id']for s in S})==556)
ck('all literal questions nonempty',all(s['literal_original_question']for s in S))
ck('all exact missing inputs nonempty',all(s['exact_missing_input']for s in S))
ck('all active historical context lists retained exactly',all(s['all_historical_context_indices']==b['all_historical_context_indices']for s,b in zip(S,B)))
active=set(i for s in S for i in s['all_historical_context_indices']); inv=read(W['inventory']['path']) if 'path'in W['inventory'] else read(W['inventory']['manifest']['path'])
complete=W['completed_whole_inputs']['assignments'];done=set(i for c in complete for i in inv['incidences'][c['operative_incidence_index']]['context_indices'])
ck('5213 active plus94 completed contexts disjointly preserve5307',len(active)==5213 and len(done)==94 and not active&done and len(active|done)==5307)
ck('zero guard/facet/parent closures or independent experiment claims',all(s['original_guard_discharged']is False and s['original_facet_closed']is False and s['broader_parent_closed']is False and s['independent_mathematical_experiment']is False and s['automatic_promotions']==0 for s in S))
cache={}; failures=[];queries=0
for i,s in enumerate(S):
 try:
  qref=s['literal_question_and_guard_input'];path=qref['manifest']['path']; 
  if path not in cache:cache[path]=read(path)
  q=ptr(cache[path],qref['json_pointer'])
  pref=s['prospective_bounded_probe'];path=pref['manifest']['path'];
  if path not in cache:cache[path]=read(path)
  p=ptr(cache[path],pref['json_pointer'])
  assert (q['commitment_id'],q['facet_id'])==(p['commitment_id'],p['facet_id'])==(s['commitment_id'],s['facet_id'])
  assert p['query']==q['query'] and hashlib.sha256(p['query'].encode()).hexdigest()==pref['query_sha256']
  assert s['registered_required_producer']['commitment_id']==s['commitment_id'] and s['registered_required_producer']['facet_id']==s['facet_id']
  assert s['exact_missing_input']==q['exact_missing_input'] and s['incoming_current_residual']==q['current_residual']
  assert q['query_was_truncated']is False and s['prospective_bounded_probe']['query_ran']is True
  assert s['literal_original_question']==q['literal_facet_question'] and s['literal_completion_test']==q['literal_completion_test']
  queries+=1
 except Exception as e:failures.append(dict(row=i,error=repr(e)))
ck('all2290 current question-query digests and literal residuals resolve',queries==2290 and not failures)
ck('all 46 literal source actions retained',summary['counts']['source_actions']==46)
report=dict(schema='Theory388IndependentProspectiveContinuityAudit-v1',root_adjudicated=False,automatic_promotions=0,checks=checks,failures=failures,status='PASS'if all(x['passed']for x in checks)else'FAIL',input=pin(sp),summary=pin(D+'summary-'+version+'.json'),actual_query_rows_checked=queries,mathematical_executions_claimed=0,whole_binding_closures=0,provenance_note='Original question/ref gaps found in v1 required repair; the current version is assessed directly, not by its self-reported summary.',authority_boundary='This validates bounded prospective queries of registered exact missing producers and preservation of residuals. No exact predicate or complete path search was run for all2290 receivers; lexical hits and absent certificate metadata cannot establish mathematical nonexistence. Fresh62 reviewed constructions are separate evidence under their own guards.')
(O/('continuity-audit-'+version+'.json')).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');print(json.dumps(report,indent=2))
