from support_v1 import *
import tempfile,shutil,copy,os
s=loadmodule('campaign-code/theory405/review-runtime/runtime-frontier/snapshot_router_v1.py','snapshot')
rows=read('runtime-frontier/current-qualified-rows-v1.json.gz');policy=read('runtime-frontier/router-policy-v1.json');suite=read('runtime-frontier/router-frozen-cases-v1.json');question='Cayley Menger Work2 cubical cup products'
ranker=loadmodule('campaign-code/theory401/search-relevance/current_field_ranker_v1.py','ranker');oldtokens=ranker.tokens;cost={'tokenized_bytes':0,'record_field_visits':0,'posting_visits':0,'checker_calls':0}
def counted(value,expanded=True):
 raw=value if isinstance(value,str)else json.dumps(value,ensure_ascii=False,sort_keys=True);cost['tokenized_bytes']+=len(raw.encode());cost['record_field_visits']+=1;return oldtokens(value,expanded)
ranker.tokens=counted;ranked=ranker.ranking(rows,question,'bm25',4)
# Count actual matching posting visits used by this batch BM25 formula.
terms=set(oldtokens(question));cost['posting_visits']=sum(len(terms & set(oldtokens(' '.join(json.dumps(r.get(f,''),ensure_ascii=False,sort_keys=True)for f in ranker.FIELDS))))for r in rows)
cost['field_values_materialized']=len(rows)*len(ranker.FIELDS)
save('runtime-frontier/current-field-bm25-v1.json',dict(result=ranked,primitive_counts=cost))
cases=[]
for c in suite['cases']:
 visible=rows if c['visibility']=='all'else[r for r in rows if not (r['id']==policy['contracts'][0]['record_id']or'work2'in r['id'].lower())]if c['visibility']=='remove-work2'else[r for r in rows if not r['id'].startswith('t404-')]
 out=s.route_request(visible,policy,c['request']);need(out['status']==c['expected'],'router '+c['id']);cases.append(dict(case=c,result=out,passed=True))
# Equal primitive-budget forward/reverse contract scans, no selection truth used.
q=suite['cases'][0]['request'];a=s.route_request(rows,policy,q);b=s.route_request(rows,dict(policy,contracts=list(reversed(policy['contracts']))),q);need([x['record']['id']for x in a['matches']]==[x['record']['id']for x in b['matches']],'order outcome');need(a['contract_key_comparisons']==b['contract_key_comparisons']==15,'equal15 comparisons')
save('runtime-frontier/router-comparison-v1.json',dict(schema='Theory405LiteralResidualRoutingComparison-v1',status='PASS',automatic_promotions=0,public_query=pin(D/'runtime-frontier/literal-public-query-v1.json'),bm25=pin(D/'runtime-frontier/current-field-bm25-v1.json'),cases=cases,exact_target=policy['contracts'][0]['record_id'],public_top4=[x['id']for x in read('runtime-frontier/literal-public-query-v1.json')['matches']],bm25_top4=[x['id']for x in ranked['matches']],explicit_route=[x['record']['id']for x in a['matches']],caller_supplies_typed_intent=True,typed_scan_cost=dict(contract_visits=3,key_comparisons=15,checker_calls=0,policy_bytes=len(s.canonical(policy))),equal_primitive_cost_comparison=dict(policies=['forward','reverse'],key_comparisons_each=15,checker_calls_each=0,outcome_equal=True,gain_claimed=False),cross_method_qualification='Full-library retrieval and a manually bound three-record intent portfolio are different tasks and budgets; no general speed or ranking superiority is claimed. The useful change is explicit matching/mismatch rejection with every actual guard retained.',temporal_and_whole_lineage_abstentions=2,conditioned=True))
closure=read('runtime-frontier/complete-snapshot-closure-v2.json');mh=sha256(s.canonical(closure)).hexdigest();refs=closure['dependencies'];testresults=[]
with tempfile.TemporaryDirectory(prefix='theory405-immutable-copy-')as td:
 root=Path(td)
 for p in refs:
  dest=root/p['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/p['path'],dest)
 blobs,receipt=s.acquire(root,closure,mh);rp='campaign-code/theory405/review-runtime/runtime-frontier/current-qualified-rows-v1.json.gz';pp='campaign-code/theory405/review-runtime/runtime-frontier/router-policy-v1.json';consumer=s.SnapshotConsumer(blobs,rp,pp);need(consumer.query(q)['status']=='candidate-route','snapshot consumer')
 testresults.append(dict(case='complete-copy-and-only-bytes-consumer',passed=True,receipt=receipt))
 # Retain original full snapshot; adversarial acquisition uses the SAME full manifest.
 first=refs[0];last=refs[-1];target=root/first['path'];original=target.read_bytes()
 def rejection(name,fun):
  try:fun();raise AssertionError('Expected reject '+name)
  except (ValueError,OSError,TypeError)as e:testresults.append(dict(case=name,passed=True,result='rejected',reason=str(e)))
 target.unlink();rejection('missing-dependency',lambda:s.acquire(root,closure,mh));target.write_bytes(original)
 target.write_bytes(original+b'x');rejection('changed-dependency',lambda:s.acquire(root,closure,mh));target.write_bytes(original)
 partial=dict(closure,dependencies=refs[:-1]);rejection('partial-declared-closure',lambda:s.acquire(root,partial,mh))
 duplicate=dict(closure,dependencies=refs+[dict(first,sha256='0'*64)]);rejection('duplicate-conflicting-path',lambda:s.acquire(root,duplicate,sha256(s.canonical(duplicate)).hexdigest()))
 target.unlink();target.symlink_to(R/first['path']);rejection('symlink-outside-copy',lambda:s.acquire(root,closure,mh));target.unlink();target.write_bytes(original)
 for label,refpin in [('row',next(r for r in refs if r['path']==rp)),('policy',next(r for r in refs if r['path']==pp)),('code',refs[-1])]:
  p=root/refpin['path'];raw=p.read_bytes();p.write_bytes(raw+b' ');rejection('changed-'+label,lambda:s.acquire(root,closure,mh));p.write_bytes(raw)
 # Last file is changed before acquisition reaches it: reject. Already read first file changes: captured valid bytes remain valid.
 lp=root/last['path'];lb=lp.read_bytes()
 def alter_unread(i,r):
  if i==0:lp.write_bytes(lb+b'x')
 rejection('mutation-during-acquisition-before-read',lambda:s.acquire(root,closure,mh,alter_unread));lp.write_bytes(lb)
 def alter_already_read(i,r):
  if i==0:target.write_bytes(original+b'x')
 v,rec=s.acquire(root,closure,mh,alter_already_read);need(v[first['path']]==original,'captured bytes changed');target.write_bytes(original);testresults.append(dict(case='mutation-after-capture-does-not-change-byte-vector',passed=True,result='accepted-exact-declared-byte-vector',atomic_live_history_claim=False))
 target.write_bytes(original+b'x');target.write_bytes(original);v,_=s.acquire(root,closure,mh);need(v[first['path']]==original,'restoration');testresults.append(dict(case='unobserved-mutate-restore',passed=True,result='accepted-byte-equivalence',history_rejection_claim=False))
 try:blobs[first['path']]=b'bad';raise AssertionError('mapping mutable')
 except TypeError:testresults.append(dict(case='mapping-mutation',passed=True,result='immutable'))
 old=s.route_request;s.route_request=lambda *args,**kw:dict(status='bad');rejection('changed-callable',lambda:consumer.query(q));s.route_request=old
 # Existing snapshot consumer uses only retained mapping after copied files vanish.
 shutil.rmtree(root);need(consumer.query(q)['status']=='candidate-route','consumer rereadlive');testresults.append(dict(case='consumer-after-all-copied-files-deleted',passed=True,result='same-guarded-route'))
save('runtime-frontier/immutable-snapshot-results-v1.json',dict(schema='Theory405ImmutableByteVectorExperiment-v1',status='PASS',automatic_promotions=0,complete_closure=pin(D/'runtime-frontier/complete-snapshot-closure-v2.json'),implementation=pin(D/'runtime-frontier/snapshot_router_v1.py'),cases=testresults,live_dependency_mutations=0,files_copied=len(refs),copied_bytes=sum(r['bytes']for r in refs),snapshot_semantics=receipt['semantics'],dependency_scope=closure['scope'],generic_execution_cache_built=False,performance_claim=False,filesystem_atomic_snapshot_claim=False))
print('PASS9 route cases and',len(testresults),'snapshot adversaries',flush=True)
