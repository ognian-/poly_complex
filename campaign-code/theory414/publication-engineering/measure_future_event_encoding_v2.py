"""Read-only alternative: pin full proposal already emitted before ledger append."""
from pathlib import Path
from hashlib import sha256
import copy,importlib.util,json
R=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
P='campaign-code/theory413/root/ledger-append-proposal-v1.json'
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def pin(path):
 raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def semantic(ref,pointer):return dict(manifest=copy.deepcopy(ref),json_pointer=pointer,full_record_preserved=True)
def compact_event(event,index,proposal_pin):
 out=copy.deepcopy(event)
 if event['event']=='attempt':
  # Exact ordinary check_ref semantics check path and SHA; the strict expansion
  # guard preserves every original metadata field separately in the full proposal.
  refs=[]
  for ref in event['evidence']:
   assert set(ref)=={'path','bytes','sha256','json_pointer'}
   bare={k:v for k,v in ref.items() if k!='json_pointer'}
   if bare not in refs:refs.append(bare)
  if proposal_pin not in refs:refs.append(proposal_pin)
  out['evidence']=refs
  out['next_action']=semantic(proposal_pin,f'/events/{index}/next_action')
  out['revisit_triggers']=semantic(proposal_pin,f'/events/{index}/revisit_triggers')
  out['exact_expanded_event']=semantic(proposal_pin,f'/events/{index}')
  out['exact_expanded_event']['expanded_sha256']=sha256(canon(event)).hexdigest()
 return out
def expand_event(compact,index,proposal_pin,proposal):
 full=proposal['events'][index]
 assert compact==compact_event(full,index,proposal_pin),'Compact event differs from exact full original event'
 return copy.deepcopy(full)
def main():
 raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();events=[json.loads(x) for x in raw.splitlines()]
 prop=json.loads((R/P).read_bytes());pref=pin(P);suffix=prop['events'];assert suffix==events[-64:]
 packed=[compact_event(e,i,pref)for i,e in enumerate(suffix)]
 assert [expand_event(e,i,pref,prop)for i,e in enumerate(packed)]==suffix
 before=events[:-64];oldraw=sum(len(canon(e))+1 for e in suffix);newraw=sum(len(canon(e))+1 for e in packed)
 checker_path=R/'apoly/research_commitments.py';checker_raw=checker_path.read_bytes()
 assert len(checker_raw)==16529 and sha256(checker_raw).hexdigest()=='fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb'
 spec=importlib.util.spec_from_file_location('official_predicates',checker_path);m=importlib.util.module_from_spec(spec);exec(compile(checker_raw,str(checker_path),'exec'),m.__dict__)
 actual=m.project(events);compact=m.project(before+packed)
 for cid in actual:
  for field in ['status','question','completion_test','revisit_after','lines','dependencies','watch_lines','watch_inputs']:
   assert actual[cid][field]==compact[cid][field]
 scope=json.loads((R/'campaign-code/theory413/executed-scope-v1.json').read_bytes())
 assert m.closure_check(events,scope)==m.closure_check(before+packed,scope)
 seen=set()
 for e in packed:
  for ref in e.get('evidence',[]):
   k=(ref['path'],ref['sha256'])
   if k not in seen:m.check_ref(R,ref);seen.add(k)
 for old,new in zip(suffix,packed):
  predicates=lambda e:{(r['path'],r['sha256'])for r in e.get('evidence',[])}
  assert predicates(old)<=predicates(new)
 controls=[]
 def hostile(name,mut):
  p=copy.deepcopy(packed[1]);mut(p)
  try:expand_event(p,1,pref,prop)
  except (AssertionError,KeyError,IndexError,TypeError):controls.append(dict(name=name,status='REJECTED'));return
  raise AssertionError(name)
 hostile('drop_original_evidence_predicate',lambda p:p['evidence'].pop(0))
 hostile('change_coverage_digest',lambda p:p['evidence'][0].update(sha256='0'*64))
 hostile('drop_proposal_evidence_pin',lambda p:p['evidence'].pop())
 hostile('substitute_another_parent',lambda p:p.update(commitment_id=packed[2]['commitment_id']))
 hostile('change_completion_test',lambda p:p.update(original_completion_test='shorter'))
 hostile('close_parent_instead_of_partial',lambda p:p.update(outcome='closed'))
 hostile('change_next_action_target',lambda p:p['next_action'].update(json_pointer='/events/2/next_action'))
 hostile('change_watch_target',lambda p:p['revisit_triggers'].update(json_pointer='/events/2/revisit_triggers'))
 hostile('change_expanded_digest',lambda p:p['exact_expanded_event'].update(expanded_sha256='0'*64))
 hostile('omit_full_record_preserved',lambda p:p['exact_expanded_event'].pop('full_record_preserved'))
 out=dict(schema='Theory414FutureEventEncodingExperiment-v2',status='PASS-READ-ONLY-EXPERIMENT',
 full_proposal=pref,original_suffix_bytes=oldraw,compact_suffix_bytes=newraw,saved_bytes=oldraw-newraw,current_ledger_bytes=len(raw),
 estimated_four_campaign_sizes=[dict(campaign=414+i,original_projection=len(raw)+(i+1)*(oldraw+3585),compact_projection=len(raw)+(i+1)*(newraw+3585))for i in range(4)],
 exact_original_events_preserved_in_full_proposal=True,all64events_round_trip_equal=True,
 original_project_scheduling_and_status_equal=True,original_closure_check_root_none_equal=True,
 original_evidence_predicates_preserved_and_proposal_pin_added=True,actual_unique_evidence_predicates_checked=len(seen),
 original_checker_implementation=pin('apoly/research_commitments.py'),hostile_controls=controls,
 limits=['Synthetic serialization experiment over actual completed413 evidence; not414 execution or closure.',
 'Official ordinary check_ref ignores bytes and json_pointer fields. Exact metadata/row identities remain in proposal and are checked by the additional canonical expansion guard.',
 'Predicted suffix size is not a cap guarantee. Every actual append must verify total bytes strictly below100000000.',
 'CLI list now exposes exact semantic next_action reference, a representation already used in retained historical fields; consumers need documented resolver or pointer inspection.'],
 root_adjudicated=False,mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0)
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()
