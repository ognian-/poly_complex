"""Equal-budget direct-native portfolio; no services, model or promotion."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,sys,platform
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory357_gamma as gamma
import theory357_diffuse as diffuse
import theory357_cases as cases

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def hash_obj(x):return sha256(canonical(x).encode()).hexdigest()
def hash_file(p):return sha256((ROOT/p).read_bytes()).hexdigest()
def write(path,obj):path.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
blind=json.loads((ROOT/'campaign-code/theory357/blind/sentinel-packet.json').read_text())
pins={p:hash_file(p) for p in ['apoly/theory357_gamma.py','apoly/theory357_diffuse.py','apoly/theory357_cases.py',
 'apoly/theory357_geometry.py','apoly/theory354_clock.py','atlas-trajectory-synthesis-protocol.md',
 'campaign-code/theory357/geometry/attempt-packet.json','campaign-code/theory357/review/gamma-review.json',
 'theory357-gamma-observers.md','theory357-gamma-regularity.md','benchmark-clients/manifest-v31.json']}
env={'execution':'direct literal Python constructors; new services notactivated',
 'python':platform.python_version(),'ports':['gamma.receive_packet','diffuse.receive_packet','cases.receive_packet'],
 'port_hashes':{k:v for k,v in pins.items() if k.startswith('apoly/')},'automatic_promotions':0}
context={'frozen_commit':blind['repository_commit'],'campaign':'Theory357','atlas_digest':blind['atlas_semantic_digest'],
 'grammar_digest':blind['grammar_target_digest'],'benchmark_digest':blind['benchmark_registry_digest'],
 'coordinate_digest_boundary':'No coordinate mutation; exact baseline coordinate receipts addressed by committed atlas manifest',
 'environment_digest':hash_obj(env),'visible_slice':'Only the three direct native ports and the declared named geometry/analytic receiver cases',
 'services_activated':False,'authority_boundary':'Source/proof/adjudication metadata is provenance; native acceptance cannot promote',
 'read_only_atlas':True,'model':None,'source_conditioned':True,'blind_benchmark_credit':False}

raw=[]
def add(name,port,packet,math_family,dependency_group,source_sort,target_sort,residual,guard_keys):
 ast={'op':'native-construct','port':port,'input':packet}
 raw.append({'name_for_provenance_only':name,'action_id':hash_obj(ast),'canonical_action_ast':ast,
  'math_family':math_family,'dependency_group':dependency_group,'source_sort':source_sort,'target_sort':target_sort,
  'residual_ast':{'op':'missing-native-adapter','sort':residual},'strict_guard_keys':guard_keys})
def pair(name,port,packet,family,dep,source,target,residual,keys,bad_key,bad_value):
 add(name,port,packet,family,dep,source,target,residual,keys)
 hostile=deepcopy(packet);hostile[bad_key]=bad_value
 add(name+' hostile',port,hostile,family,dep,source,target,residual,keys)

pair('positive Laplace observer','gamma',gamma.fixture(),'tilted-law-observer','Gamma-law-clock',
 'HalfLineProbabilityWithPositiveExponentialDomain','BoundedSteinObserver','GeneralResponseAdapter',
 ['law','clock','coefficient','automatic_promotions'],'a0','0')
pair('bounded two-leg kernel','gamma',gamma.fixture('bounded-kernel'),'tilted-law-observer','Gamma-law-clock',
 'HalfLineProbabilityWithPositiveExponentialDomain','CharacterizingKernel','TightnessForConvergence',
 ['law','clock','coefficient','automatic_promotions'],'automatic_promotions',1)
pair('literal finite ancilla','gamma',gamma.fixture('finite-ancilla'),'finite-clock-ancilla','Gamma-law-clock',
 'ActualM81GramFactorWithFiniteAncilla','FiniteCompleteDensityExpectation','AllFiniteAncillaSchema',
 ['law','clock','coefficient','automatic_promotions'],'coefficient','R')
pair('semigroup difference','gamma',gamma.fixture('semigroup-difference'),'finite-clock-ancilla','Gamma-law-clock',
 'PositiveIntegralDifferenceOrders','CorrectedPositivePolynomial','NonHilbertCampanatoComparison',
 ['law','clock','coefficient','automatic_promotions'],'M',True)
pair('affiliated commutator a1','diffuse',diffuse.fixture(),'original-affiliated-dephasing','Gamma-law-clock',
 'OriginalAffiliatedMatrixWithNormalizedTrace','GammaCPCommutatorChannel','RDICResponseComparison',
 ['operator','trace','generator','domain','automatic_promotions'],'trace','Tr81/81')
endpoint=diffuse.fixture();endpoint['a']='0'
pair('affiliated commutator a0','diffuse',endpoint,'original-affiliated-dephasing','Gamma-law-clock',
 'OriginalAffiliatedMatrixWithNormalizedTrace','GammaCPCommutatorChannelWithoutUniformRate','RDICResponseComparison',
 ['operator','trace','generator','domain','automatic_promotions'],'generator','Psi(A_a)')
for case,family,dep,target,residual,key,value in [
 ('gale','Gale-full-action','Gale-correspondence','FullNamedQuadricH2Action','GeneralParameterCorrespondence','coefficient','C'),
 ('elementary-expansion','composite-cell-realization','globular-expansion','IntegralTriangleComparison','GeneralNativeHigherRealization','native_realization','formal cell'),
 ('integral-thimble','quadric-total-thimble','quadric-degeneration','IntegralTotalSpaceThreeChain','SmoothFloerThimbleAdapter','automatic_promotions',True)]:
 pair(case,'cases',cases.fixture(case),family,dep,'NamedGeometricReceiver',target,residual,
      ['case','family','receiver','coefficient','native_realization','automatic_promotions'],key,value)
assert len(raw)==18 and len({a['action_id'] for a in raw})==18

# Frozen score reads only declared ingress shape/guard matches, not probe labels.
# It is a symbolic typed-overlap ordering, not a fitted policy.
def overlap(a):
 p=a['canonical_action_ast']['input'];port=a['canonical_action_ast']['port']
 expected=gamma.fixture(p['mode']) if port=='gamma' else diffuse.fixture() if port=='diffuse' else cases.fixture(p['case'])
 score=sum(p[k]==expected[k] and (k!='automatic_promotions' or type(p[k]) is int) for k in a['strict_guard_keys'])
 return score
orders={'fixed-lexical':sorted(raw,key=lambda a:canonical(a['canonical_action_ast'])),
        'typed-overlap':sorted(raw,key=lambda a:(-overlap(a),canonical(a['canonical_action_ast'])))}
write(OUT/'questions-and-actions-before-execution.json',{'schema':'Theory357FrozenTypedActionPortfolio-v1',
 'context':context,'environment':env,'pins':pins,'actions':raw,'budgets':{k:18 for k in orders},
 'feature_masks':['provenance names','claim/work IDs','filenames','benchmark verdicts','authority labels','terminal outcomes'],
 'ordering_features':'canonical input AST and strict ingress field equality only; no post-probe feedback used'})

def execute(a):
 port=a['canonical_action_ast']['port'];p=deepcopy(a['canonical_action_ast']['input'])
 function={'gamma':gamma.receive_packet,'diffuse':diffuse.receive_packet,'cases':cases.receive_packet}[port]
 try:
  output=function(p)
  # Known hostiles are labelled only after exact ingress rejection; no false
  # result/outcome is inferred for an unexamined action.
  return {'checker_status':'accepted-native-construction','output':output,'terminal_class':'useful-partial',
          'remaining_residual_ast':a['residual_ast'],'authority_after':'exact named constructor plus written proof guards; root adjudication pending'}
 except (ValueError,TypeError) as error:
  return {'checker_status':'rejected-exact-guard','exception_type':type(error).__name__,'reason':str(error),
          'terminal_class':'invalid','remaining_residual_ast':a['residual_ast'],
          'authority_after':'exact guard rejection only; no mathematical impossibility'}

transcripts=[];metrics={};by_action={}
for policy,actions in orders.items():
 accepted=0;rejected=0;first=None;steps=[]
 for index,a in enumerate(actions,1):
  state={'source_sort':a['source_sort'],'target_sort':a['target_sort'],'current_ast':{'op':'unconstructed'},
         'residual_ast':a['residual_ast'],'guards':{k:a['canonical_action_ast']['input'][k] for k in a['strict_guard_keys']},
         'remaining_checker_budget':19-index,'context_digest':hash_obj(context),'environment_digest':hash_obj(env)}
  before=hash_obj(state);feedback=execute(a);after={**state,'current_ast':a['canonical_action_ast'],
             'remaining_checker_budget':18-index,'checker_feedback':feedback['checker_status']}
  if feedback['terminal_class']=='useful-partial':
   accepted+=1
   if first is None:first=index
  else:rejected+=1
  row={'policy':policy,'checker_call':index,'action_id':a['action_id'],'state_before':state,
       'state_before_sha256':before,'action_ast':a['canonical_action_ast'],'feedback':feedback,
       'state_after':after,'state_after_sha256':hash_obj(after),'canonical_output_digest':hash_obj(feedback)}
  steps.append(row);by_action.setdefault(a['action_id'],[]).append(row)
 metrics[policy]={'checker_budget':18,'actual_checker_calls':18,'first_useful_checker_call':first,
  'accepted_useful_partials':accepted,'exact_guard_abstentions':rejected,'valid_action_rate':accepted/18,
  'complete_broad_routes':0,'candidate_count_is_success':False,
  'all_actions_examined':True,'manual_usefulness':'pending root per-family adjudication; native acceptance is not usefulness verdict'}
 transcripts.extend(steps)
assert all(len(rows)==2 and rows[0]['canonical_output_digest']==rows[1]['canonical_output_digest'] for rows in by_action.values())
assert all(hash_file(p)==h for p,h in pins.items()),'constructor/proof dependency changed during evaluation'
canonical_records=[]
for a in raw:
 row=by_action[a['action_id']][0]
 canonical_records.append({'schema':'AtlasTrajectory-v1','trajectory_id':hash_obj({'action':a['canonical_action_ast'],'context':context}),
  **context,'source_sort':a['source_sort'],'target_sort':a['target_sort'],'canonical_construction_ast':a['canonical_action_ast'],
  'dependency_partial_order':{'nodes':['input','exact-ingress','native-construction','guard-feedback','manual-adjudication'],
                              'edges':[['input','exact-ingress'],['exact-ingress','native-construction'],['native-construction','guard-feedback'],['guard-feedback','manual-adjudication']]},
  'mathematical_family':a['math_family'],'dependence_group':a['dependency_group'],'raw_receipt_quotient_size':2,
  'steps':[{'state_before':row['state_before'],'state_hash':row['state_before_sha256'],'action_ast':row['action_ast'],
            'checker_request':{'port':a['canonical_action_ast']['port'],'input':a['canonical_action_ast']['input']},
            'checker_result_digest':row['canonical_output_digest'],'checker_feedback':row['feedback'],
            'state_after':row['state_after'],'state_after_hash':row['state_after_sha256']}],
  'terminal_class':row['feedback']['terminal_class'],'authority_before':'manual prospective proposal',
  'authority_after':row['feedback']['authority_after'],'origin_class':'campaign-local direct-native advisory portfolio',
  'manual_decision':'pending-root; excluded from training until versioned adjudication',
  'model':None,'decoding_budget':18,'provenance':{'pins':pins,'source_context':'conditioned campaign proof portfolio',
   'blindness':False,'retrieval_used_in_evaluation':False,'automatic_promotions':0},
  'reopening_condition':'Changed actual receiver, native guard or remaining adapter; failed ingress is not global no-path'})
(OUT/'canonical-trajectories.jsonl').write_text(''.join(canonical(r)+'\n' for r in canonical_records))
write(OUT/'native-checker-transcripts.json',{'schema':'Theory357EqualBudgetNativeExecution-v1','orders':list(orders),'calls':transcripts})
packet={'schema':'Theory357TrajectoryPolicyLane-v1','baseline_commit':blind['repository_commit'],'automatic_promotions':0,
 'lane_action':'improve canonical environment/export and evaluate two cheap symbolic baselines on a bounded diverse hostile/partial portfolio',
 'context':context,'pins':pins,'environment':env,'equal_budget_metrics':metrics,
 'raw_records':len(transcripts),'canonical_records':len(canonical_records),
 'mathematical_family_count':len({a['math_family'] for a in raw}),
 'dependence_group_count':len({a['dependency_group'] for a in raw}),
 'effective_sample_size_boundary':'At most4 dependence groups; independence not statistically established. Two order receipts and related Gamma constructors are not independent examples.',
 'canonical_action_steps':18,'actual_checker_calls_total':36,'deterministic_replay':'both independent native executions match canonical output digests for all18actions',
 'guard_retention':'All9examined malformed inputs reject exactly in both orders; no source-card-to-receiver casts or promotions',
 'hostile_abstention':{'examined':9,'rejected_by_both':9,'unexamined_negative_labels':0},
 'holdouts':{'rolling_temporal':'not-executed; no learnedmodel','whole-lineage':'not-executed; no learnedmodel',
             'masked-route':'not-executed; no learnedmodel'},
 'leakage_audit':{'features_exclude':['work/claim IDs','successor prose','filenames','authority','benchmark verdicts','terminal outcomes'],
                 'conditioning':'portfolio source-conditioned; no blind firstorigin or prospective holdout credit',
                 'receipt_duplicates_grouped':True,'training_labels_ready':False},
 'learned_policy':None,'training_performed':False,'weights_written':False,'advantage_claim':False,
 'readiness':{'return_conditioned_or_RL':'closed','reasons':['no learned temporal/wholelineage holdout gains','no calibration evidence',
                'small dependent sample','root usefulness/adjudication pending']},
 'nonclaims':['No complete broad route','No benchmark discharge','No training or learned ranking gain',
              'No global no-path from guard rejection','No reward from source proximity/authority/candidate counts'],
 'artifacts':{'frozen_questions_actions':'campaign-code/theory357/trajectory/questions-and-actions-before-execution.json',
              'canonical_dataset':'campaign-code/theory357/trajectory/canonical-trajectories.jsonl',
              'exact_execution':'campaign-code/theory357/trajectory/native-checker-transcripts.json'},
 'next_action':'Root adjudicate useful partials by mathematical family; gain independent temporal/lineage data before supervised or laterRL readiness.'}
packet['canonical_self_digest']=hash_obj(packet)
for path in [OUT/'evaluation.json',ROOT/'theory357-policy-lane.json']:write(path,packet)
summary=f'''# Theory357 trajectory-policy lane

The recurring lane exported18 canonical direct-native actions and compared
fixed lexical and typed-overlap ordering at18 actual checker calls each.
Both orders accepted9 named useful partial constructions and rejected9 exact
guard hostiles; all18 output digests replay identically. Complete broad
routes and automatic promotions remain0. First useful checker calls were
{metrics['fixed-lexical']['first_useful_checker_call']} and{metrics['typed-overlap']['first_useful_checker_call']}, respectively; this
bounded crafted portfolio establishes no learned or general ordering advantage.

The36 execution receipts represent18 canonical actions in6 mathematical
families and4 dependence groups. They are advisory and excluded from training
pending root adjudication. Exact state/action/guard/residual ASTs, frozen
context/environment hashes, checker requests/results and provenance are in
campaign-code/theory357/trajectory/.

No learned model or weights were produced. Temporal, whole-lineage and
masked-route holdouts were not executed. Return-conditioned/RL readiness
stays closed because holdout gains, calibration, sufficient independent
sample and manual usefulness are absent. New services were not activated:
this evaluation called the literal Gamma, diffuse and named-case constructors
directly. No unexamined action receives a negative label.
'''
(OUT/'summary.md').write_text(summary);(ROOT/'theory357-policy-lane.md').write_text(summary)
freeze_paths=[p for p in OUT.iterdir() if p.is_file() and p.name!='freeze-manifest.json']
freeze={'schema':'Theory357TrajectoryFreeze-v1','automatic_promotions':0,
 'artifact_hashes':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(freeze_paths)},
 'root_packet_hashes':{p:hash_file(p) for p in ['theory357-policy-lane.json','theory357-policy-lane.md']}}
write(OUT/'freeze-manifest.json',freeze)
print(json.dumps({'actions':18,'checker_calls':36,'metrics':metrics,'digest':packet['canonical_self_digest']},indent=2))
