from pathlib import Path
import json,gzip,hashlib,datetime,collections
D=Path(__file__).parent;old=json.load(gzip.open('campaign-code/theory387/integral-history/literal-binding-questions-v1.json.gz','rt'));lookup={(x['commitment_id'],x['facet_id']):x for x in old};W=json.load(open('campaign-code/theory387/successor-prep/whole-view-assignment-v2.json'));cache={}
def resolve(ref):
 p=ref['manifest']['path']
 if p not in cache:cache[p]=json.load(open(p))
 v=cache[p]
 for k in ref['json_pointer'].split('/')[1:]:v=v[int(k)]if isinstance(v,list)else v[k]
 return v
rows=[]
for b in W['operative_binding_assignments']:
 if b['primary_lane']!='integral-history':continue
 x=lookup[b['commitment_id'],b['facet_id']];r=resolve(b['current_residual_ref']);rows.append({'operative_incidence_index':b['operative_incidence_index'],'commitment_id':b['commitment_id'],'facet_id':b['facet_id'],'literal_question':x['literal_question'],'original_request':x['original_request'],'original_operand':x['original_operand'],'full_historical_qualifications':x['original_guard_payload'],'previous_group':x['previous_group'],'current_residual':r,'current_residual_ref':b['current_residual_ref'],'source_contexts':x['complete_context_refs'],'query':b['facet_id'].replace('-',' ')+' '+str(x['original_request'])+' '+str(r),'query_phase':'Receiver-local producer adaptation after mathematicalfamilyconstructions; nofirst-originclaim; frozenbeforechoosingcandidateforthisbinding.','required_producer_commitment':b['commitment_id'],'frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
(D/'all750-receiver-prospective-questions-v1.json.gz').write_bytes(gzip.compress(json.dumps(rows).encode(),mtime=0));print('literal original/latest resolved',len(rows),'facets',len({r['facet_id']for r in rows}))
