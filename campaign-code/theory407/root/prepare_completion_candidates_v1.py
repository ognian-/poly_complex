import json,hashlib,gzip
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory407/';H=D+'root/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b
 else:f.write_bytes(b)
rec=read(D+'review-publication/complete-class-predicate-review-v1.json');s=read(H+'execution-scope-v1.json');sel=read(H+'selected-records-input-v1.json');p='planning/after-theory402/discussion-supplement-v1.json';orig=read(p)['next_tests'][2];mp=read(D+'opening-inventory/literal-mapping-v1.json.gz')['rows'];rows=[]
for b in rec['bindings']:
 m=next(r for r in mp if (r['commitment_id'],r['facet_id'])==(b['commitment_id'],b['facet_id']))
 rows.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],literal_facet_question=orig['question'],literal_completion_test=orig['bounded_completion_predicate'],guards=orig['hostile_controls'],original_literal_ref=dict(manifest=pin(p),json_pointer='/next_tests/2'),binding_index=m['binding_index'],all_context_indices=m['all_context_indices'],original_mapping=dict(manifest=pin(D+'opening-inventory/literal-mapping-v1.json.gz'),json_pointer='/rows/'+str(mp.index(m)))))
lit=H+'complete-class-original-literal-view-v1.json';freeze(lit,dict(schema='Theory407OriginalLiteralCompletionView-v1',rows=rows,qualification='Exact original discussion question, completion predicate and hostile controls, joined to the three original binding identities; no replacement of historical evidence.',automatic_promotions=0))
completed=[]
for i,r in enumerate(rows):
 completed.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=r['binding_index'],all_historical_context_indices=r['all_context_indices'],literal_reference=dict(**pin(lit),json_pointer='/rows/'+str(i)),literal_facet_question=r['literal_facet_question'],literal_completion_test=r['literal_completion_test'],literal_guards=r['guards'],proof_evidence=[pin(H+'marking/derivations-v1.md'),pin(D+'review-geometry/review-derivations-v1.md'),pin(H+'mathematical-adjudication-v1.md')],dependency_evidence=rec['evidence'][1:]+[pin(D+'review-publication/complete-class-predicate-review-v1.json')],reopening_conditions=['A flaw in the fixed receiver Hodge40 criterion, original marking, residue comparison or actual cycle construction reopens this exact rational completeness result.','Changed surface, elliptic factors, Hodge structure or marking requires a new comparison; no transfer to special or moving fibres.','Compact integral index5 and NS index720 gluing, integral generation, family transport and geometric cochain comparison remain separate pending commitments.'],record_ids=[sel['records'][88]['id']],full_literal_predicate_proved=True,full_parent_closed=False))
freeze(H+'binding-completion-candidates-v1.json',dict(schema='Theory407ExactBindingCompletionCandidates-v1',selected_records=pin(H+'selected-records-input-v1.json'),opening_operative_view=s['operative_binding_view'],literal_questions=pin(lit),completed_bindings=completed,root_mathematical_decision='Accept exact rational completeness predicate; independent serialized comparison required before lifecycle publication.',automatic_promotions=0,full_parent_closed=False))
print('Prepared exact three-binding candidate and literal view')
