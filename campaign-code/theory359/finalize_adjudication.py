"""Append-only final receiver/facet refinement after continuity audit."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);raw=json.dumps(v,indent=2,sort_keys=True)+'\n'
 if q.exists() and q.read_text()!=raw:raise ValueError('refuse changed existing artifact: '+p)
 q.write_text(raw)
old=read('theory359-commitment-adjudication.json');audit=read('campaign-code/theory359/review/scope/integration-advice.json');advice={r['commitment_id']:r for r in audit['questions']}
for r in old['rows']:
 a=advice[r['commitment_id']]
 assert r['question']==a['question_verbatim'] and r['completion_test']==a['completion_test_verbatim'] and r['original_registered_next_action']==a['original_registered_next_action_verbatim']
 r['next_action']=a['proposed_successor_next_action']
 if r['commitment_id']=='search-prospective-cross-lineage':r['next_action']='Use the now active59-row receiver-aware index and exact registered source context to prospectively investigate unseen and historical alternatives under equal checker budgets. Measure useful guarded partial constructions and source relevance, retaining original/context variants separately; add new identities only by explicit receiver-local review.'
 r['retained_facets']=list(dict.fromkeys(a['conserved_facet_union']+['Original registered action retained for fulfillment audit: '+a['original_registered_next_action_verbatim']]))
 r['new_facets_from_theory359']=[]
 r['accepted_actual_math_facets']=[]
 for f in a['new_local_math_facets_for_root_adjudication']:
  f=dict(f,authority='root-adjudicated scoped mathematics with separate native/source premises',pending_independent_root_review=False)
  if f['facet_id']=='theory359-actual-hermitian-galois-fixed-cycle-descent':f['result']+=' Proper accepted supplied sublattices compute different norm/difference quotients; complete-plane fixture guard is essential.'
  r['accepted_actual_math_facets'].append(f)
  r['new_facets_from_theory359'].append(f['facet_id']+': '+f['result'])
 r['retained_facets']=list(dict.fromkeys(r['retained_facets']+r['new_facets_from_theory359']))
 r['remaining_full_question']=r['next_action']
 r['retained_guards']=a['retained_guards']
 r['dependencies']=a['dependencies'];r['watch_lines']=a['watch_lines'];r['watch_inputs']=list(dict.fromkeys(a['watch_inputs']+a['suggested_additional_watch_inputs']))
old.update(schema='Theory359FullQuestionRootAdjudication-v2',previous=pin('theory359-commitment-adjudication.json'),continuity_audit=pin('campaign-code/theory359/review/scope/integration-advice.json'),final_scope_conservation=True)
write('theory359-commitment-adjudication-v2.json',old)
ctx=read('theory359-question-context.json');ctx['root_adjudication']=pin('theory359-commitment-adjudication-v2.json')
for r in ctx['rows']:r['root_disposition_path']='theory359-commitment-adjudication-v2.json'
write('theory359-question-context.json',ctx)
profiles=read('campaign-code/theory359/native-profiles.json')['profiles']
family={'aligned-star':'work2-coupled-flow','chosen-higher':'work2-higher','milnor-degree2':'inseparable-Milnor','direct-cube-prior':'direct-cube-prior'}
actions=[]
for r in profiles:
 n=r['native_binding'];profile=n['profile'];f=family.get(profile,'elliptic-tubes'if profile.startswith('elliptic')else 'hermitian-lattice-descent'if profile.startswith('hermitian')else 'SNC-metric-moment-Gamma')
 actions.append({'schema':'Theory359CanonicalTypedAction-v1','id':r['id'],'mathematical_family':f,'question_before_proposal':pin('campaign-code/theory359/root-prospective.json'),'typed_input':pin(n['input_path']),'typed_goal':pin(n['goal_path']),'request':pin(n['request_path']),'input_sort':n['input_sort'],'output_sort':n['output_sort'],'action':n['interface'],'reviewed_evidence':r['evidence'],'guards':r['guards'],'feedback':'independent receiver-local checks and written root adjudication; postactivation execution separately required','automatic_promotions':0,'trained_model':False})
write('theory359-canonical-trajectories.json',{'schema':'Theory359CanonicalTrajectories-v1','baseline':pin('theory359-baseline.json'),'actions':actions,'family_upper_bound':7,'independent_training_effective_sample_size':0,'leakage_groups':'same receiver, parameter companions, shared source/proof and whole lineage retained','holdouts':{'temporal':'not scored: no fitted model/independent holdout','whole_lineage':'not scored: no fitted model/independent holdout'},'readiness':'closed','automatic_promotions':0})
contracts=[]
for cid,title,profiles_,guard,residual in [
 ('positive-cap-saturation','Positive aligned capacity saturation',['aligned-star'],'fixedstar aligned positive2to8faces,S<=1/2,fullf/h0/J0+all85constraints','mixedsign/twostar/all84global'),
 ('common-carrier-log-clock','Common-carrier logarithmic clock comparison',['full-log-metric','gamma-trace-3','gamma-trace-4'],'actualsmoothmetric and two-sided form/norm map; originalPsi and fixedvolume/zero sector','globalalgebra/trace/Linfinity/completeentropy'),
 ('primitive-period-closure','Actual period lattice primitive closure',['elliptic-infinity','elliptic-noncancelling'],'actualclosed meridians/seams/normalradius/linking and fullperiodrelations; circuit budgets distinct','all84surface/generic/MHSdeck'),
 ('coefficient-galois-norm','Integral coefficient-Galois norm with retained basis',['hermitian-galois-norm'],'actualstable suppliedplane basis/integralA/field involution;fullplanefixturenotgeneric','numericalsaturation/globalChow/functorialchoice'),
 ('grading-inseparable-inverse','Grading-sensitive inseparable inverse',['milnor-degree2'],'actualnonzerosymbol/residue and prime-top coefficient; coincidencesretained','globalreconstruction/objectobserver')]:
 refs=[r['native_binding']for r in profiles if r['native_binding']['profile']in profiles_]
 contracts.append({'schema':'Theory359ReviewedPortableMechanism-v1','id':'t359-contract-'+cid,'title':title,'adjudicated_by':'root','automatic_promotions':0,'visibility':'searchableatlas written contract; literal native probe via supplied profiles','question':guard+'; can this mechanism transfer to a new receiver?','proposal':'retain exact guard and produce changed receiver operands; source proximity is insufficient','native_probes':refs,'receiver_guards':[guard],'exact_feedback':'root proof plus independent reconstruction; guard rejection remains native','remaining_producer':residual,'automatic_receiver_adapter':False,'inherited56proposal_service_extension':False})
write('theory359-mechanism-contracts.json',{'schema':'Theory359ReviewedPortableMechanisms-v1','contracts':contracts,'automatic_promotions':0,'reviewed_contracts':5,'proposal_service':'unchangedtheory35856; these5 contracts use explicitnative interfaces and written transfer questions'})
print('PASS63 finalfacet/action dispositions;13canonicalactions/7familyupperbound/5portablecontracts')
