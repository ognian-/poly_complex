"""Normalize advisory packets for explicit root review; never infer admission.

All output stays in owned staging. With --admission, root must provide an exact
decision naming every draft record, the final mathematical admission and reviews.
No mathematical statement is promoted by the existence of a checker or source.
"""
from common_v1 import *
from input_contract_v1 import FILES
import argparse

GEOMETRY_RECEIVERS={
 'conductor-resolution':'Actual A=Q[r,v,u,s], B=Q[r,t], v=t^m,u=rt,s=t^(m+1); local conductor self-Ext for m2,3 and changed m4,5,6.',
 'theta':'Actual normalized (1,9) theta line bundle on G times F, degree72 phi and explicit degree81 isogeny cover h(x,y)=(9x,y-phi(x)).',
 'filtered-crystal':'Actual AS3 rank6 to selected A5 rank4 and J7 rank6 crystalline maps, at coefficients c and c+3 and the specified 120-digit lifts.',
 'moment':'Actual six-generator moment L-infinity receiver over Q(g), operations through arity8.',
 'moment-homotopy':'The same actual moment receiver with cyclic binary beta(E0,F1)=1 and explicit chain homotopy for its binary defect.',
 'cubic':'Actual seven-parameter cubic boundary, row-saturated generic ideal and projective special fiber over the specified DVR.',
 'mixed':'Actual mixed slice with disjoint blocks8..15 and72..79, 1184 generators and18944 degree6 multiples.',
 'support':'Actual catalogue K3 V^2=t*z*(t^2-z^2)*(t^2-4*z^2)-u^6, NS18 and its already existing132 irreducible degree2 supports.',
 'cm19':'New donor z^19=x(1+x)/(1-x), involution(x,z)->(-1/x,1/z) and its actual genus9 degree2 quotient.',
 'cm15':'Specified CM15 Picard bundle and its declared tautological lambda/tensor/Fourier/Pontryagin operation language.',
 'cm11':'Actual CM11 non-Steinberg symbol candidates with their explicit valuation and tame-symbol data.',
 'conic':'Original catalogue conics49/65 on the actual K3, with chosen root t=-i*sqrt(2), exact separate coefficient fields and complex places.',
 'prym':'Actual saturated rank8 C49 geometric lattice S inside integral98, its rank6 restricted-pairing radical and existing root period observer.'}
EXTRA_CONSUMERS={
 't427-analytic-physical':[6,36,63], 't427-analytic-bits':[40,44,63],
 't427-analytic-gamma':[44], 't427-analytic-pd':[42,43,48],
 't427-geometry-filtered-crystal':[42,48],
 't427-geometry-support':[88], 't427-geometry-conic':[88]}
EMPTY_GUARD_FAMILIES={
 'full-cable-and-entropy':['t427-integral-cable','t427-analytic-entropy','t427-analytic-af'],
 'local-selfExt-and-global':['t427-geometry-conductor-resolution'],
 'theta-cover-vs-descent':['t427-geometry-theta'],
 'literal-Hodge-map-failures':['t427-geometry-filtered-crystal'],
 'historical-support-receiver':['t427-geometry-support'],
 'conic-and-flatness':['t427-geometry-conic','t427-geometry-cubic'],
 'CM-and-categorical':['t427-geometry-cm19','t427-geometry-cm15','t427-geometry-cm11','t427-geometry-moment','t427-geometry-moment-homotopy'],
 'integral-history-originals':['t427-integral-unit','t427-integral-work2','t427-integral-q8','t427-integral-postnikov','t427-integral-thin']}

def norm(x):
 if type(x)is dict:return {k:(str(Path(v).relative_to(ROOT))if k=='path'and type(v)is str and v.startswith(str(ROOT)+'/')else norm(v))for k,v in x.items()}
 if type(x)is list:return[norm(v)for v in x]
 return x
def unique(rows):return list({canonical(r):r for r in rows}.values())
def ns(r):return r.get('consumed_test_ordinals',r.get('consumer_test_ordinals',[]))

def prepare(version,admission_path=None):
 s=Store();scope=s.read(D+'opening/scope-v1.json');admission=s.read(admission_path)if admission_path else None
 qualpin=admission['receiver_qualifications']if admission else pin(D+'root/receiver-qualifications-v1.json');qual=s.checked(qualpin)
 prefix=OWN+f'root-inputs-v{version}/';out={}
 admitted=admission is not None
 if admitted:
  need(admission.get('schema')=='Theory427DraftNormalizationAdmission-v1'and admission.get('root_adjudicated')is True and admission.get('adjudicated_by')=='root'and admission.get('automatic_promotions')==0,'Explicit root draft normalization admission required')
  need(admission['implementation']==pin(OWN+'prepare_root_inputs_v1.py'),'Normalization implementation changed')
  need(admission['receiver_qualifications']==qualpin,'Receiver qualifications differ')
  math=s.checked(admission['mathematical_adjudication']);need(math.get('root_adjudicated')is True and math.get('automatic_promotions')==0,'Missing mathematical admission')
  for p in admission['independent_reviews']:s.observe(p)
 cm_addendum=None
 for ap in admission.get('same_family_addenda',[])if admission else []:
  need(ap==pin(D+'root/cm19-correspondence-source-application-v2.json'),'Unexpected same-family addendum requires explicit implementation revision')
  cm_addendum=s.checked(ap);need(cm_addendum['extends_record']=='t427-geometry-cm19'and cm_addendum['same_mathematical_family']is True,'CM19 family changed')
 reviews=admission['independent_reviews']if admitted else [pin(D+'review-math-a/review-v1.json')]
 def put(name,obj):
  obj.update(root_adjudicated=admitted,adjudicated_by='root'if admitted else None,automatic_promotions=0)
  p=write_owned(prefix+name+'.json',obj);out[name]=p;return p
 oldtestpin=pin('campaign-code/theory426/root/current-test-decisions-v2.json');oldtests=s.checked(oldtestpin)['tests'];need([t['ordinal']for t in oldtests]==list(range(1,90)),'Historical89 test ordering')
 # Exact original record references carry parents. The32 current426 records do not have test ordinals.
 parents={t['ordinal']:s.resolve(t['inherited_original_test_record'])['parents']for t in oldtests}
 pertests={};passes={}
 for role,files in FILES.items():
  p=pin(D+files['per_test']);j=s.checked(p);key='tests'if 'tests'in j else'rows'
  for i,t in enumerate(j[key]):
   n=t['ordinal'];need(n not in pertests,'Duplicate role test');pertests[n]=norm(t);passes[n]=ref(p,'/'+key+'/'+str(i))
 need(set(pertests)==set(range(1,90)),'Incomplete89 lane passes')
 records=[];candidate_paths={}
 for role,files in FILES.items():
  p=pin(D+files['records'])
  for i,r0 in enumerate(s.checked(p)['records']):
   r=norm(copy.deepcopy(r0));ident=r['id'];cons=set(ns(r))|set(EXTRA_CONSUMERS.get(ident,[]))
   if role=='integral-history':
    cons.update(n for n,t in pertests.items()if r['family_id']in t.get('own_mathematical_families',[]))
   for addname in ['polarized-closure-advisory-v1.json','augmentation-parity-advisory-v1.json']:
    ap=pin(D+'root/'+addname);add=s.checked(ap)
    if add['extends_record']==ident:
     cons.update(add['consumed_test_ordinals']);r.setdefault('same_family_addenda',[]).append(ap)
     r['evidence']+= [add[k]for k in ['proof','evidence','implementation','prospective']]
   if ident=='t427-root-expanded-prym-observer':
    r['statement']='The generated rank8 C49 lattice has saturation index2 in its primitive saturation S. Three actual normalized periods and elliptic push separate S with determinant18; its restricted pairing has radical6 containing both W directions. A nondegenerate extension must have dimension at least14, and explicit integral dual cycles construct a primitive unimodular rank14 extension with unimodular orthogonal rank84 complement.'
    r['remaining_operand']='Periods on the six new dual cycles, Hodge stability and algebraic factor realization, full49x98 periods/full144 symmetry, and actual original18/84/134, Work2/poly/object and geometric cochain/de Rham comparison remain.'
    r['next_exact_test']='Compute periods of the six explicit dual cycles and test Hodge stability; preserve all original marking and algebraic realization obligations.'
   if ident=='t427-root-integral-signed-target-norm':
    r['statement']+=' For the cyclic sign donor, odd augmentation tensor arity has norm cokernel Z/2 and even arity has zero cokernel; the dual augmentation proof has its own shift and is not an unmarked basis identification.'
   if ident=='t427-root-conditional-typed-composition':
    runtime=s.read(D+'runtime/advisory-v1.json')
    control_count=s.checked(runtime['controls'])['controls'];need(control_count==s.checked(runtime['controls'])['passes'],'Runtime boundary controls incomplete')
    r['statement']='A bounded two-node C49 forward-observer to conditional-inverse composition executes both exact checked calls with strict typed DAG, literal receiver and binding checks. It preserves conditional uniqueness and existence_certified=false; '+str(control_count)+' boundary controls and the frozen conditioned evaluation retain hostile abstention and missing original comparison actions.'
    r['remaining_operand']='General receiver/action discovery, original18/84/134/Work2 comparison producers, broader conditional compositions and equal-budget out-of-lineage generalization remain; public registry/configuration execution is a separate publication obligation.'
    r['next_exact_test']='Test a newly supplied literal comparison action or a changed typed conditional graph with exact dependency guards; never infer inverse existence or a missing original receiver map.'
    r['evidence'] += [pin(D+'runtime/advisory-v1.json'),runtime['controls'],runtime['evaluation'],runtime['feedback'],runtime['family_audit'],pin(D+'runtime/conditional_composition_v1.py')]
   if ident=='t427-geometry-cm19'and cm_addendum:
    r['statement']+=' The actual correspondence T=norm_pi rho^* pull_pi has the exact9-by9 differential matrix over Q(zeta19+zeta19^-1), minimal polynomial t^9+t^8-8t^7-7t^6+21t^5+15t^4-20t^3-10t^2+5t+1, and Rosati adjoint T. Its integral inverse polynomial gives an unpolarized Jacobian automorphism. This is a receiver-specific application of a known real-multiplication family.'
    r['remaining_operand']=cm_addendum['remaining']+' The earlier rank1 Q(zeta19) factor obstruction on the original genus18 donor remains; other donor routes remain pending.'
    r['next_exact_test']='Test the missing imaginary-CM/type and original marked H1/CH2 comparison for this actual RM quotient; derive rational descent and integral period/polarization matrices before transfer.'
    r.setdefault('same_family_addenda',[]).append(pin(D+'root/cm19-correspondence-source-application-v2.json'))
    r['evidence'] += [pin(D+'root/cm19-correspondence-source-application-v2.json')]+[cm_addendum[k]for k in ['proposal','evidence','implementation','proof','corpus_search']]
   r['consumed_test_ordinals']=r['consumer_test_ordinals']=sorted(cons);r['parents']=sorted({p for n in cons for p in parents[n]})
   r['historical_candidate_record']=ref(p,'/records/'+str(i));candidate_paths[ident]=r['historical_candidate_record']
   if role=='geometry':r['actual_receiver']=GEOMETRY_RECEIVERS[ident.removeprefix('t427-geometry-')]
   r['original_authority_class']=r.get('authority_class',r.get('authority'))
   r.update(record_kind='scoped-result',authority_class='root-adjudicated-receiver-local-written-and-exact-computational'if admitted else'candidate-receiver-local-written-and-exact-computational',root_adjudicated=admitted,root_adoption_required=not admitted,root_admission_required=not admitted,semantic_executable=False,native_ports=0,native_composable=False,automatic_promotions=0,full_parent_closed=False,full_original_predicate_closed=False,broader_parent_closed=False)
   r['guards']=list(r.get('guards',[]))
   for field in ['guard','source_execution_boundary']:
    value=r.get(field)
    if type(value)is str and value.strip():r['guards'].append(value)
    elif type(value)is list:r['guards'] += [v for v in value if type(v)is str and v.strip()]
   for q in qual['decisions']:
    if set(q['tests'])&cons or ident in EMPTY_GUARD_FAMILIES.get(q['id'],[]):r['guards'].append(q['decision'])
   r['guards']=list(dict.fromkeys(r['guards']+['Every original compound completion predicate and unavailable original interface remains pending. Explicit completed local operands become inputs without closing their broader parents.','Shared consumer propagation is one mathematical family; named review depths do not imply formal verification or native composition.']))
   if ident=='t427-geometry-prym':r.update(shared_mathematical_family='t427-root-expanded-prym-observer',independent_family_execution_credit=0)
   r['construction']=r['changed_receiver_local_result']=r['statement']
   r['evidence']=unique(r['evidence']+[r[k]for k in ['proof']if type(r.get(k))is dict]+[qualpin]+reviews)
   for ep in r['evidence']:s.observe(ep)
   records.append(r)
 need(len(records)==33 and len({r['id']for r in records})==33,'Expected33 distinct records')
 if admitted:need(set(admission['record_ids'])=={r['id']for r in records},'Root admission does not name every proposed record')
 selected=put('selected-records-input',dict(schema='Theory427RootSelectedRecords-v1',records=records,scoped_records=33,canonical_family_clusters=32,mathematical_family_clusters=31,software_family_clusters=1,shared_family_note='Geometry Prym adapts the root expanded observer; two root adaptive addenda extend their existing families. Root conditional composition is a software family, not an additional mathematical theorem.',pending_questions=0,test_handoffs=89,root_decision=admission['mathematical_adjudication']if admitted else None,independent_reviews=reviews,normalization_admission=pin(admission_path)if admitted else None))
 bytest={n:[r for r in records if n in ns(r)]for n in range(1,90)};need(all(bytest.values()),'Test missing a qualified producer')
 oldcompleted=scope['completed_scoped_operand_metadata'];meta=copy.deepcopy(s.checked(oldcompleted));need(len(meta['rows'])==42,'Expected42 completed inputs')
 meta.update(schema='Theory427CompletedScopedOperandMetadata-v1',previous_metadata=oldcompleted,precedence='All42 prior rows remain exact. Newly admitted clauses supersede only their precise old missing-input/status clauses; original compound predicates and absent interfaces remain pending.',new_rows_are_proposed_until_root_admission=not admitted)
 for i,r in enumerate(records):meta['rows'].append(dict(operand=r['id'],qualified_records=[ref(selected,'/records/'+str(i))],completed_scoped_claim=r['statement'],current_remaining_obligation=r['remaining_operand'],completion_is_prior_input=False,full_parent_closed=False,new_execution_credit_from_this_audit=0,consumer_test_ordinals=ns(r),guards=r['guards'],shared_mathematical_family=r.get('shared_mathematical_family'),independent_family_execution_credit=0 if r.get('shared_mathematical_family')else None))
 completed=put('completed-scoped-operands',meta)
 tests=[]
 for n in range(1,90):
  old=oldtests[n-1];lane=pertests[n];rs=bytest[n]
  remaining=lane.get('remaining_operand')or' '.join(dict.fromkeys(r['remaining_operand']for r in rs));nxt=lane.get('next_exact_test')or' '.join(dict.fromkeys(r['next_exact_test']for r in rs))
  if n==83:remaining=next(r['remaining_operand']for r in rs if r['id']=='t427-root-expanded-prym-observer');nxt=next(r['next_exact_test']for r in rs if r['id']=='t427-root-expanded-prym-observer')
  if n in [88,89]:
   remaining+=' Actual periods of the six new dual cycles, Hodge stability and algebraic realization of the rank14 extension remain separate from its integral orthogonal84 complement.'
   nxt+=' Compute the six explicit dual-cycle periods and test Hodge stability without identifying the original84 receiver.'
  if n==87:remaining=next(r['remaining_operand']for r in rs if r['id']=='t427-root-conditional-typed-composition');nxt=next(r['next_exact_test']for r in rs if r['id']=='t427-root-conditional-typed-composition')
  guards=list(dict.fromkeys(old['current_guards']+[g for r in rs for g in r['guards']]))
  tests.append(dict(ordinal=n,current_statement=' '.join(dict.fromkeys(r['statement']for r in rs)),actual_receiver='Distinct current receivers: '+' | '.join(dict.fromkeys(r['actual_receiver']for r in rs)),remaining_operand=remaining,next_exact_test=nxt,current_guards=guards,current_qualified_records=[ref(selected,'/records/'+str(records.index(r)))for r in rs],actual_lane_pass=passes[n],inherited_current_test=ref(oldtestpin,'/tests/'+str(n-1)),inherited_original_test_record=old['inherited_original_test_record'],exact_original_question=old.get('exact_original_question'),root_qualification=qualpin,completed_scoped_operand_metadata=completed,all_original_uncompleted_facets_retained=True,full_parent_closed=False))
 tp=put('current-test-decisions',dict(schema='Theory427RootCurrentTestDecisions-v1',tests=tests))
 ta=put('test-adjudication',dict(schema='Theory427RootTestAdjudication-v1',test_overrides=[{k:t[k]for k in ['ordinal','current_statement','actual_receiver','remaining_operand','next_exact_test','current_guards']}for t in tests],root_test_decisions=tp,selected_records=selected,qualifications=qualpin,completed_scoped_operands=completed,decision='Explicit current receiver/result views; all inherited guard strings are conserved. Completed local metadata qualifies obsolete missing clauses without changing original compound completion predicates.'))
 oldqp=scope['complete_current_inputs']['current_qualifications'];oldq=s.checked(oldqp);need(len(oldq['qualifications'])==846 and oldqp['path'].endswith('qualifications-v4.json'),'Mandatory426 qualificationv4 baseline')
 qrows=[];historical_support=s.read(D+'geometry/historical-support-receiver-qualification-v1.json.gz');supportpin=pin(D+'geometry/historical-support-receiver-qualification-v1.json.gz')
 for i,q0 in enumerate(oldq['qualifications']):
  q=copy.deepcopy(q0);projection=q.get('current_receiver_projection',{});n=projection.get('test_ordinal')
  if n:
   t=tests[n-1];q.update(current_statement=t['current_statement'],current_actual_receiver=t['actual_receiver'],current_remaining_operand=t['remaining_operand'],current_next_exact_test=t['next_exact_test'],retained_residual=t['remaining_operand'])
   q['current_guards']=list(dict.fromkeys(q.get('current_guards',[])+t['current_guards']))
   q['current_receiver_projection']=dict(test_ordinal=n,test_handoff=ref(tp,'/tests/'+str(n-1)),selected_records=t['current_qualified_records'],prior_projection_reference=ref(oldqp,'/qualifications/'+str(i)),root_adjudicated=admitted,automatic_promotions=0)
  q['prior_exact_qualification']=ref(oldqp,'/qualifications/'+str(i));q['current_completion_precedence']=completed
  if q['record_id']=='t426-geometry-support':
   q['current_statement']=historical_support['historical_statement']+' '+historical_support['qualified'];q['current_actual_receiver']='Distinct receivers: historical split-conic pilot '+historical_support['historical_displayed_surface']+'; actual catalogue target '+historical_support['actual_catalog_surface']+'. No marked coordinate transport is supplied.';q['current_remaining_operand']=q['retained_residual']=historical_support['remaining'];q['current_next_exact_test']=historical_support['remaining'];q['current_guards']=list(dict.fromkeys(q.get('current_guards',[])+[historical_support['survives'],historical_support['qualified']]));q['mandatory_support_receiver_qualification']=supportpin
  qrows.append(q)
 for i,r in enumerate(records):qrows.append(dict(record_id=r['id'],historical_record_sha256=sha256(canonical(r).rstrip(b'\n')).hexdigest(),historical_record_manifest=selected,exact_selected_record=ref(selected,'/records/'+str(i)),current_statement=r['statement'],current_actual_receiver=r['actual_receiver'],current_guards=r['guards'],current_remaining_operand=r['remaining_operand'],current_next_exact_test=r['next_exact_test'],evidence=r['evidence'],native_execution=False,root_adjudicated=admitted,adjudicated_by='root'if admitted else None,automatic_promotions=0,authority_boundary='Scoped written and checked receiver result only; no native or whole-parent closure.'))
 qp=put('reviewed-record-receiver-qualifications',dict(schema='ReviewedRecordReceiverQualifications-v1',campaign=427,qualifications=qrows,previous_qualifications=oldqp,current_selection=selected,current_test_decisions=tp,current_completed_scoped_operands=completed,root_qualification=qualpin,historical_support_receiver_qualification=supportpin))
 if cm_addendum:
  gp=pin(D+'geometry/new-discovery-questions-v1.json');gj=copy.deepcopy(s.checked(gp));matches=[]
  for i,q in enumerate(gj['questions']):
   if q['id']!='t427-geometry-cm19-successor':continue
   matches.append(i);q['historical_exact_question']=ref(gp,'/questions/'+str(i));q['completed_scoped_operand_metadata']=completed;q['current_completion_precedence']=dict(completed='The actual RM correspondence, differential action, minimal polynomial, Rosati adjunction and unpolarized inverse are completed scoped inputs.',evidence=pin(D+'root/cm19-correspondence-source-application-v2.json'),remaining=cm_addendum['remaining'],full_original_parent_closed=False)
   q['question']=cm_addendum['remaining']+' Retain all other donor classes and the original genus18 rank1-E obstruction.';q['next_exact_test']=q['question'];q['declared_primary_next_questions_by_consumer']={str(n):q['question']for n in q['consumer_test_ordinals']}
   q['actual_receiver']+=' The actual genus9 Jacobian now has verified Rosati-selfadjoint degree9 real multiplication and an unpolarized automorphism; imaginary CM and original marked comparison remain absent.'
   q['guards']+=['The affine correspondence equations are only a dense-chart presentation; the global correspondence is the pushforward of the smooth source. No general novelty, full CM, curve automorphism or polarization-preserving automorphism is claimed.']
  need(len(matches)==1,'CM19 current question not uniquely identified');put('geometry-discovery-questions',gj)
 for o,n in zip(oldq['qualifications'],qrows):need(set(o.get('current_guards',[]))<=set(n.get('current_guards',[])),'Inherited guard lost')
 need(meta['rows'][:42]==s.checked(oldcompleted)['rows'],'Completed42 prefix changed')
 result=put('normalization-report',dict(schema='Theory427RootInputNormalization-v1',status='ROOT-ADMITTED-NORMALIZATION'if admitted else'DRAFT-ROOT-ADMISSION-REQUIRED',implementation=pin(OWN+'prepare_root_inputs_v1.py'),outputs=out.copy(),counts=dict(records=33,independent_families=32,test_views=89,qualifications=len(qrows),completed_input_rows=len(meta['rows'])),inputs=list(s.pins.values()),record_decision_ids=[r['id']for r in records],admission=pin(admission_path)if admitted else None,full_original_parents_pending=True))
 s.finish();return result
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--admission');a=p.parse_args();print(json.dumps(prepare(a.version,a.admission),indent=2))
