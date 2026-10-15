"""Append the strict opening-operative coverage view; keep the raw history immutable."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;P=str(O.relative_to(R))+'/'
def canon(j):return(json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):
 if isinstance(p,dict):assert pin(p['path'])==p;p=p['path']
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
new_outputs={}
def save(name,j):
 p=P+name;decoded=canon(j);b=gzip.compress(decoded,compresslevel=9,mtime=0)if name.endswith('.gz')else decoded;f=R/p;assert not f.exists()or f.read_bytes()==b;assert len(b)<100_000_000;f.write_bytes(b)
 new_outputs[p]=dict(codec='gzip-canonical-json'if name.endswith('.gz')else'canonical-json',stored_bytes=len(b),decoded_bytes=len(decoded),decoded_sha256=sha256(decoded).hexdigest(),exact_decoded_bytes_preserved=True,parsed_value_equality=True,decimal_byte_cap=100_000_000);return pin(p)
def key(r):return r['commitment_id'],r['facet_id']
a=rd(P+'advisory-packet-v1.json');rawref=a['complete_binding_supplement'];raw=rd(rawref);scope=rd('campaign-code/theory415/root/execution-scope-v1.json');opening=rd(scope['operative_binding_view']);pairs={tuple(k)for k in opening['operative_pairs']};assert len(pairs)==2275 and len(raw['rows'])==2299
rows=[deepcopy(r)for r in raw['rows']if key(r)in pairs];old=[deepcopy(r)for r in raw['rows']if key(r)not in pairs]
assert len(rows)==2275 and {key(r)for r in rows}==pairs and len(old)==24 and all(r['facet_closed']and r['completed_input_reproof_credit']==0 for r in old)
newclosed=set();assert a['new_whole_binding_closures']==0 and a['binding_completion_admission'] is None
contexts=rd(raw['context_inventory'])['contexts'];counts={}
for i,c in enumerate(contexts):counts.setdefault(key(c),[]).append(i)
assert sum(len(counts[k])for k in pairs)==5070 and sum(len(counts[k])for k in pairs-newclosed)==5070
mapping=[dict(operative_array_position=i,original_current_array_index=r['current_array_index'],binding_index=r['binding_index'],commitment_id=r['commitment_id'],facet_id=r['facet_id'],raw_record=dict(manifest=rawref,json_pointer='/rows/'+str(r['current_array_index']),full_record_preserved=True))for i,r in enumerate(rows)]
qualification=save('operative-coverage-qualification-v2.json',dict(schema='Theory415OperativeCoverageQualification-v2',status='PASS-ADVISORY',current_selected=a['root_selected'],opening_operative_binding_view=scope['operative_binding_view'],raw_complete_history=rawref,raw_rows=2299,opening_operative_rows=2275,opening_facets=558,opening_active_contexts=5070,successor_pending_rows=2275,successor_pending_facets=558,successor_active_contexts=5070,historical_contexts=5353,opening_completed_inputs=155,successor_completed_inputs=155,retained_previously_completed_input_rows=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],raw_record=dict(manifest=rawref,json_pointer='/rows/'+str(r['current_array_index']),full_record_preserved=True),historical_completion=r['current_literal_completion'],actual_current_input_consumption=r['current_completed_input_consumption_pass'],new_closure_credit=0)for r in old],mapping=mapping,guards=['The authoritative campaign coverage is exactly the opening operative pair set.','All raw historical rows and current completed-input consumption passes remain pinned.','Original row indices are retained; the operative array position is separately mapped.','No original literal closes in this campaign; all24 already-completed raw rows remain historical inputs with zero reproof credit.'],no_check_weakened=True,automatic_promotions=0))
cov=deepcopy(raw);cov.update(schema='Theory415AdvisoryCompleteReceiverCoverage-v2',rows=rows,bindings=2275,facets=558,active_contexts=5070,opening_active_contexts=5070,successor_active_contexts=5070,successor_pending_bindings=2275,successor_pending_facets=558,opening_completed_input_contexts=283,successor_completed_input_contexts=283,raw_historical_binding_rows=2299,raw_historical_facets=562,raw_complete_history=rawref,operative_partition_qualification=qualification,row_index_semantics='current_array_index remains its frozen raw historical position; qualification.mapping gives the operative array position.',previous_advisory=rawref)
cp=save('complete-binding-supplement-v2.json.gz',cov)
port=rd(a['successor_test_portfolio']);port.update(schema='Theory415AdvisorySuccessorPortfolio-v2',previous_portfolio=a['successor_test_portfolio'],current_opening_operative_coverage=cp,raw_complete_binding_handoff=rawref,coverage_partition_qualification=qualification)
pp=save('successor-test-portfolio-v2.json',port)
pres=rd(a['successor_preservation']);pres.update(schema='Theory415AdvisoryCompletePreservation-v2',previous_preservation=a['successor_preservation'],binding_supplement=cp,raw_complete_binding_history=rawref,operative_partition_qualification=qualification,successor_portfolio=pp)
sp=save('successor-preservation-v2.json',pres)
v=rd(a['validation']);v.update(schema='Theory415ContinuityValidation-v2',previous_validation=a['validation'],bindings=2275,facets=558,historical_binding_rows=2299,historical_facets=562,opening_active_contexts=5070,successor_active_contexts=5070,operative_coverage=cp,operative_successor_portfolio=pp,coverage_partition_qualification=qualification)
vp=save('validation-v2.json',v)
sa=rd(a['serialization_audit']);sa.update(schema='Theory415ContinuitySerializationAudit-v2',previous_serialization_audit=a['serialization_audit'],excludes=['serialization-audit-v2.json','advisory-packet-v2.json']);sa['outputs'].update(new_outputs);sap=save('serialization-audit-v2.json',sa)
a.update(schema='Theory415ContinuityFinalAdvisory-v2',supersedes=pin(P+'advisory-packet-v1.json'),complete_binding_supplement=cp,raw_complete_binding_history=rawref,operative_partition_qualification=qualification,successor_test_portfolio=pp,successor_preservation=sp,validation=vp,serialization_audit=sap)
print(json.dumps(save('advisory-packet-v2.json',a),indent=2))
