"""Bounded read-only review of actual published closure integration."""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory401/';O=Path(__file__).parent
sys.path.insert(0,str(R/D/'closure-extension'))
from whole_binding_closure_v1 import validate_admission,validate_lifecycle,exact_partition
from derive_context_counts_v1 import derive_counts
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
seen=set()
def check(v):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys():
   t=v['path'],v['bytes'],v['sha256']
   if t not in seen:
    assert pin(t[0])=={k:v[k]for k in('path','bytes','sha256')},t[0];seen.add(t)
  for x in v.values():check(x)
 elif isinstance(v,list):
  for x in v:check(x)
s=read(D+'execution-scope-v1.json');roles=read(D+'root/input-versions-v1.json')['inputs'];d=read(D+'root/publication-decisions-v1.json')
ad=validate_admission(d,roles['selected_records'],s['operative_binding_view'],read,check)
old=read(s['local_debt_lifecycle']['path']);life=read(roles['local_debt_lifecycle']['path'])
validate_lifecycle(old['completed_bindings'],life['completed_bindings'],ad)
view=read(D+'root/operative-successor-view-v1.json');local=read(D+'root/local-binding-completion-v1.json');independent=read(ad['independent_review']['path']);res=read(roles['residual_decisions']['path'])
partition=exact_partition(old,life,read(s['operative_binding_view']['path']),view,local,independent,res)
assert partition==dict(parents=63,facets=550,bindings=2259,completed_inputs=125,new_whole_binding_closures=29)
con=read(D+'root/continuity-conservation-v1.json');assert con['status']=='PASS' and con['successor_active_contexts']==5131 and con['successor_contexts']==5307
assert con['closing_events']-con['opening_events']==64
qualification=read(D+'root/count-semantics-qualification-v1.json');check(qualification)
original_coverage=read(qualification['coverage']['path']);qualified_coverage=read(qualification['qualified_coverage']['path'])
assert qualification['root_adjudicated']and qualification['status']=='PASS'and qualification['automatic_promotions']==0
assert qualified_coverage['rows']==original_coverage['rows']
counts=derive_counts(read(s['complete_inputs']['historical_contexts']['path']),original_coverage,read(s['operative_binding_view']['path']),ad,life)
assert counts['new_completed_contexts']==qualification['newly_completed_contexts']==80
assert counts['successor_completed_contexts']==qualification['completed_contexts']==176
assert counts['successor_completed_bindings']==qualification['completed_local_bindings']==125
assert counts['successor_active_contexts']==qualification['successor_pending_contexts']==5131
assert qualified_coverage['active_contexts']==counts['opening_investigated_contexts']==5211
assert qualified_coverage['completed_input_contexts']==counts['inherited_completed_contexts']==96
assert qualified_coverage['successor_completed_contexts']==176
assert qualified_coverage['root_adoption_required']is False
portfolio=read(roles['successor_portfolio']['path']);source=read(portfolio['source_followups']['path']);before=read(s['complete_inputs']['literal_and_supplemental_sources']['path'])
assert source['source_actions']==before['source_actions'] and len(source['source_actions'])==46
assert source['additional_source_followups'][:29]==before['additional_source_followups'] and len(source['additional_source_followups'])==38
dis=read(portfolio['new_discovery_handoff']['path'])['questions'];inherited=read(D+'continuity-opening/discovery-consumers-v1.json')
pairs={(r['id'],n)for r in dis for n in r['tests']};prior={(r['discovery_id'],r['consumer_test_ordinal'])for r in inherited['consumer_pairs']}
assert len(prior)==968 and prior<=pairs and len(dis)==260 and len(pairs)==1357
selected=read(roles['selected_records']['path'])['records'];published=read('atlas-deltas/theory401/reviewed-records-v1.json')['records'];assert published==selected and len(published)==75
assert all(r['automatic_promotions']==0 and not r['full_parent_closed'] and r['native_ports']==0 for r in published)
edges=[json.loads(line)['payload']for line in(R/'atlas-deltas/theory401/atlas/edges.jsonl').read_text().splitlines()]
answered=[e for e in edges if e['kind']=='answers-binding-local-test'];closed={(r['commitment_id'],r['facet_id'])for r in ad['completed_bindings']}
assert len(answered)==29 and {(e['parent_commitment_id'],e['closed_facet_id'])for e in answered}==closed
assert all(not e['full_parent_closed']and not e['semantic_executable']and e['automatic_promotions']==0 for e in answered)
services=read('atlas-deltas/theory401/checked-source-services-v1.json')['services'];oldservices=read('atlas-deltas/theory400/checked-source-services-v1.json')['services']
assert services[:len(oldservices)]==oldservices and len(oldservices)==210 and len(services)==212
assert all(not r['native_source_port']and r['automatic_promotions']==0 for r in services)
pub=read('theory401-scoped-math-publication-v1.json');cfg=read('theory401-search-current-v1.json')
assert pub['new_native_rules']==pub['new_native_interfaces']==0 and pub['new_checked_services']==2
assert cfg['local_debt_lifecycle']==roles['local_debt_lifecycle']
authority=(R/D/'root/continuity-authority-v1.md').read_text()
assert 'legacy selected-record Boolean original_completion_tests_pending' in authority and 'does not override' in authority
assert(R/D/'blind/advisory-v1.json').read_bytes()==(R/D/'blind/advisory-packet-v1.json').read_bytes()
# Read the exact completed dry-run output, not an inferred success from existence.
stream=(R/D/'root/publication-preview-v2.jsonstream').read_text();decoder=json.JSONDecoder();docs=[]
while stream.strip():
 stream=stream.lstrip();obj,end=decoder.raw_decode(stream);docs.append(obj);stream=stream[end:]
assert docs[-1]['status']=='DRY-RUN-PASS' and docs[-1]['ledger_append_events']==64 and docs[-1]['aliases_changed']is False
assert not(R/D/'root/publication-preview-v2.err').read_bytes()
result=dict(schema='Theory401IndependentPublishedIntegrationReview-v1',status='PASS-ADVISORY',independent_of_root_publication_assembly=True,scope='Exact installed publication and local-closure integration; no repeat mathematical adjudication.',input_pins=[pin(p)for p in[D+'root/publication-decisions-v1.json',D+'root/input-versions-v1.json',D+'root/operative-successor-view-v1.json',D+'root/continuity-conservation-v1.json',D+'root/local-binding-completion-v1.json',D+'root/continuity-authority-v1.md','theory401-scoped-math-publication-v1.json',D+'root/publication-preview-v2.jsonstream']],exact_partition=partition,historical_contexts=5307,active_contexts=5131,source_prefixes_exact=True,literal_sources=46,supplemental_sources=38,inherited_discovery_pairs_preserved=968,current_discovery_groups=260,current_discovery_pairs=1357,published_records=75,published_exact_local_answer_edges=29,inherited_checked_services=210,new_checked_services=2,new_native_rules=0,new_native_interfaces=0,blind_alias_byte_identical=True,legacy_flag_precedence='Exact root admission/lifecycle and the published set difference govern local completion; the legacy pending Boolean concerns unresolved broader predicates. The lifecycle remains documentary and is not claimed as an executable search filter.',count_semantics_qualification=pin(D+'root/count-semantics-qualification-v1.json'),qualified_coverage=qualification['qualified_coverage'],independently_derived_context_counts=counts,corrected_finding='Frozen v1 coverage mixed successor active contexts with completed binding count. The additive root qualification and byte-for-byte identical v2 rows correctly separate opening5211/96 from successor5131/176 contexts and125 completed bindings.',blocking_findings=[],remaining_root_operations=['Register the exact count qualification in the current frontier/closure provenance and require it in402 capture.','Final operational validation, explicit search/manual alias activation if not already performed, clean closure and authorized git push.'],automatic_promotions=0,root_adoption_required=True)
target=O/'advisory-packet-v1.json';data=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode();assert not target.exists()or target.read_bytes()==data;target.write_bytes(data)
print(json.dumps(dict(status=result['status'],partition=partition,published_records=75,local_answer_edges=29,blocking_findings=[]),indent=2))
