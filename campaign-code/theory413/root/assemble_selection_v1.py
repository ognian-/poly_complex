"""Root-only serialization of individually adjudicated current receiver statements.

Execution requires fresh per-record independent reviews and root mathematics.
Original evidence pins are verified, never refreshed to conceal changed bytes.
"""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory413/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def checked(x):
 if isinstance(x,str):return pin(x)
 p=str(Path(x['path']).relative_to(R))if Path(x['path']).is_absolute()else x['path']
 z=pin(p);assert z['bytes']==x['bytes']and z['sha256']==x['sha256'],'Changed original evidence '+x['path']
 return z
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen '+p
 else:f.write_bytes(b)
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
oldpath='campaign-code/theory412/root/selected-records-input-v1.json'
assert (R/oldpath).exists()
old=read(oldpath)['records'];tests=read(H+'execution-test-portfolio-v1.json')['tests']
specs={'integral-history':('integral-history/proposed-records-v1.json','review-math'),'analytic':('analytic/proposed-records-v1.json','review-math'),'geometry':('geometry/proposed-records-v1.json','review-math'),'root-marking':('root/marking/proposed-records-v1.json','review-math'),'root-runtime':('runtime/proposed-records-v2.json','review-runtime')}
outline=read(H+'publication-outline-v1.json');precedence=read(H+'current-producer-precedence-v3.json');services=read(H+'record-service-associations-v2.json')['by_ordinal']
assert precedence['root_adjudicated'] is True
boundary='Written arguments, exact computations, interval certificates, independently reconstructed kernels and separately callable checked instances retain distinct authority. No native composition, global formal proof or compound parent closure is inferred.'
rows=[]
for lane,(tail,reviewdir) in specs.items():
 p=D+tail;rp=D+reviewdir+('/advisory-packet-v1.json' if reviewdir=='review-math' else '/advisory-review-v1.json');qp=D+reviewdir+('/per-record-adjudications-v1.json' if reviewdir=='review-math' else '/per-record-review-v1.json');rr=read(qp)['records'];rr=list(rr.values())if isinstance(rr,dict)else rr;qs={r['ordinal']:r for r in rr}
 for i,c in enumerate(read(p)['records']):
  n=c['ordinal'];prev=old[n-1];q=qs[n];statement=q.get('qualified_statement',q.get('accepted_statement'));debt=q.get('current_residual',c.get('remaining_operand'));nxt=q.get('next_exact_test',c['next_exact_test']);receiver=c.get('actual_receiver',c.get('receiver'));title=q.get('qualified_title')or {30:'Guarded CIR state and PF comparison with current analytic inputs',65:'CIR state and PF comparison preserves the original channel interface',31:'Iterated smooth CM inputs with retained conductor obligations'}.get(n,outline['titles'][str(n)])
  guards=list(c.get('guards',[]))+q.get('qualifications',q.get('guards',[]));ev=[checked(x)for x in c.get('evidence',[])]+[pin(rp),pin(qp),pin(H+'mathematical-adjudication-v3.md')]
  ev += [checked(x)for x in q.get('evidence',q.get('evidence_pins',[]))]
  for item in precedence['qualifications']:
   if n in item['consumer_test_ordinals']:
    guards += [item['qualification'],'Completed current input: '+item['completed_input'],'Operative remaining boundary: '+item['remaining_boundary']]
    ev += [pin(H+'current-producer-precedence-v3.json')]+[checked(x)for x in item['evidence']]
  if n==11:
   statement += ' Historical completed input recovered: Theory365 constructs both actual-law normal UCP integral channels on the same heat carrier, proves arbitrary-normal-ancilla cb error at most2epsilon (selected4epsilon/A), and supplies the faithful-reference relative-entropy hostile. Twelve exact literal bindings, including the original/selected geometric-TV predicate, are recovered with zero new proof or execution credit.'
   title='Original continuous entropy and recovered arbitrary-ancilla channel bound'
   guards += ['Historical recovery originates in the pinned Theory365 proof; current admission is not a new proof. The original heat/predual/law/TV and all81-slot guards remain; no ancillary faithfulness is inferred.']
   ev += [pin('campaign-code/theory413/review-publication/historical-completion-recovery-proposal-v2.json'),pin('campaign-code/theory365/clock-object/tv-sampling-channel-proof-v1.md')]
   nxt += ' Consume the recovered same-law cb theorem as an existing input; do not reprove its completed three-test predicate.'
  assert all(isinstance(x,str)and x for x in [title,statement,debt,nxt,receiver]),n
  sourceids=c.get('source_action_ordinals',c.get('source_ids',prev['source_action_ordinals']))
  rows.append(dict(schema='Theory413RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=title,campaign='Theory413',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=receiver,guards=list(dict.fromkeys(guards+[boundary])),remaining_operand=debt,next_exact_test=nxt,original_candidate_next_exact_test=c['next_exact_test'],parents=c.get('parents',c.get('parent_commitment_ids',prev['parents'])),test_ordinals=[n],source_action_ordinals=list(dict.fromkeys(sourceids)),consumes_record_ids=[prev['id']],evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(oldpath,n-1),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth=q.get('independent_review_depth',q.get('authority','Fresh receiver-local review; exact depth retained in pinned packet.')),callable_services=services.get(str(n),[]),callable_service_admission='Root registry admission and actual public invocation are distinct from written result admission.',continuity_association_boundary='Original compound predicates remain. Completed local producers are inputs; a watched edge does not discharge a consumer.'))
rows.sort(key=lambda r:r['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
freeze(H+'selected-records-input-v1.json',dict(schema='Theory413RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(H+'current-producer-precedence-v3.json')],fresh_reviews=[pin(D+rd+('/advisory-packet-v1.json' if rd=='review-math' else '/advisory-review-v1.json'))for rd in sorted({r for _,r in specs.values()})]))
print('Selected all89 individually reviewed current records')
