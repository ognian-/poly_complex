"""Reference-only late pending append delta; stdlib/read-only inputs only.

No Source/backend/index imports, model/RL/weights, proof/checker execution or
current publication/watch/closure episodes. Earlier355+60 exports are immutable.
"""
from pathlib import Path
import collections
import copy
import gzip
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'campaign-code/theory368/postchange'
PREFIX='trajectory-late-'
VERIFIED={}


def raw(path): return (ROOT/path).read_bytes()
def digest(data): return hashlib.sha256(data).hexdigest()
def canonical(obj): return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def load(path): return json.loads(raw(path))
def pin(path):
    path=str(path); data=raw(path)
    value={'path':path,'bytes':len(data),'sha256':digest(data)}
    VERIFIED[path]=value
    return value

def verify(ref):
    value=pin(ref['path'])
    assert value['sha256']==ref['sha256'],('Changed frozen input',ref['path'])
    if 'bytes' in ref: assert value['bytes']==ref['bytes']
    return value

def references(obj):
    if isinstance(obj,dict):
        if isinstance(obj.get('path'),str) and re.fullmatch('[0-9a-f]{64}',str(obj.get('sha256',''))): yield obj
        for value in obj.values(): yield from references(value)
    elif isinstance(obj,list):
        for value in obj: yield from references(value)

def write(name,obj):
    path=OUT/(PREFIX+name)
    assert not path.exists(),('Append-only output exists',path)
    with path.open('xb') as stream: stream.write(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()+b'\n')
    return pin(path.relative_to(ROOT))

def reference(path,pointer,obj):
    return {'artifact':pin(path),'json_pointer':pointer,'canonical_record_sha256':digest(canonical(obj)),
            'full_record_preserved':True}


EXPECTED='campaign-code/theory368/postchange/trajectory-late-expected-v1.json'
expected=load(EXPECTED)
for key in ['protocol','root_descriptor','root_question_admission','previous_manifest',
            'immutable_base_dataset','immutable_supplement_dataset','source_packet','local_skeptic']:
    verify(expected[key])
manifest=load(expected['previous_manifest']['path'])
base_raw=raw(expected['immutable_base_dataset']['path'])
supp_raw=raw(expected['immutable_supplement_dataset']['path'])
base=json.loads(gzip.decompress(base_raw));supp=json.loads(gzip.decompress(supp_raw))
assert len(base['records'])==355 and len(supp['records'])==60
assert manifest['dataset']==expected['immutable_supplement_dataset'] and manifest['predecessor']==expected['immutable_base_dataset']
assert manifest['effective_training_sample_size']==0
DESC=expected['root_descriptor']['path'];ADMISSION=expected['root_question_admission']['path']
desc=load(DESC);admission=load(ADMISSION)
assert desc['counts']['questions']==admission['accepted_questions']==3
assert sum(len(q['parent_bindings']) for q in desc['questions'])==admission['accepted_parent_bindings']==16
assert admission['descriptor']==expected['root_descriptor'] and admission['source_packet']==desc['source_packet']==expected['source_packet']
assert admission['admission_kind']=='persistent-pending-questions-only' and admission['science48_inventory_unchanged'] is True
assert admission['actual_global_publication'] is False and admission['actual_complete_successor_freeze'] is False
for q in desc['questions']:
    assert q['status']=='pending' and q['authority_class']=='pending-research-question'
    assert q['semantic_executable'] is False and q['new_native_ports']==q['automatic_promotions']==0
    assert q['full_parent_closed'] is False and q['source_theorem_imported'] is False
    assert admission['accepted_lead_digests_utf8'][q['id']]==digest(canonical(q))
source=load(expected['source_packet']['path']);skeptic=load(expected['local_skeptic']['path'])
for obj in [desc,admission,source,skeptic]:
    for ref in references(obj): verify(ref)
versions=copy.deepcopy(base['version_pins'])
for ref in references(versions): verify(ref)
frozen_commit=base['records'][0]['frozen_commit']
shared_family='late-orthogonal-shared-proof:'+desc['questions'][0]['proof']['sha256']
assert all(q['proof']==desc['questions'][0]['proof'] and q['exact_receipt']==desc['questions'][0]['exact_receipt'] for q in desc['questions'])
cohorts=[
 {'cohort':'late-Nielsen-contact-Ricci-Gamma-algebraic-carrier','question_id':desc['questions'][0]['id'],
  'historical_family_labels':['normalized-contact-nilmanifold-fulltensor-heat'],
  'historical_references':[pin('campaign-code/theory368/postchange/contact-variety-followup-advisory-v4.json')],
  'scope':'Actual contact lattice/full pulled metric, Ricci/Gamma scalar receiver and algebraic carrier are dependent inputs. No primitive-degree/native81/Hodge/Floer equivalence follows.'},
 {'cohort':'late-ordinary-nonlinear-jets-actual-S-fold-EML','question_id':desc['questions'][1]['id'],
  'historical_family_labels':['normalized-contact-nilmanifold-fulltensor-heat','prefix-observation-information-boundary'],
  'historical_references':[pin('campaign-code/theory368/postchange/contact-variety-followup-advisory-v4.json'),
       pin('campaign-code/theory368/recurrent/final-preparation/prefix-observation-cross-paper-probe-v1.json')],
  'scope':'Ordinary nonlinear third jets share the actual ruled S and fold/EML obligations; jet weight, cochain degree and clock order remain distinct. No376 physical sensor or global quotient adapter inferred.'},
 {'cohort':'late-class3-completed-Heisenberg-Work2-retained-choice','question_id':desc['questions'][2]['id'],
  'historical_family_labels':['normalized-contact-nilmanifold-fulltensor-heat'],
  'historical_references':[pin('campaign-code/theory361/work2-frontier/advisory-proof.md'),
       pin('campaign-code/theory364/work2-fold/advisory-proof-v1.md')],
  'scope':'Completed Heisenberg/class3 augmentation debt stays dependent on old Work2 and retained-choice receivers. A finite nonsection witness does not prove source-wide/infinite-completion impossibility.'}]
cohort_by_question={c['question_id']:c for c in cohorts}
records=[]


def record(kind,ref,state,guards,before,after,terminal,cohort_ids,extra=None):
    action={'tag':'frozen-evidence-reference','reference':ref,'not_executable_mathematical_AST':True}
    item={'schema':'AtlasTrajectoryLateReference-v1','trajectory_id':'t368-late-ref-'+digest(canonical([kind,ref]))[:24],
      'campaign':368,'record_kind':kind,'origin_class':'late-conditioned-completed-parent-feedback',
      'frozen_commit':frozen_commit,'version_pins':copy.deepcopy(versions),
      'initial_state':state,'initial_state_sha256':digest(canonical(state)),
      'construction_AST':action,'actions':[action],
      'dependency_partial_order':{'nodes':['historical-receiver-input','late-source-packet','root-pending-admission','reference'],
          'edges':[['historical-receiver-input','late-source-packet'],['late-source-packet','root-pending-admission'],['root-pending-admission','reference']]},
      'retained_guards':copy.deepcopy(guards),'residual_AST':{'tag':'pending-actual-receiver-adapter-or-broader-parent-test',
          'remaining_debt':copy.deepcopy(state.get('remaining_debt')),'next_probe':copy.deepcopy(state.get('next_probe')),
          'full_parent_closed':False},
      'terminal_class':terminal,'authority_before':before,'authority_after':after,
      'provenance':{'reference':ref,'source_packet':expected['source_packet'],'independent_local_skeptic':expected['local_skeptic'],
          'root_pending_question_admission':expected['root_question_admission'],'source_chronology':desc['chronology'],
          'later_feedback_not_first_origin':True},
      'checker_requests':[],'checker_results':[],'mathematical_family':shared_family,
      'dependency_cohorts':cohort_ids,'companion_not_independent_example':True,
      'automatic_promotions':0,'training_example_eligible':False,'training_features_emitted':False,'training_labels_emitted':False,
      'blindness':'later conditioned feedback; not blind and not retrospective first origin',
      'model':None,'model_calls':0,'learned_inference':False,'native_constructor_calls':0,'Source_instances':0,
      'manual_decision':'Reference to exact root pending-question admission; exporter never adjudicates mathematics.',
      'actual_current_publication':False,'actual_current_watch':False,'actual_Source293_completion':False,
      'actual_closure':False,'benchmark_closed':False,'source_theorem_imported':False}
    if extra: item.update(extra)
    records.append(item)
    return item


for qi,q in enumerate(desc['questions']):
    cohort=cohort_by_question[q['id']]['cohort']
    record('late-pending-whole-question-reference',reference(DESC,'/questions/'+str(qi),q),
      {'source_target_interfaces':{'actual_receiver_question':q['question'],'receiver_domain':q['guards']['domain'],
         'receiver_coefficient':q['guards']['coefficient'],'native_receiver_adapter_supplied':False},
       'whole_question':copy.deepcopy(q),'remaining_debt':q['remaining_debt'],'next_probe':q['next_actual_probe'],
       'falsifier':q['falsifier'],'effectivity':q['guards']['effectivity'],'visible_slice':copy.deepcopy(versions)},
      q['guards'],'candidate-pending-research-question','root-admitted-pending-research-question','conditional',[cohort],
      {'question_id':q['id'],'local_input_authority':q['local_input_authority'],
       'bounded_input_claim_reference_only':q['bounded_local_result'],'not_new_scientific_capsule':True})
    for bi,binding in enumerate(q['parent_bindings']):
        record('late-parent-binding-context-reference',reference(DESC,'/questions/'+str(qi)+'/parent_bindings/'+str(bi),binding),
          {'source_target_interfaces':{'original_question':binding['original_question'],
             'original_completion_test':binding['original_completion_test'],'receiver_interpretation':binding['receiver_interpretation']},
           'whole_binding':copy.deepcopy(binding),'original_parent':copy.deepcopy(binding.get('original_parent')),
           'remaining_debt':q['remaining_debt'],'next_probe':binding['next_probe'],'falsifier':q['falsifier'],
           'effectivity':binding['guards']['effectivity'],'visible_slice':copy.deepcopy(versions)},
          binding['guards'],'pending-parent-research-commitment','pending-parent-research-commitment','not-explored',[cohort],
          {'question_id':q['id'],'commitment_id':binding['commitment_id'],'full_parent_closed':False,
           'actual_successor_execution':False})

all_cohorts=[c['cohort'] for c in cohorts]
record('late-source-packet-reference',reference(expected['source_packet']['path'],'',source),
 {'source_target_interfaces':'Pinned selected source-scoped recipes and bounded receiver probes only',
  'effectivity':'Source hypotheses and missing receiver adapters retained; whole papers/source-wide constructions not verified.',
  'remaining_debt':'Actual current publication/watches, complete parent adapters and final closure remain pending.',
  'chronology':source['chronology'],'visible_slice':copy.deepcopy(versions)},
 [q['guards'] for q in desc['questions']],'bounded-advisory-source-packet','bounded-advisory-source-packet','useful-partial',all_cohorts)
record('late-independent-local-skeptic-reference',reference(expected['local_skeptic']['path'],'',skeptic),
 {'source_target_interfaces':'Independent actual marked contact/Nielsen local geometry reconstruction only',
  'effectivity':desc['questions'][0]['guards']['effectivity'],'remaining_debt':desc['questions'][0]['remaining_debt'],
  'falsifier':desc['questions'][0]['falsifier'],'visible_slice':copy.deepcopy(versions)},
 desc['questions'][0]['guards'],'independent-local-advisory-review','independent-local-advisory-review','useful-partial',[all_cohorts[0]])
record('late-root-pending-admission-reference',reference(ADMISSION,'',admission),
 {'source_target_interfaces':'Root admission of exactly3 pending questions/16 original parent contexts',
  'effectivity':'Pending questions only; science48/guards/native declarations unchanged.',
  'remaining_debt':'Actual append-only atlas/search publication, watches, successor integration and closure remain pending.',
  'visible_slice':copy.deepcopy(versions)},[q['guards'] for q in desc['questions']],
 'candidate-pending-research-questions','root-admitted-pending-research-questions','conditional',all_cohorts)

assert len(records)==22
assert collections.Counter(r['record_kind'] for r in records)=={
 'late-pending-whole-question-reference':3,'late-parent-binding-context-reference':16,
 'late-source-packet-reference':1,'late-independent-local-skeptic-reference':1,'late-root-pending-admission-reference':1}
old_ids={r['trajectory_id'] for r in base['records']+supp['records']}
assert len({r['trajectory_id'] for r in records})==22 and not old_ids & {r['trajectory_id'] for r in records}
required=load('campaign-code/theory368/postchange/trajectory-supplement-schema-v1.json')['required_fields']
for record_ in records:
    assert all(key in record_ for key in required)
    assert record_['initial_state_sha256']==digest(canonical(record_['initial_state']))
    assert record_['training_example_eligible'] is False and record_['automatic_promotions']==0
schema=write('schema-v1.json',{'schema':'AtlasTrajectoryLateReferenceSchema-v1','required_fields':required,
 'training_example_eligible':{'const':False},'automatic_promotions':{'const':0},
 'reference_boundary':'Frozen whole-record/pointer reference actions only; no executable mathematical construction AST.',
 'canonicalization':['UTF8 canonical JSON','content-pinned exact JSON pointers','shared proof/receipt and whole dependency cohort companions grouped'],
 'alpha_and_coherence_quotient':'Not claimed for absent executable ASTs','unknown_not_negative':True})
dataset={'schema':'Theory368LateReferenceTrajectoryDelta-v1','schema_reference':schema,
 'previous_manifest':expected['previous_manifest'],'predecessors':[expected['immutable_base_dataset'],expected['immutable_supplement_dataset']],
 'predecessor_records':415,'logical_append_union_records':437,'old_records_rewritten':0,
 'frozen_commit':frozen_commit,'version_pins':versions,'records':records,'dependency_cohorts':cohorts,
 'effective_training_sample_size':0,'automatic_promotions':0,'readiness_gate':False,
 'current_Source293_publication_watch_closure_episodes_pending':True,'expected_goals':pin(EXPECTED),
 'exporter':pin(Path(__file__).relative_to(ROOT))}
encoded=canonical(dataset);path=OUT/(PREFIX+'canonical-v1.json.gz')
assert not path.exists()
with path.open('xb') as stream: stream.write(gzip.compress(encoded,mtime=0))
dataset_pin=pin(path.relative_to(ROOT))
card=write('model-card-v1.json',{'schema':'Theory368LateReferenceModelCard-v1','status':'reference-only-no-training',
 'dataset':dataset_pin,'raw_reference_records':22,'canonical_reference_records':22,'predecessor_records':415,
 'logical_append_union_reference_records':437,'question_references':3,'parent_binding_context_references':16,
 'shared_proof_reference_families':1,'declared_receiver_dependency_cohorts':3,'dependency_cohorts':cohorts,
 'independent_statistical_families_claimed':0,'effective_training_sample_size':0,
 'reference_action_steps':22,'native_action_steps':0,'companion_quotient_boundary':'All3 questions share a proof/exact-receipt packet and historical dependencies;22 files/contexts are never independent training examples.',
 'dependency_connected_holdout_policy':'Keep all shared-proof/source-packet/root-admission companions and overlapping contact/Work2/S/fold/EML historical cohorts together.',
 'holdouts':{'temporal':{'scored':False,'policy':'Late completed-parent feedback remains evaluation-only and later; never relabeled first-origin.'},
  'whole_lineage':{'scored':False,'policy':'Whole connected dependency blocks, not arbitrary per-receipt split.'},
  'masked_route':{'scored':False,'reason':'No native trajectories or learned route-recovery suite.'}},
 'hostile_abstention':{'new_policy_trials':0,'new_mathematical_gate_trials':0,'existing_falsifiers_reference_only':True},
 'equal_checker_budget':{'new_symbolic_trials':0,'new_learned_trials':0,'learned_gain_claimed':False},
 'leakage_audit':{'training_features_emitted':False,'training_labels_emitted':False,'unknown_not_negative':True,
  'later_feedback_not_first_origin':True,'old355_and_supp60_immutable':True,
  'excluded_features':['claim/work IDs','global addresses','filenames','successor prose','benchmark verdicts'],
  'scope':'Reference provenance discipline only; not a learned-data generalization certificate.'},
 'model':None,'model_calls':0,'learned_inference':False,'RL':False,'return_conditioning':False,'weights':None,
 'readiness_gate':False,'readiness_reasons':['ESS0','No executable native state/action trajectories','No policy or equal-budget holdout gain','Actual current publication/watch/closure receipts absent'],
 'sourcewide_or_original81_or_benchmark_promotions':0,'Source_instances':0,'native_constructor_calls':0,
 'model_or_large_artifact_writes':0,'automatic_promotions':0})
assert raw(expected['immutable_base_dataset']['path'])==base_raw and raw(expected['immutable_supplement_dataset']['path'])==supp_raw
evaluation=write('evaluation-receipt-v1.json',{'schema':'Theory368LateReferenceEvaluation-v1','status':'PASS-reference-integrity-only',
 'dataset':dataset_pin,'schema_reference':schema,'state_hashes_verified':22,'unique_new_ids':22,
 'whole_question_contexts':3,'parent_binding_contexts':16,'guards_and_effectivity_preserved':True,
 'old_dataset_byte_pins_unchanged':[expected['immutable_base_dataset'],expected['immutable_supplement_dataset']],
 'training_features_or_labels_emitted':False,'effective_training_sample_size':0,'readiness_gate':False,
 'policy_evaluations':0,'mathematical_checkers_rerun':0,'native_constructor_calls':0,'Source_instances':0,
 'actual_Source293_completion_episodes':0,'actual_current_watch_episodes':0,'actual_publication_episodes':0,'actual_closure_episodes':0,
 'actual_full_Source_receipts_supplied':False,'later_feedback_not_first_origin':True,'automatic_promotions':0})
result=write('manifest-v1.json',{'schema':'Theory368LateTrajectoryManifest-v1','status':'bounded-advisory-reference-export-complete',
 'dataset':dataset_pin,'schema_reference':schema,'model_card':card,'evaluation_receipt':evaluation,
 'expected_goals':pin(EXPECTED),'exporter':pin(Path(__file__).relative_to(ROOT)),
 'previous_manifest':expected['previous_manifest'],'predecessor_datasets':[expected['immutable_base_dataset'],expected['immutable_supplement_dataset']],
 'base355_and_supplement60_preserved_exactly':True,'reference_records':22,'logical_append_union_records':437,
 'root_descriptor':expected['root_descriptor'],'root_question_admission':expected['root_question_admission'],
 'source_packet':expected['source_packet'],'independent_local_skeptic':expected['local_skeptic'],
 'verified_inputs':list(VERIFIED.values()),'dependency_cohorts':cohorts,'effective_training_sample_size':0,'readiness_gate':False,
 'new_sourcewide_original81_or_benchmark_claims':0,'new_native_ports':0,'model_calls':0,
 'actual_Source293_current_watch_publication_closure_episodes':0,'actual_successor_freeze':False,
 'root_review_required':True,'root_sole_publication_boundary':True,'automatic_promotions':0,
 'writes_limited_to_existing_postchange_child':True})
print(json.dumps({'status':'PASS-reference-integrity-only','manifest':result,'new_reference_records':22,
 'logical_append_union_records':437,'effective_training_sample_size':0,'Source_instances':0,
 'mathematical_checkers_rerun':0,'automatic_promotions':0},sort_keys=True))
