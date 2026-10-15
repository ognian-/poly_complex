"""Serialize root's explicitly reviewed Theory417 mathematics; no atlas writes."""
from pathlib import Path
from hashlib import sha256
import argparse,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=(R/Path(p)).resolve().relative_to(R);b=(R/p).read_bytes()
 return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def check(x):
 y=pin(x['path']);assert (x['bytes'],x['sha256'])==(y['bytes'],y['sha256']),x;return y
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
def put(p,j):
 b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists()or f.read_bytes()==b,'Immutable output differs: '+p
 if not f.exists():f.write_bytes(b)
def build(rev):
 admission=read(H+'reviewed-inputs-v1.json')
 assert admission['root_adjudicated']is True and admission['adjudicated_by']=='root'and admission['automatic_promotions']==0
 assert admission['all_five_lanes_reviewed']is True
 for p in admission['reviews'].values():check(p)
 reviews=admission['reviews'];paths=admission['candidate_records'];prevpath='campaign-code/theory416/root/selected-records-input-v2.json'
 prev={r['ordinal']:(i,r)for i,r in enumerate(read(prevpath)['records'])};outline=read(H+'publication-outline-v2.json')
 quals=read(H+'current-qualification-proposals-v3.json')['qualifications']
 for q in quals:
  for e in q['evidence']:check(e)
  q['root_adjudicated']=True;q['adjudicated_by']='root';q['mathematical_review_admission']=pin(H+'reviewed-inputs-v1.json')
 pp=H+f'current-producer-precedence-v{rev}.json'
 put(pp,dict(schema='Theory417CurrentProducerPrecedence-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualifications=quals,original_predicates_preserved=True,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),root_review_admission=pin(H+'reviewed-inputs-v1.json')))
 substitutions={
  'pendingwrittengeometricproof/independentreview/rootadmission':'with reviewed geometric divisor proof and root admission',
  'Adopt theactualsupportedfunctionproof and original312 pullback compilation, then construct':'Use the reviewed supported-function proof and completed original312 pullback compilation to construct',
  'Complete projective gluing/polarizeddual':'Use the already glued affine quotient and construct its explicit projective embedding/polarized dual',
  'Pascalparalleltransport':'Pascal coordinate pullback T(+delta_a) and horizontal coefficient transport T(-delta_a)',
 }
 rows=[];edits=[]
 for lane,pref in paths.items():
  check(pref);p=pref['path']
  for i,c in enumerate(read(p)['records']):
   n=c['ordinal'];pi,pr=prev[n];fields={k:c[k]for k in ['statement','remaining_operand','next_exact_test']}
   for k in fields:
    for a,b in substitutions.items():
     if a in fields[k]:fields[k]=fields[k].replace(a,b);edits.append(dict(ordinal=n,field=k,original=a,current=b))
   if n in (9,45):
    original='Recomputing the full1457-direction gradient at each of three changed positive NPT states gives three strict descending quotient steps, ending2.619625010778789352..., below416. Actual positive block and negative partial-transpose certificates remain.'
    corrected='The inherited raw matrices have exact trace7200061/7200000. After dividing every matrix and saved direction by this scalar, three fixed-direction steps are trace-one, positive, NPT and strictly descending, ending2.619922939816220471833294268807861080899172795853295984, below the independently normalized416 endpoint. The full1457-direction gradient of the normalized objective has not been recomputed. Historical raw quotients are explicitly superseded.'
    assert original in fields['statement']
    fields['statement']=fields['statement'].replace(original,corrected)
    edits.append(dict(ordinal=n,field='statement',original=original,current=corrected))
    fields['remaining_operand'] += ' Recompute the gradient of the exactly normalized objective before claiming a new gradient method or optimality.'
    fields['next_exact_test'] += ' Recompute the gradient of the exactly normalized objective and advance a certified trace-one NPT step.'
   ev=[check(x)for x in c.get('evidence',[])if isinstance(x,dict)and'path'in x]
   for key in ['proof','additional_proof']:
    x=c.get(key)
    if isinstance(x,dict)and'path'in x:ev.append(check(x))
    elif isinstance(x,list):ev.extend(check(y)for y in x if isinstance(y,dict)and'path'in y)
   ev += [check(reviews[lane]),pin(H+'mathematical-adjudication-v1.md'),pin(H+'reviewed-inputs-v1.json'),pin(pp)]
   guards=['Actual source/target, coefficient ring, domain, branch, orientation, grading, variance, state, clock, effectivity and native-realization boundaries remain binding. Full original guards are preserved by exact references.',
    'Current explicitly reviewed qualifications replace only the named completed subclauses; full original questions, comparison maps and broader parents remain pending unless separately closed by exact literal admission.',
    'Written proofs, exact/interval computations, source-scoped results, separately callable checkers and native composition have separate authority. No global Lean theorem or native port is inferred from this scoped row.',
    'Shared producer/consumer joins retain their actual dependence; they are not additional independent experiments.']
   for q in quals:
    if n in q['consumer_test_ordinals']:guards += [q['qualification'],'Remaining boundary: '+q['remaining_boundary']];ev+=q['evidence']
   original_guards=ref(p,i)
   parents=list(dict.fromkeys(pr['parents']+c.get('parents',c.get('parent_commitment_ids',[]))))
   sources=list(dict.fromkeys(pr['source_action_ordinals']+c.get('source_action_ordinals',c.get('source_ids',[]))))
   rows.append(dict(schema='Theory417RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=outline['titles'][str(n)],campaign='Theory417',lane=lane,integration_lane=lane,**fields,
    actual_receiver=c['actual_receiver'],inherited_receiver_description=c['actual_receiver'],guards=guards,original_candidate_next_exact_test=c['next_exact_test'],original_candidate_remaining_operand=c['remaining_operand'],
    parents=parents,test_ordinals=[n],source_action_ordinals=sources,consumes_record_ids=[pr['id']],evidence=list({x['path']:x for x in ev}.values()),original_candidate=original_guards,full_original_record_refs=[original_guards],full_original_guards_ref=original_guards,
    opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(prevpath,pi),
    authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',
    root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,
    no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,
    independent_review_depth='The named independent family review states its actual reconstruction depth. Shared consumer joins are not independent reproofs.',callable_services=[],
    callable_service_admission='Separate exact current runtime/root/public registry admission required; no executable authority inferred from this written row.',
    continuity_association_boundary='Completed local producers become inputs. Original compound predicates persist except under separately reviewed literal closure.'))
 rows.sort(key=lambda r:r['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
 path=H+f'selected-records-input-v{rev}.json'
 put(path,dict(schema='Theory417RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(pp)],publication_outline=pin(H+'publication-outline-v2.json'),fresh_reviews=[check(p)for p in reviews.values()],literal_current_wording_updates=edits))
 return pin(path)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--revision',type=int,default=1);a=p.parse_args();assert a.revision>0;print(json.dumps(build(a.revision),indent=2))
