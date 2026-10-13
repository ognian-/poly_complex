from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent;R=D.parents[2]
def read(p):
 b=Path(p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def pin(p):
 b=p.read_bytes();return{'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
A=read(R/'campaign-code/theory400/root/assignment-analytic-v1.json');B=read(D/'binding-handoff-v1.json.gz');C=read(R/A['inputs']['current_coverage']['path'])
assert len(B['rows'])==950
for b,idx,pair in zip(B['rows'],A['binding_row_indices'],A['binding_pairs']):
 c=C['rows'][idx];assert[b['commitment_id'],b['facet_id']]==pair
 for k in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_question_and_guard_input','all_context_indices','current_precise_scoped_residuals','current_completed_clause_inputs']:assert b[k]==c.get(k),(idx,k)
 assert not b['facet_closed'] and not b['broader_parent_closed']
assert len(read(D/'per-test-results-v1.json')['records'])==21
assert len(read(D/'facet-results-v1.json')['facets'])==257
assert len(read(D/'parent-results-v1.json')['parents'])==17
assert len(read(D/'discovery-consumer-results-v1.json')['rows'])==212
s=read(D/'source-actions-v1.json');assert len(s['literal'])==12 and len(s['supplemental'])==8
cert=read(D/'seven-scale-tail-certificate-v1.json');assert cert['complete_parameter_rectangle_certified'] and cert['cell_count']==1 and cert['all_ninth_disjoint']
# Validate every advisory manifest file at this phase boundary.
packet=read(D/'advisory-packet-v1.json')
for p in packet['files'].values():
 b=(R/p['path']).read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256']
for p in D.glob('*'):
 if p.is_file():assert p.stat().st_size<100_000_000
out={'schema':'Theory400AnalyticValidation-v1','passed':True,'tests':21,'bindings':950,'literal_fields_exactly_preserved':True,'facets':257,'parents':17,'sources':[12,8],'discovery_consumers':212,'final_mellin_rectangle_complete':True,'all_artifacts_below100MB':True,'automatic_promotions':0,'mathematical_authority':'Structural and exact receipt consistency only; independent source/skeptic/root review still required'}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory400AnalyticSeal-v1','files':files,'root_adoption_required':True,'automatic_promotions':0},indent=2)+'\n');print(out)
