"""Independent publication audit; read-only apart from its own immutable report."""
from pathlib import Path
import collections,gzip,hashlib,json,subprocess
R=Path(__file__).resolve().parents[3];D='campaign-code/theory387/';O=R/D/'review-publication';cache={}
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def pin(p):
 p=str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def check_ref(x):
 p=x['path'];assert not Path(p).is_absolute() and (R/p).resolve().is_relative_to(R)
 if p not in cache:cache[p]=pin(p)
 assert cache[p]=={k:x[k]for k in ['path','bytes','sha256']},('changed pin',p)
def exact(x):
 check_ref(x);p=x['path'];return read(p)if p.endswith(('.json','.json.gz'))else None
def refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():check_ref(x)
  for v in x.values():refs(v)
 elif isinstance(x,list):
  for v in x:refs(v)
def pairs(rows):return {(r['commitment_id'],r['facet_id'])for r in rows}
def canon(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def main():
 vp=D+'root/input-versions-v1.json';v=read(vp);assert v['root_adjudicated'] and v['automatic_promotions']==0
 for x in v['inputs'].values():exact(x)
 selected=exact(v['inputs']['selected_records'])['records'];proofs=exact(v['inputs']['reviewed_mathematics']);refs(proofs)
 pub=read('theory387-scoped-math-publication-v1.json');contract=read(D+'root/publication-contract-v1.json');records=exact(pub['records'])['records']
 assert records==selected and len(records)==len({r['id']for r in records})==contract['record_count']==63
 ids={r['id']for r in records};bys={r['id']:r for r in records};lc=collections.Counter(r['integration_lane']for r in records)
 for r in records:
  assert r['record_kind']=='scoped-result' and r['root_adjudicated'] and not r['semantic_executable'] and not r['receiver_scope_binding'] and not r['full_parent_closed']
  assert r['automatic_promotions']==r['native_ports']==0 and not r.get('root_adjudication_required',False)
  assert r['statement'] and r['remaining_operand'] and r['parents'] and r['guards'] and r['evidence'];refs(r['evidence'])
  assert all(b['commitment_id']in r['parents']for b in r['existing_bindings'])
 assert sorted(r['test_ordinal']for r in records if r.get('test_ordinal'))==list(range(1,55))
 critical=bys['t387-analytic-35-finite-entropy-outside-all-lp-production-test'];assert 'initial'in critical['statement'].lower() and 'integrated'in critical['remaining_operand'].lower()
 assert 'rank-three'in bys['t387-period-cell-tangent-metric']['statement'] or 'rank3'in bys['t387-period-cell-tangent-metric']['statement']
 assert 'nonreduced single line'in bys['t387-geometry-all-diagonal-Rees-classification']['statement']
 assert 'I+2E13'in bys['t387-integral-test-25']['statement']
 assert 'N101'in bys['t387-geometry-cm15-actual-odd-gradient']['statement'] and 'originalN3'in bys['t387-geometry-cm15-actual-odd-gradient']['remaining_operand']
 assert 'generated lattice'in bys['t387-review-cm11-full25-curve-functional-span']['statement']
 actions={}
 for lane in ['geometry','integral-history','analytic']:
  a=read(D+'continuity-prep/assignment-'+lane+'-v1.json')
  actions.update({x['inventory_ordinal']:x for x in a['original_literal_source_action_assignments']})
 ass=[]
 for r in records:
  for a in r['source_action_results']:
   n=a['inventory_ordinal'];assert a['literal_parent']==actions[n]['commitment_id'] and a['remaining_operand']
   assert a['whole_action_closed'] is False and a['source_theorem_automatically_imported'] is False and a['automatic_promotions']==0
   if a['literal_parent']not in r['parents']:assert a['application_kind']=='separate-receiver-comparison-only' and a['new_parent_relation_inferred']is False
   assert a.get('root_adjudicated') is True and a['root_adjudication_required'] is False
   assert a['main_record_statement_enlarged'] is False and a['native_execution'] is False
   refs(a);ass.append(n)
 assert set(ass)==set(range(46)) and len(ass)==49
 for rid,paper in [('t387-work2-source-saddle-variance','2609.17252v1'),('t387-integral-chain-metric-cancellation','2609.33329')]:
  apps=bys[rid]['source_mechanism_applications'];assert any(paper in x['source_papers'] and x['root_adjudicated'] and not x['source_theorem_automatically_imported']for x in apps);refs(apps)
 oldreg=read('atlas-deltas/theory386/checked-source-services-v1.json');reg=exact(pub['checked_service_registry']);ss=reg['services']
 assert len(oldreg['services'])==109 and ss[:109]==oldreg['services'] and len(ss)==len({s['id']for s in ss})==134
 assert contract['new_checked_services']==pub['new_checked_services']==25
 for s in ss[109:]:
  assert s['capability']=='checked-instance' and s['native_source_port'] is False and s['automatic_promotions']==0
  assert 0<s['timeout_seconds']<=300
  for x in [s['implementation'],*s['dependencies'],*s['evidence']]:exact(x)
 for r in records:
  for s in r['callable_services']:assert (s if isinstance(s,str)else s.get('id',s.get('service_id')))in {x['id']for x in ss}
 refs(exact(reg['receiver_qualifications']))
 lib=exact(pub['search_library']);oldlib=read('atlas-deltas/theory386/reviewed-frontier-manifest-v1.json');assert lib['libraries'][:-1]==oldlib['libraries']
 allr=[]
 for x in lib['libraries']:allr+=exact(x['records'])['records']
 assert len(allr)==pub['cumulative_reviewed_records']==866
 assert sum(r['record_kind']=='scoped-result'for r in allr)==pub['cumulative_scoped']==621
 assert sum(r['record_kind']=='pending-question'for r in allr)==pub['cumulative_pending']==245
 cfg=read('theory387-search-current-v1.json');oldcfg=read('theory386-search-current-v1.json')
 for k in ['data','data_dependency','runtime_revision']:assert cfg[k]==oldcfg[k]
 assert cfg['runtime_revision']['native_rules']==427 and cfg['runtime_revision']['native_interfaces']==439
 assert cfg['root_input_versions']==pin(vp) and cfg['checked_source_services']['services']==134
 quals=exact(cfg['reviewed_frontier']['current_receiver_qualifications']);refs(quals)
 ar={r['id']:r for r in allr}
 for q in quals['qualifications']:assert q['historical_record_sha256']==hashlib.sha256(canon(ar[q['record_id']])).hexdigest() and q['current_statement'] and q['current_guards'] and not q['native_execution']
 atlas=exact(pub['atlas']);parent=read(atlas['parent_manifest']);dc={}
 assert atlas['parent_manifest_sha256']==pin(atlas['parent_manifest'])['sha256']
 for name,ref in atlas['deltas'].items():
  raw=(R/ref['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==ref['file_sha256'];rs=[json.loads(x)for x in raw.splitlines()];m=atlas['collections'][name]
  assert len(rs)==ref['record_count']==m['delta_length'] and m['parent_length']==parent['collections'][name]['target_length']
  assert [r['ordinal']for r in rs]==list(range(m['parent_length'],m['target_length']));dc[name]=len(rs)
  if name=='nodes':
   assert {r['payload']['id']for r in rs}==ids
   for x in rs:assert all(x['payload'][k]==y for k,y in bys[x['payload']['id']].items()) and x['payload']['executor']is None
  if name in ['edges','proof_routes','residual_signatures']:assert all(r['payload']['automatic_promotions']==0 and not r['payload']['semantic_executable']for r in rs)
 assert dc==pub['new_counts']
 grammar=exact(pub['grammar']);raw=(R/grammar['delta_path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==grammar['delta_sha256'];rules=[json.loads(x)['payload']for x in raw.splitlines()]
 assert len(rules)==grammar['delta_length']==63 and {r['receiver_record_id']for r in rules}==ids
 assert all(not r['semantic_executable']and r['native_binding']is None and r['automatic_promotions']==0 for r in rules)
 coords=exact(pub['coordinates']);assert coords['new_count']==contract['coordinate_count']
 assert all(r['carrier']in ids and not r['semantic_executable']and r['automatic_promotions']==0 for r in coords['records'])
 cov=read(D+'root/complete-receiver-coverage-v1.json');assert len(cov['rows'])==len(pairs(cov['rows']))==2290 and cov['root_adjudicated']
 for r in cov['rows']:assert r['current_residual'] and r['literal_original_and_all_current_contexts_retained'] and not r['facet_closed'] and not r['broader_parent_closed']
 life=exact(v['inputs']['local_debt_lifecycle']);oldlife=read('campaign-code/theory386/root/local-debt-lifecycle-v1.json');assert life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==94 and life['new_exact_local_discharges']==0
 con=read(D+'root/continuity-conservation-v1.json');assert con['status']=='PASS' and con['ledger_prefix_preserved'] and con['all_context_prefixes_preserved']
 assert (con['successor_bindings'],con['successor_facets'],con['successor_contexts'],con['literal_actions_preserved'])==(2290,556,5307,46)
 successor=exact(con['successor']);opening=read(D+'execution-scope-v1.json');assert not successor['successor_opened'] and not successor['goal_complete'] and successor['successor_campaign']==388
 for old,new in zip(opening['questions'],successor['questions']):assert all(new[k]==x for k,x in old.items()),old['commitment_id']
 view=exact(successor['operative_binding_view']);assert {tuple(x)for x in view['operative_pairs']}==pairs(cov['rows']) and len(view['completed_local_pairs'])==94
 portfolio=exact(v['inputs']['successor_portfolio']);refs(portfolio)
 # Work entries are additional recovery records, not native constructors.
 work=[]
 assembly=exact(v['inputs']['record_assembly']);groups=assembly['work_groups']
 assert len(groups)==contract['work_count']==11 and {i for g in groups for i in g['record_ids']}==ids
 assert sum(len(g['record_ids'])for g in groups)==63
 for g in groups:
  p=f"work-{g['number']}.md";txt=(R/p).read_text();ep=f"evidence/Theory387-work-{g['number']}-v1.json";ev=read(ep)
  assert ep in txt and ev['records']==g['record_ids'] and ev['statements']==[bys[i]['statement']for i in g['record_ids']]
  assert all(bys[i]['statement']in txt for i in g['record_ids']);refs(ev['evidence']);work.append(pin(p))
 changed=subprocess.check_output(['git','diff','--no-renames','--name-only','41e7f581721a6115b1001485f7c8d9141022e03d'],cwd=R,text=True).splitlines()
 untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=R,text=True).splitlines();sizes=[]
 for p in set(changed+untracked):
  f=R/p
  if f.is_file():assert f.stat().st_size<100_000_000,(p,'github cap');sizes.append((f.stat().st_size,p))
 assert (R/'search-current.json').read_bytes()==(R/'theory387-search-current-v1.json').read_bytes()
 assert (R/'search-manual.md').read_bytes()==(R/'theory387-search-manual-v1.md').read_bytes()
 report=dict(schema='Theory387IndependentPublishedAudit-v1',status='PASS',inputs=[pin(vp),pin('theory387-scoped-math-publication-v1.json'),pin(D+'root/complete-receiver-coverage-v1.json'),pin(D+'root/continuity-conservation-v1.json')],selected_records=63,lane_counts=dict(lc),complete_receiver_bindings=2290,parents=63,facets=556,contexts=5307,source_actions=46,searchable_source_associations=len(ass),additive_analytic_qualifications=165,completed_inputs=94,new_exact_local_discharges=0,broad_parent_closures=0,inherited_services=109,new_services=25,total_services=134,native_rules=427,native_interfaces=439,new_native_rules=0,new_native_interfaces=0,reviewed_library=dict(total=866,scoped=621,historical_pending=245,currently_unresolved_historical_question_records=244),atlas_delta_counts=dc,written_grammar_records=63,work_entries=11,successor_operative_bindings=2290,next_campaign_unopened=True,pinned_references_checked=len(cache),changed_files_size_checked=len(sizes),largest_files=[dict(path=p,bytes=n)for n,p in sorted(sizes,reverse=True)[:6]],decimal_byte_cap=100000000,automatic_promotions=0)
 out=O/'published-audit-v1.json';data=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();assert not out.exists()or out.read_bytes()==data;out.write_bytes(data);print(json.dumps(dict(status='PASS',records=63,services=134,pins=len(cache),source_associations=len(ass))))
if __name__=='__main__':main()
