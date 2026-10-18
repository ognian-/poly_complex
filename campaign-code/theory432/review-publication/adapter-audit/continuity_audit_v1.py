"""Independent count/prefix/provenance reconstruction; no assembly or math replay."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import gzip
import json

ROOT=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
D='campaign-code/theory432/'
P=D+'publication-engineering/'
observed={}
cache={}

def need(ok,why):
    if not ok: raise ValueError(why)

def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())

def read(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p;key=str(p.relative_to(ROOT))
    if key not in cache:
        b=p.read_bytes();observed[key]=dict(path=key,bytes=len(b),sha256=sha256(b).hexdigest())
        cache[key]=json.loads(gzip.decompress(b) if key.endswith('.gz') else b)
    return cache[key]

def checked(p):
    d=read(p['path']);normalized=dict(p,path=str(Path(p['path']).relative_to(ROOT)) if Path(p['path']).is_absolute() else p['path'])
    need(observed[normalized['path']]==normalized,'Changed pin '+p['path']);return d

def resolve(r):
    d=checked(r['manifest'])
    for k in r['json_pointer'].split('/')[1:]:
        k=k.replace('~1','/').replace('~0','~');d=d[int(k)] if isinstance(d,list) else d[k]
    return d

def ref_matches(r,p,pointer):
    return r.get('manifest')==p and r.get('json_pointer')==pointer and r.get('full_record_preserved') is True

scope=read(D+'opening-engineering/scope-v1.json')
opening=scope['complete_current_inputs']
admission=read(D+'root/normalization-admission-v1.json')
candidate=read(P+'candidate-inputs-v1.json')
assembly=read(P+'assembled-v1/assembly-report.json')
need(assembly['input_manifest']==pin(P+'candidate-inputs-v1.json'),'Assembly exact candidate input')
need(checked(candidate['opening_scope'])==scope,'Canonical opening')
need(checked(candidate['exact_root_normalization_admission'])==admission,'Root normalization identity')
need(admission['root_adjudicated'] is True and admission['adjudicated_by']=='root','Root admission')
selection=checked(candidate['root_selection']);records=selection['records'];byid={r['id']:r for r in records}
need(len(byid)==len(records)==37 and list(byid)==admission['record_ids'],'Exact selected37 identities/order')
for r in records:
    family=admission['record_families'][r['id']]
    need((r['canonical_family_id'],r['family_kind'])==(family['id'],family['kind']),'Root family map differs')
    need(r['root_adjudicated'] is True and r['automatic_promotions']==0 and r['full_parent_closed'] is False,'Record boundary')
families={(r['canonical_family_id'],r['family_kind']) for r in records}
need(len(families)==32 and Counter(k for _,k in families)=={'mathematical':31,'software':1},'Family counts')
completed=checked(candidate['current_completed_scoped_operands'])['rows']
oldcompleted=checked(scope['completed_scoped_operand_metadata'])['rows']
need(len(oldcompleted)==223 and len(completed)==260 and completed[:223]==oldcompleted,'Exact completed prefix')
need([r['operand'] for r in completed[223:]]==list(byid),'Completed new rows identity')
quals=checked(candidate['current_reviewed_record_qualifications'])['qualifications']
oldqual=checked(opening['current_qualifications'])['qualifications']
need(len(oldqual)==1027 and len(quals)==1064,'Qualification counts')
for i,(old,new) in enumerate(zip(oldqual,quals)):
    need(old['record_id']==new['record_id'],'Qualification prefix identity')
    need(set(old.get('current_guards',[]))<=set(new.get('current_guards',[])),'Inherited current guard lost')
    need(old.get('historical_guards')==new.get('historical_guards'),'Historical guards altered')
    need(ref_matches(new['prior_exact_qualification'],opening['current_qualifications'],'/qualifications/'+str(i)),'Exact qualification history reference')
need([q['record_id'] for q in quals[1027:]]==list(byid),'Qualification new rows identity')
source_rows=checked(candidate['extras']['source'][0])['rows']
identity=checked(candidate['root_source_identity_adjudication']);source_admission=checked(identity['normalization_admission'])
need(source_admission['root_adjudicated'] is True and source_admission['adjudicated_by']=='root','Source root admission')
need(len(source_rows)==26 and Counter(r['new_execution'] for r in source_rows)=={True:21,False:5},'Explicit source booleans')
need({r['application_id'] for r in source_rows}==set(source_admission['application_records'])==set(source_admission['application_execution']),'Source application identity')
for r in source_rows:
    key=r['application_id'];ids=source_admission['application_records'][key]
    need(r['record_ids']==ids and type(r['new_execution']) is bool and r['new_execution']==source_admission['application_execution'][key],'Exact source association/credit')
    need(r['consumer_test_ordinals']==sorted({n for ident in ids for n in byid[ident]['consumer_test_ordinals']}),'Source consumer reconstruction')
    need(r['canonical_receiver_families']==sorted({byid[ident]['canonical_family_id'] for ident in ids}),'Source family reconstruction')
    need(all(r[k]==0 for k in ['per_consumer_execution_credit','new_paper_body_credit_from_this_transport','reading_admin_peer_credit','automatic_promotions']),'Transport source credit boundary')
    resolve(r['exact_source_application'])
newqdoc=checked(candidate['extras']['discovery'][0]);newqs=newqdoc['questions'];question_admission=checked(newqdoc['question_normalization_admission'])
need(len(newqs)==len({q['id'] for q in newqs})==47,'47 new questions')
need(question_admission['root_adjudicated'] is True and question_admission['adjudicated_by']=='root','Question admission')
expected_originals=[]
for p in newqdoc['exact_question_inputs']:
    body=checked(p);key='questions' if 'questions' in body else 'rows'
    expected_originals.extend((p,'/'+key+'/'+str(i),q) for i,q in enumerate(body[key]))
need(len(expected_originals)==47,'Exact five-lane question union')
for q,(p,pointer,original) in zip(newqs,expected_originals):
    need(q['id']==original['id'] and ref_matches(q['exact_original_question'],p,pointer),'Question original provenance')
    overrides=question_admission['new_question_overrides'].get(q['id'],{})
    for k,v in overrides.items(): need(q[k]==v,'Exact root question override')
    need(q['question_closed'] is False and q['full_parent_closed'] is False,'New question closure')
cm=next(q for q in newqs if q['id']=='t432-geometry-question-CM15-graph-to-primitive-target')
need(cm['exact_original_question']['json_pointer']=='/rows/12' and cm['consumer_test_ordinals']==[17,68],'CM15 original row/consumers')
need('root-admitted' in cm['question'] and 'graph' in cm['question'] and 'index2' in cm['question'],'CM15 completed graph retained')
need('degree15' in cm['missing_registered_producer'] and 'root-admitted' in cm['missing_registered_producer'],'CM15 missing-producer completion qualification')
discoveries=checked(assembly['outputs']['complete-discovery-handoff']);qs=discoveries['questions']
oldqs=checked(opening['new_discovery_handoff'])['questions']
need(len(oldqs)==1532 and len(qs)==1579 and len({q['id'] for q in qs})==1579,'Discovery identities/count')
for i,(old,new) in enumerate(zip(oldqs,qs)):
    need(old['id']==new['id'] and old['tests']==new['tests'] and old['question_closed']==new['question_closed'],'Inherited question identity/consumer/state')
    need(ref_matches(new['historical_discovery'],opening['new_discovery_handoff'],'/questions/'+str(i)),'Inherited question exact reference')
    need(new.get('full_parent_closed') is False,'Question parent closure')
need([q['id'] for q in qs[1532:]]==[q['id'] for q in newqs],'47 appended questions')
for i,(q,original) in enumerate(zip(qs[1532:],newqs)):
    need(q['tests']==original['consumer_test_ordinals'] and ref_matches(q['exact_discovery_question'],candidate['extras']['discovery'][0],'/questions/'+str(i)),'New question consumer/provenance preservation')
closed=[q for q in qs if q['question_closed']]
question_counts=dict(total=len(qs),pending=len(qs)-len(closed),completed=len(closed),consumers=sum(len(q['tests']) for q in qs),completed_consumers=sum(len(q['tests']) for q in closed))
question_counts['pending_consumers']=question_counts['consumers']-question_counts['completed_consumers']
need(question_counts==dict(total=1579,pending=1576,completed=3,consumers=9757,completed_consumers=8,pending_consumers=9749),'Reconstructed discovery lifecycle')
sources=checked(assembly['outputs']['source-followups']);oldsource=checked(opening['source_followups'])
need(sources['source_actions']==oldsource['source_actions'] and len(sources['source_actions'])==46,'Literal source prefix')
need(sources['additional_source_followups'][:213]==oldsource['additional_source_followups'] and len(sources['additional_source_followups'])==218,'Supplemental source prefix')
sp=checked(assembly['outputs']['source-consumer-probes'])['rows'];oldsp=checked(opening['source_consumer_probes'])['rows']
source_pairs={(r['source_kind'],r['source_id'],r['consumer_test_ordinal']) for r in sp}
old_pairs={(r['source_kind'],r['source_id'],r['consumer_test_ordinal']) for r in oldsp}
need(len(sp)==len(source_pairs)==2183 and len(old_pairs)==2142 and old_pairs<=source_pairs,'Source consumer prefix universe')
need(len({(k,s) for k,s,_ in source_pairs})==264,'Source identity universe')
portfolio=checked(assembly['outputs']['successor-test-portfolio'])['test_occurrences'];oldportfolio=checked(scope['current_execution_test_portfolio'])['test_occurrences']
need(len(portfolio)==len(oldportfolio)==89 and [t['ordinal'] for t in portfolio]==list(range(1,90)),'89 test identities')
for i,t in enumerate(portfolio): need(ref_matches(t['exact_inherited_test'],scope['current_execution_test_portfolio'],'/test_occurrences/'+str(i)),'Exact inherited test reference')
bindings=checked(assembly['outputs']['complete-binding-supplement'])['rows'];coverage=checked(assembly['outputs']['complete-receiver-coverage'])['rows'];oldbindings=checked(opening['complete_binding_handoff'])['rows']
need(len(bindings)==len(oldbindings)==len(coverage)==2272 and bindings==coverage,'2272 coverage/binding agreement')
for i,(old,new) in enumerate(zip(oldbindings,bindings)):
    for k in ['binding_index','commitment_id','facet_id','all_context_indices','exact_original_completion','exact_original_question','facet_closed','full_parent_closed','successor_pending']:
        need(old[k]==new[k],'Original binding field changed: '+k)
    need(ref_matches(new['historical_binding'],opening['complete_binding_handoff'],'/rows/'+str(i)),'Exact previous binding reference')
need({b['commitment_id'] for b in bindings}==set(scope['carried_commitment_ids']) and len(scope['carried_commitment_ids'])==63,'63 parent preservation')
need(all(b['successor_pending'] is True and b['full_parent_closed'] is False for b in bindings),'Bindings remain pending')
for key in ['complete-binding-supplement','complete-discovery-handoff','complete-receiver-coverage','source-followups','source-consumer-probes','successor-test-portfolio']:
    out=checked(assembly['outputs'][key]);need(out['root_adjudicated'] is False and out['root_adoption_required'] is True and out['automatic_promotions']==0,'Assembly advisory boundary')
for p in observed.values(): need(pin(p['path'])==p,'Audit input changed while reading')
result=dict(schema='Theory432IndependentContinuityEngineeringAudit-v1',status='PASS-NO-BLOCKER-FOUND',
            method='Independent exact data reconstruction of identities, prefixes, guards, explicit admissions, reference pointers and cardinalities; assembler and mathematical checkers not rerun.',
            inputs=list(observed.values()),checks=dict(records=37,families=32,mathematical_families=31,software_families=1,
            exact_completed_prefix=223,completed_total=260,inherited_guard_sets_preserved=1027,qualifications_total=1064,
            explicit_source_mappings=26,execution_true=21,execution_false=5,new_question_provenance=47,
            corrected_cm15_original_pointer='/rows/12',corrected_cm15_consumers=[17,68],completed_cm15_graph_retained=True,
            discoveries=question_counts,source_identities=264,source_consumers=2183,literal_source_prefix=46,supplemental_source_prefix=213,
            supplemental_sources_total=218,tests=89,pending_bindings=2272,pending_parents=63),
            limitations=['Engineering transport review does not reprove any mathematics or independently award source execution credit.',
                         'Exact original references preserve the evidence; this audit does not interpret every inherited mathematical predicate.',
                         'Continuity outputs remain advisory until root adoption.'],
            additional_active_effort_minutes=8,previous_adapter_active_effort_minutes=11,protected_paper_execution_credit=0,
            whole_assembly_replays=0,mathematical_test_replays=0,canonical_mutations=0,automatic_promotions=0,implementation=pin(__file__))
out=OWN/'continuity-audit-v1.json';raw=(json.dumps(result,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
need(not out.exists() or out.read_bytes()==raw,'Immutable audit conflict')
if not out.exists():out.write_bytes(raw)
print(json.dumps(pin(out),sort_keys=True))
