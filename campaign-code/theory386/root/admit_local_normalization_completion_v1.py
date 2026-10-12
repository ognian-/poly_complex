"""Root's exact eight-binding completion; broad parents and other facets remain pending."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
fid='370-frontier-certified-Gamma-normalization-DAG';rid='t386-analytic-outward-shared-Gamma-normalization-DAG'
cvp=D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz';cv=read(cvp)
bs=[dict(commitment_id=r['commitment_id'],facet_id=fid,opening_binding_ref=dict(manifest=pin(cvp),json_pointer='/rows/'+str(i),full_record_preserved=True))for i,r in enumerate(cv['rows'])if r['facet_id']==fid];assert len(bs)==8
proofs=[pin(D+p)for p in ['review-analytic/fullreview-v1.md','review-analytic/normalization_dag_v2.py','review-analytic/normalization-repair-v1.json','review-publication/normalization-closure-review-v2.json']]
dec=freeze(O+'local-normalization-completion-v1.json',dict(schema='RootExactLocalCompletion-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,facet_id=fid,record_id=rid,completed_bindings=bs,completion_test='Execute one outward-rounded schedule and shared normalization with an explicit cost/error budget.',original_guards=['Numerical enclosure is not a Gamma algebraic relation, rational surface map or cycle.'],root_argument='The actual original Euler schedule has positive-real remainder enclosures, symbolic shared-power cancellation and binary-grid outward rounding at every counted arithmetic node, including the repaired final reciprocal. Independently reconstructed unequal and tie inputs have tolerance-met and node counts3119<=10000 or6191<=20000. This meets the exact existential finite-DAG test. Native lowering, algebraic Gamma relations, source law provenance, CM surface maps and exterior syzygies are broader or different tests; they do not keep this exact local test pending.',evidence=proofs,full_parent_closed=False,new_whole_binding_closures=8,old_completed_inputs=86,new_completed_inputs=94,executed_binding_passes=2298,successor_operative_bindings=2290,successor_operative_facets=556,broad_parents_pending=63,historical_contexts_preserved=5307,remaining_broader_questions_retained=True))
p='campaign-code/theory370/root/selected-records-input-v1.json';old=next(r for r in read(p)['records']if r['id']==fid)
canonical=json.dumps(old,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
q=read(O+'reviewed-record-receiver-qualifications-v1.json')
q.update(previous_qualifications=pin(O+'reviewed-record-receiver-qualifications-v1.json'))
q['qualifications'].append(dict(record_id=fid,historical_record_sha256=sha256(canonical).hexdigest(),historical_record_manifest=pin(p),historical_statement=old['statement'],historical_guards=old['guards'],current_statement='The exact registered finite shared Gamma-normalization DAG test is completed in Theory386 by the reviewed outward-rounded v2 Euler schedule, including the final reciprocal, explicit errors and operation budget. All eight local parent/facet bindings are completed inputs; broader native, Gamma algebraic, geometric-map and Hodge questions remain pending.',current_guards=old['guards']+['Positive-real rational bounded inputs and declared numerical tolerance/operation budget. No complex branch, physical randomness, algebraic period identity or native operation is inferred.'],retained_residual='This exact local existential test is complete. Further native lowering, complex branches, algebraic Gamma relations and rational surface/H1/cycle maps are separate open tests on their retained broader facets.',current_local_status='completed-local-test',completed_local_bindings=[{k:b[k]for k in ['commitment_id','facet_id']}for b in bs],completed_by_record=rid,completion_decision=dec,evidence=proofs+[dec],native_execution=False,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
freeze(O+'reviewed-record-receiver-qualifications-v2.json',q)
print(json.dumps(dict(status='ROOT-EXACT-LOCAL-COMPLETION',bindings=8,broader_parents_closed=0)))
