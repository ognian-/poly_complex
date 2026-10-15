"""Read-only size experiment; no ledger or official checker mutation."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3]
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def pack_refs(refs):
 common=[];index={};occ=[]
 for ref in refs:
  assert type(ref)is dict and set(ref)=={'path','bytes','sha256','json_pointer'}
  base={k:v for k,v in ref.items() if k!='json_pointer'};key=canon(base)
  if key not in index:index[key]=len(common);common.append(base)
  occ.append([index[key],ref['json_pointer']])
 return dict(schema='ExactReferenceSequence-v1',dictionaries=common,occurrences=occ,expanded_sha256=sha256(canon(refs)).hexdigest())
def unpack_refs(p):
 assert type(p)is dict and set(p)=={'schema','dictionaries','occurrences','expanded_sha256'} and p['schema']=='ExactReferenceSequence-v1'
 ds=p['dictionaries'];assert type(ds)is list and ds and len({canon(x) for x in ds})==len(ds)
 for ref in ds:
  assert type(ref)is dict and set(ref)=={'path','bytes','sha256'}
  assert type(ref['bytes'])is int and ref['bytes']>=0 and type(ref['path'])is str and ref['path']
 out=[];used=set()
 for row in p['occurrences']:
  assert type(row)is list and len(row)==2 and type(row[0])is int and 0<=row[0]<len(ds) and type(row[1])is str and row[1].startswith('/rows/')
  used.add(row[0]);out.append(dict(ds[row[0]],json_pointer=row[1]))
 assert used==set(range(len(ds))) and sha256(canon(out)).hexdigest()==p['expanded_sha256']
 return out
def transform(event):
 out=copy.deepcopy(event)
 if event['event']=='attempt':
  e=pack_refs(event['evidence']);out['evidence']=copy.deepcopy(e['dictionaries']);out['exact_evidence_occurrences']=e
  n=event['next_action']['full_receiver_feedback'];out['next_action']['full_receiver_feedback']=pack_refs(n)
  out['expanded_event_sha256']=sha256(canon(event)).hexdigest()
 return out
def expand(event):
 out=copy.deepcopy(event)
 if event['event']=='attempt':
  pack=out.pop('exact_evidence_occurrences');assert out['evidence']==pack['dictionaries'];out['evidence']=unpack_refs(pack)
  out['next_action']['full_receiver_feedback']=unpack_refs(out['next_action']['full_receiver_feedback'])
  expected=out.pop('expanded_event_sha256');assert sha256(canon(out)).hexdigest()==expected
 return out
def main():
 raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();events=[json.loads(x) for x in raw.splitlines()]
 suffix=events[-64:];new=[transform(e) for e in suffix]
 assert [expand(e) for e in new]==suffix
 oldsum=sum(len(canon(e))+1 for e in suffix);newsum=sum(len(canon(e))+1 for e in new)
 base=len(raw)
 controls=[]
 def hostile(name,mut):
  v=copy.deepcopy(new[1]);mut(v)
  try:expand(v)
  except (AssertionError,KeyError,IndexError,TypeError):controls.append(dict(name=name,status='REJECTED'));return
  raise AssertionError(name)
 hostile('drop_row_occurrence',lambda v:v['exact_evidence_occurrences']['occurrences'].pop())
 hostile('duplicate_row_occurrence',lambda v:v['exact_evidence_occurrences']['occurrences'].append(v['exact_evidence_occurrences']['occurrences'][0]))
 hostile('change_coverage_digest',lambda v:v['exact_evidence_occurrences']['dictionaries'][0].update(sha256='0'*64))
 hostile('change_row_index',lambda v:v['exact_evidence_occurrences']['occurrences'][0].__setitem__(1,'/rows/0'))
 hostile('boolean_dictionary_index',lambda v:v['exact_evidence_occurrences']['occurrences'][0].__setitem__(0,True))
 hostile('negative_dictionary_index',lambda v:v['exact_evidence_occurrences']['occurrences'][0].__setitem__(0,-1))
 hostile('evidence_list_disagrees',lambda v:v['evidence'][0].update(sha256='0'*64))
 hostile('change_next_action',lambda v:v['next_action']['full_receiver_feedback']['occurrences'].pop())
 # Compare exact ordinary check_ref predicates. This original implementation checks contained path and SHA; byte/json_pointer fields are documentary.
 def original_predicates(e):return {(r['path'],r['sha256']) for r in e.get('evidence',[])}
 assert [original_predicates(e)for e in suffix]==[original_predicates(e)for e in new]
 report=dict(schema='Theory414FutureEventEncodingExperiment-v1',status='PASS-READ-ONLY-EXPERIMENT',
 original_suffix_bytes=oldsum,compact_suffix_bytes=newsum,saved_bytes=oldsum-newsum,current_ledger_bytes=base,
 estimated_four_campaign_sizes=[dict(campaign=414+i,original_projection=base+(i+1)*(oldsum+3585),compact_projection=base+(i+1)*(newsum+3585))for i in range(4)],
 exact_expansion_equal_original_all64events=True,all63attempt_evidence_predicate_sets_equal=True,hostile_controls=controls,
 original_checker_pin=dict(path='apoly/research_commitments.py',bytes=(R/'apoly/research_commitments.py').stat().st_size,sha256=sha256((R/'apoly/research_commitments.py').read_bytes()).hexdigest()),
 authority='Engineering size/equivalence experiment only; no future research event constructed, no root adoption, no ledger or checker mutation.',
 mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0)
 print(json.dumps(report,indent=2,sort_keys=True))
if __name__=='__main__':main()
