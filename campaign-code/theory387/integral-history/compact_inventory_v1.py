from pathlib import Path
import gzip,json,hashlib
D=Path(__file__).resolve().parent
f=gzip.open(D/'all750-literal-bindings-v1.json.gz','rt');buf='';pos=0;dec=json.JSONDecoder();start=False;rows=[]
while True:
 if pos>=len(buf)-100000:
  buf=buf[pos:]+f.read(4000000);pos=0
 while pos<len(buf)and buf[pos]in ' \n\r\t[,]':pos+=1
 if pos==len(buf):break
 try:x,end=dec.raw_decode(buf,pos)
 except json.JSONDecodeError:
  more=f.read(4000000)
  if not more:raise
  buf=buf[pos:]+more;pos=0;continue
 pos=end
 r=x['latest_receiver'];fp=r['latest_primary_facet_pass'];bp=r['latest_primary_binding_pass'];orig=x['original_registered_context'];rows.append({'commitment_id':x['commitment_id'],'facet_id':x['facet_id'],'literal_question':x['literal_historical_question'],'original_request':orig.get('explicit_prospective_request',fp.get('literal_prospective_request')),'original_operand':orig.get('current_remaining_operand',fp.get('literal_original_operand')),'current_operand':r['latest_root_current_residual'],'current_receiver_coverage_ref':r['latest_coverage_ref'],'complete_context_refs':x['all_context_refs'],'original_guard_payload':x['original_operative_row']['guards'],'previous_group':fp.get('receiver_comparison_group'),'previous_local_argument':fp.get('receiver_local_argument'),'previous_family':fp.get('mathematical_family'),'latest_qualifications':r['latest_root_review_qualifications'],'completed_scoped_inputs':r['completed_partial_clauses_as_inputs']})
assert len(rows)==750
(D/'literal-binding-questions-v1.json.gz').write_bytes(gzip.compress(json.dumps(rows,sort_keys=True).encode(),mtime=0))
facets={r['facet_id']:r for r in rows};groups={}
for r in facets.values():groups.setdefault(r['previous_group'],[]).append({'facet':r['facet_id'],'question':r['original_request'],'operand':r['original_operand']})
(D/'literal-facet-questions-v1.json').write_text(json.dumps(groups,indent=2));print('750 bindings',len(facets),'facets',[(k,len(v))for k,v in groups.items()])
