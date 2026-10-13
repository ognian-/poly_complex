#!/usr/bin/env python3
"""Independent changed-boundary audit. Writes only this advisory directory."""
from pathlib import Path
from collections import Counter
import argparse,ast,copy,gzip,hashlib,importlib.util,json,re,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--engine',required=True);parser.add_argument('--capture',required=True);parser.add_argument('--renderer',required=True);parser.add_argument('--routing',required=True);args=parser.parse_args()
CHECKS=[]
def need(ok,name):
 if not ok:raise AssertionError(name)
 CHECKS.append(dict(name=name,status='PASS'))
def reject(name,call):
 try:call()
 except(ValueError,AssertionError,KeyError,TypeError,EOFError):CHECKS.append(dict(name=name,status='REJECTED-AS-EXPECTED'));return
 raise AssertionError(name+' accepted')
def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(path):
 b=(ROOT/path).read_bytes();return json.loads(gzip.decompress(b) if path.endswith('.gz') else b)
def pinned(ref):
 need(pin(ref['path'])==ref,'input digest '+ref['path']);return read(ref['path'])
def imp(path,name):
 spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
engine=imp(args.engine,'independent_transition');renderer=imp(args.renderer,'independent_renderer').renderer
sources=read('campaign-code/theory399-402/engineering/engine-sources-v1.json')
for row in sources['sources']:
 need(pin(row['source']['path'])==row['source'],'actual398source '+row['destination_role'])
need(all(row['source_campaign']==398 for row in sources['sources']),'all engine sources actual398')
for n in [399,400,401,402]:
 files=engine.engine(n)
 need(len(files)==15,'complete engine '+str(n))
 context=files[f'campaign-code/theory{n}/publication-prep/campaign_context_v1.py'].decode()
 serializer=files[f'campaign-code/theory{n}/publication-engineering/assemble_authorized_inputs_v1.py'].decode()
 publisher=files[f'campaign-code/theory{n}/publication-prep/publish_scoped_math_v11.py'].decode()
 assembler=files[f'campaign-code/theory{n}/publication-prep/assemble_records_v13.py'].decode()
 constants={v.targets[0].id:ast.literal_eval(v.value) for v in ast.parse(context).body if isinstance(v,ast.Assign) and isinstance(v.targets[0],ast.Name) and v.targets[0].id in ['CAMPAIGN','PREVIOUS','CAPTURE']}
 need(constants==dict(CAMPAIGN=n,PREVIOUS=n-1,CAPTURE=f'campaign-code/theory{n}/prep/predecessor-capture-v1.json'),'actual predecessor constants '+str(n))
 need(f'==({n},{n-1},{n+1})' in serializer,'actual serializer succession '+str(n))
 for suffix in ['checked-source-services-v1.json','reviewed-frontier-manifest-v1.json','atlas/manifest.json','grammar-manifest.json']:
  need(f'atlas-deltas/theory{n-1}/'+suffix in publisher,'actual immediately previous '+str(n)+' '+suffix)
 need(f"read('theory{n-1}-coordinate-delta.json')" in publisher and f"pin('theory{n-1}-mechanism-contracts-v1.json')" in publisher,'actual coordinate and mechanism parents '+str(n))
 need(f"pin('theory{n-1}-work-evidence-manifest-v1.json')" in assembler,'actual work parent '+str(n))
 need('apoly/policy_bound_search_393.py' in publisher,'historical393runtime preserved '+str(n))
 closure=files[f'campaign-code/theory{n}/closure-extension/whole_binding_closure_v1.py'].decode()
 old=(ROOT/'campaign-code/theory398/closure-extension/whole_binding_closure_v1.py').read_text()
 need(closure==old.replace('Theory398ExactBindingCompletionAdmission-v1',f'Theory{n}ExactBindingCompletionAdmission-v1'),'whole binding closure admission byte-equivalent except schema '+str(n))
 need(all(word in serializer for word in ['validate_admission','validate_lifecycle','independent_review','full_parent_closed=False']),'optional exact closure pathway retained '+str(n))
 need("complete-receiver-coverage-v1.json.gz" in serializer and 'gzip.decompress(raw)==decoded' in serializer,'lossless coverage serializer guard '+str(n))
for n in [398,403,True,'399']:reject('reject unauthorized '+repr(n),lambda n=n:engine.campaign(n))
manifest=pinned(pin(args.capture));capture=pinned(manifest['outputs']['campaign-code/theory399/prep/predecessor-capture-v1.json']['preview'])
need((capture['campaign'],capture['previous_campaign'],capture['successor_campaign'])==(399,398,400),'actual capture succession')
need(capture['repository_commit']=='84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd','actual clean398baseline')
coverage=pinned(capture['inputs']['current_coverage']);oldcoverage=pinned(capture['opening_investigation_coverage'])
need(coverage['rows']==oldcoverage['rows'],'all2288 complete decoded row values and original order')
pairs=[(r['commitment_id'],r['facet_id']) for r in coverage['rows']]
need(len(pairs)==len(set(pairs))==2288,'2288 exact unique identities')
need([r['binding_index']for r in coverage['rows']]==[r['binding_index']for r in oldcoverage['rows']],'historical nonconsecutive binding indices unchanged')
need({195,1209}.isdisjoint({r['binding_index'] for r in coverage['rows']}),'historical completed-index gaps not renumbered')
need(coverage['historical_contexts']==5307 and sum(len(r['all_context_indices']) for r in coverage['rows'])==5211,'5307 historical and5211 pending context occurrences')
need(len({r['facet_id'] for r in coverage['rows']})==555 and len({r['commitment_id'] for r in coverage['rows']})==63,'555facets63parents')
codec=pinned(capture['coverage_codec']);raw=(ROOT/capture['inputs']['current_coverage']['path']).read_bytes();decoded=gzip.decompress(raw)
need(len(raw)<100_000_000 and len(decoded)==codec['decoded_bytes'] and hashlib.sha256(decoded).hexdigest()==codec['decoded_sha256'],'stored and decoded byte identities exact')
need(gzip.compress(decoded,compresslevel=9,mtime=0)==raw,'deterministic gzip identity')
reject('truncated gzip hostile',lambda:gzip.decompress(raw[:-4]))
portfolio=pinned(capture['inputs']['portfolio']);sourceportfolio=pinned(capture['inputs']['literal_and_supplemental_sources']);routing=pinned(pin(args.routing))
need(capture['counts']['mandatory_tests']==75 and capture['counts']['additional_source_followups']==27,'referenced current75/27 overrides staleheaders')
assigned,counts=renderer.assignments(capture,routing,portfolio,sourceportfolio,coverage)
need(counts==dict(tests=75,literal_sources=46,supplemental_sources=27,bindings=2288),'renderer exact current inventory')
need(Counter(t['id'] for row in assigned.values() for t in row['tests'])==Counter(t['id'] for t in portfolio['tests']),'all75 fulltest IDs retained')
need(Counter(tuple(pair) for row in assigned.values() for pair in row['binding_pairs'])==Counter(pairs),'all2288 owned once')
for field,value in [('tests',74),('supplemental_sources',25)]:
 hostile=copy.deepcopy(routing);hostile['expected_counts'][field]=value
 reject('stale header '+field,lambda hostile=hostile:renderer.assignments(capture,hostile,portfolio,sourceportfolio,coverage))
hostile=copy.deepcopy(routing);hostile['lanes']['geometry']['binding_pairs'].pop()
reject('missing original exact binding',lambda:renderer.assignments(capture,hostile,portfolio,sourceportfolio,coverage))
hostile=copy.deepcopy(routing);hostile['lanes']['root-cantor']['test_ordinals'].remove(75)
reject('missing new memory test',lambda:renderer.assignments(capture,hostile,portfolio,sourceportfolio,coverage))
# A synthetic exact discharge verifies the optional path; it claims no mathematical completion.
view=dict(operative_pairs=[['p','a']],completed_local_pairs=[['p','b']],all_historical_pairs=[['p','a'],['p','b']])
life=dict(completed_bindings=[dict(commitment_id='p',facet_id='b',literal_reference={'exact':'original'})])
cv=dict(rows=[dict(commitment_id='p',facet_id='a',facet_closed=False,broader_parent_closed=False,all_context_indices=[6],binding_index=8),dict(commitment_id='p',facet_id='b',facet_closed=True,broader_parent_closed=False,all_context_indices=[9],binding_index=22)],active_contexts=2,completed_input_contexts=0,historical_contexts=2)
scope=dict(actual_theory398_successor_freeze=dict(new_whole_binding_closures=1,operative_facets=1,operative_bindings=1,completed_local_bindings=1,active_context_occurrences=1,full_context_occurrences=2))
projected=engine.operative_coverage(399,scope,view,cv,life)
need(projected['rows']==cv['rows'][:1] and projected['rows'][0]['binding_index']==8,'optional exact admitted discharge preserves original remaining row')
wrong=copy.deepcopy(cv);wrong['rows'][0]['broader_parent_closed']=True
reject('broad parent closure hostile',lambda:engine.operative_coverage(399,scope,view,wrong,life))
discussion=pinned(routing['postclosure_discussion'])
need(len(discussion['rows'])==5 and discussion['new_parents_created']==0,'five postclosure discussion questions retained withoutduplicateparents')
for row in discussion['rows']:
 need(set(tuple(r['binding_pair']) for r in row['registered_pending_binding_view'])<=set(pairs),'discussion exact pending identity '+row['id'])
 need(all(1<=n<=75 for n in row['test_ordinals']) and row['mathematical_claim_promoted'] is False,'discussion pending typed test mapping '+row['id'])
for lane,row in assigned.items():need(row['additional_accepted_scope']['postclosure_discussion']==routing['postclosure_discussion'],'discussion carried into owner '+lane)
registry=pinned(capture['checked_service_prefix']);need(capture['checked_service_prefix']['path']=='atlas-deltas/theory398/checked-source-services-v1.json' and len(registry['services'])==200,'exact current398200service prefix retained')
report=dict(schema='Theory399IndependentOpeningEngineeringReview-v1',status='PASS-ADVISORY',reviewer='/root/t399_continuity_opening',automatic_promotions=0,root_adjudication_required=True,checks=CHECKS,check_count=len(CHECKS),inputs={k:pin(v) for k,v in vars(args).items()},preliminary_defect=pin('campaign-code/theory399/opening-review/preliminary-review-v1.json'),source_inventories=[pin('campaign-code/theory399-402/engineering/engine-sources-v1.json'),pin('campaign-code/theory399-402/engineering/opening-sources-v1.json')],mathematical_replay=0,authority_writes=0,synthetic_exact_discharge_is_not_a_campaign_result=True,root_activation_preview_review_pending=True,conclusion='Corrected engine and current capture preserve complete predecessor mathematical data, exact authority gates and optional proved closures. Actual root activation preview must match these reviewed bytes and the112/296 current allocation before installation.')
(OUT/'engineering-review-v1.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=report['status'],checks=len(CHECKS),review=pin(str((OUT/'engineering-review-v1.json').relative_to(ROOT)))),sort_keys=True))
