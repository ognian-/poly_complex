"""Read-only final root ledger/successor conservation audit. No closure mutation."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
CACHE={}

def load(p):
 if p not in CACHE:CACHE[p]=json.loads((ROOT/p).read_bytes())
 return CACHE[p]
def canonical(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
errors=[];checks=[];pins={}
def check(ok,label,**detail):
 checks.append(dict(check=label,status='PASS' if ok else 'FAIL',**detail))
 if not ok:errors.append(label)
def verify(ref):
 if 'manifest' in ref:ref=ref['manifest']
 p=ref['path']; f=(ROOT/p).resolve()
 key=(p,ref.get('bytes'),ref.get('sha256'))
 if key not in pins:
  ok=not Path(p).is_absolute() and f.is_relative_to(ROOT) and f.is_file() and pin(p)=={k:ref[k] for k in ('path','bytes','sha256')}
  pins[key]=ok
  if not ok:errors.append('bad evidence pin '+p)
def pointer(doc,addr):
 for part in addr.lstrip('/').split('/') if addr else []:
  part=part.replace('~1','/').replace('~0','~')
  doc=doc[int(part)] if isinstance(doc,list) else doc[part]
 return doc
scopepath='campaign-code/theory369/execution-scope-v1.json'
finalpath='planning/after-theory369/scope-v1.json'
executedpath='campaign-code/theory369/executed-scope-v1.json'
base=load(scopepath); final=load(finalpath); executed=load(executedpath)
original={q['commitment_id']:q for q in base['questions']}
new={q['commitment_id']:q for q in final['questions']}
check(len(final['questions'])==len(new)==63 and set(new)==set(original),'all63 original parents exactly present')
manifestpath='atlas-deltas/theory369/reviewed-frontier-manifest-v3.json'
manifest=load(manifestpath)
records={r['id']:r for lib in manifest['libraries'] for r in load(lib['records']['path'])['records']}
expected_new={(p,r['id']) for r in records.values() for p in r['parents']}
old_pairs={(p,r['facet_id']) for p,q in original.items() for r in q['current_facet_receiver_interpretations']}
actual=[]; actions=0
for parent,before in original.items():
 after=new[parent]
 for k,v in before.items():
  if k=='current_facet_receiver_interpretations':check(after[k][:len(v)]==v,'old interpretation exact prefix '+parent)
  else:check(k in after and after[k]==v,'old parent field retained '+parent+'/'+k)
 actions+=len(before['accepted_pending_source_actions_from_theory368'])
 for r in after['current_facet_receiver_interpretations'][len(before['current_facet_receiver_interpretations']):]:
  pair=(parent,r['facet_id']); actual.append(pair)
  check(pair in expected_new,'new exact record binding '+str(pair))
  source=records[r['facet_id']]
  check(r['full_literal_authoritative_record']==source and r['literal_registered_guards']==source['guards'] and r['current_remaining_operand']==source['remaining_operand'],'full new record guards remaining operands '+str(pair))
  check(r['original_parent_question']==before['question'] and r['original_parent_completion_test']==before['completion_test'] and not r['original_facet_or_broader_parent_closed'] and not r['prospective_original_constructor_executed'] and r['automatic_promotions']==0,'new binding original completion boundary '+str(pair))
check(actions==46,'all46 original accepted source action arrays retained')
check(len(actual)==len(set(actual))==194 and set(actual)==expected_new,'all194new bindings no lost or repeated lead')
all_pairs={(p,r['facet_id']) for p,q in new.items() for r in q['current_facet_receiver_interpretations']}
check(all_pairs==old_pairs|expected_new and len(all_pairs)==1229 and len({f for p,f in all_pairs})==290,'complete1229pairs290facets exact union')

raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes();events=[json.loads(x) for x in raw.splitlines()]
opening=base['opening_prefix']
check(sha256(raw[:opening['bytes']]).hexdigest()==opening['sha256'] and len(raw[:opening['bytes']].splitlines())==899,'actual899event prefix byte preserved')
check(len(events)==963 and [e['sequence'] for e in events]==list(range(1,964)),'actual963ledger events contiguous')
append=events[899:]
check(len(append)==64 and append[0]['event']=='change' and all(e['event']=='attempt' for e in append[1:]),'one changed producer then63substantive attempts')
check(set(append[0]['changes']['commitment_ids'])==set(original),'change watches every original parent')
coveragepath='campaign-code/theory369/root/complete-receiver-coverage-v1.json'
coverage=load(coveragepath);cp={p:[] for p in original}
for i,r in enumerate(coverage['rows']):cp[r['commitment_id']].append((i,r))
check({e['commitment_id'] for e in append[1:]}==set(original),'all63 attempts exactly one registered parent')
for e in append[1:]:
 parent=e['commitment_id']; q=original[parent]; passes=cp[parent]
 check(e['question_addressed']==q['question'] and e['outcome']=='partial' and e['full_parent_closed'] is False and e['adjudicated_by']=='root' and e['automatic_promotions']==0,'partial actual original question attempt '+parent)
 check(e['changes']==dict(lines=[],inputs=[],commitment_ids=[]),'attempt no later reopening '+parent)
 expected_probes=[dict(facet_id=r['facet_id'],probe=r['next_probe']) for _,r in passes]
 check(e['next_action']['individual_next_probes']==expected_probes and e['next_action']['original_next_action_retained']==q['next_action'],'allindividual successor probes in actual ledger '+parent)
 expected_evidence=[dict(**pin(coveragepath),json_pointer=f'/rows/{i}') for i,r in passes]
 check(e['evidence'][:len(passes)]==expected_evidence,'allindividual root pass pointers in actual ledger '+parent)
 check(e['result']['individual_substantive_passes']==len(passes),'actual ledger pass count '+parent)
 local={r['id'] for r in records.values() if parent in r['parents']}
 check(set(e['result']['local_admitted_ids'])==local and set(e['atlas_disposition']['records'])==local,'actual ledger public local records '+parent)
 check(new[parent]['root_theory369_next_action']==e['next_action'] and new[parent]['root_theory369_result']==e['result'],'complete current successor action equals actual ledger '+parent)
 for ref in e['evidence']:verify(ref)
check(final['opening_event_count']==963 and final['opening_prefix']==dict(bytes=len(raw),sha256=sha256(raw).hexdigest()),'successor actual ledger count and prefix')
check(final['successor_opened'] is False and final['clean_successor_baseline_commit'] is None,'next campaign not opened before clean closure')
verify(final['current_manual']);verify(final['current_search_configuration']);verify(final['parent_scope'])
check(final['parent_scope']==pin(scopepath),'complete successor pins actual complete opening scope')
check(final['current_manual']==pin(load('search-current.json')['immutable_manual']) and final['current_search_configuration']==pin(load('search-current.json')['immutable_configuration']),'successor final maintained frozen config/manual')
check((ROOT/finalpath).stat().st_size<100_000_000 and (ROOT/executedpath).stat().st_size<100_000_000,'scope files below100MB')
for k,v in base.items():
 if k!='execution_status':check(executed[k]==v,'executed fullscope old field retained '+k)
lanes=executed['closure_evidence']
check(set(lanes)=={'prospective_search','source_mechanisms','atlas_publication','successor_scope'},'allfour formal closure lanes present')
for lane,refs in lanes.items():
 check(bool(refs),'nonempty actual closure lane '+lane)
 for ref in refs:verify(ref)
check(lanes['successor_scope']==[pin(finalpath)],'closure targets one actual full successor')
halo=load('halo-deltas/theory369/manifest.json')
check(len(halo['clients'])==4 and halo['hard_gates']==15 and halo['hard_gates_closed']==0 and halo['automatic_promotions']==0,'all4halo clients15gates unchanged')
ats=load('campaign-code/theory369/trajectory/model-card-v3.json')
check(ats['effective_training_sample_size']==0 and ats['RL'] is False and ats['learned_inference'] is False and ats['automatic_promotions']==0 and ats['campaign_logical_reference_rows']==69 and ats['logical_append_union_reference_rows']==831,'ATS69reference observations/831logicalunion remainsESS0 untrained')
report=dict(schema='Theory369IndependentFinalContinuityIntegrity-v1',status='BOUNDED-PASS' if not errors else 'FAIL',counts=dict(parents=63,opening_events=899,closing_events=963,original_pairs=1035,new_pairs=194,successor_pairs=1229,successor_facets=290,source_actions=46,checks=len(checks),pins=len(pins)),checks=checks,errors=errors,evidence=[pin(p) for p in [scopepath,finalpath,executedpath,coveragepath,'discovery-frontier/commitments-v1.jsonl','halo-deltas/theory369/manifest.json','campaign-code/theory369/trajectory/model-card-v3.json']],official_closure_invoked=False,formal_mathematical_claims=False,Source_instances=0,native_checker_calls=0,automatic_promotions=0)
(OUT/'final-continuity-integrity-v1.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['status','counts','errors']},indent=2))
