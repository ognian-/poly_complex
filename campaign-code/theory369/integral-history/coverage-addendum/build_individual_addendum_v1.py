"""Bind handwritten mathematical passes to full frozen operative evidence.
This script assembles references and checks conservation. It adjudicates no
theorem and writes only this private coverage-addendum directory.
"""
from pathlib import Path
import hashlib,json,functools
O=Path(__file__).resolve().parent;B=O.parent;ROOT=B.parents[2]
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
@functools.lru_cache(maxsize=None)
def filepin(p):
 p=Path(p);b=p.read_bytes()
 return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),
         'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def pin(p,pointer=''):return dict(filepin(str(p)),json_pointer=pointer)
def dump(name,x):
 p=O/name;p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');return pin(p)
def at(x,p):
 for k in p.strip('/').split('/'):
  if k:x=x[int(k)] if isinstance(x,list) else x[k.replace('~1','/').replace('~0','~')]
 return x
old_expected={
 'advisory-proof-v2.md':'f9d1c37873d9b602f09bf6653d3c385fa00b0cb9b66ad59c021eb52f6bc69c16',
 'advisory-v1.json':'2b6f3b1cedebefff915ed0095ac37d8e52fe6b08663889834e7c513c297ca697',
 'advisory-proof-v1.md':'9134c68dd5a95ed914251265df75aad128b0909161da8a110342a206a127e269'}
for p,h in old_expected.items():assert pin(B/p)['sha256']==h,(p,'original evidence changed')
qs=json.loads((O/'compact-facet-questions-v1.json').read_text())
ss=json.loads((O/'individual-source-hypotheses-v1.json').read_text())
view=json.loads((B/'assigned-parent-view-v1.json').read_text())
inc=json.loads((B/'assigned-operative-incidences-v1.json').read_text())
manual=[l.split('|') for l in (O/'individual-adjudications-v1.tsv').read_text().splitlines()]
assert [int(x[0]) for x in manual]==list(range(137))
assert all(len(x)==4 for x in manual)
paths={
 'power':B/'power-and-actual-jets-receipt-v1.json',
 'bar':B/'bar-matching-history-receipt-v1.json',
 'right':B/'integral-source-controls-receipt-v1.json',
 'building':B/'twisted-building-coefficient-receipt-v1.json',
 'jet':B/'generic-full-jet-kernel-receipt-v1.json',
 'branch':B/'fibre-square-full-jet-receipt-v1.json',
 'source-native':B/'additional-source-native-receipt-v1.json',
 'parity':B/'nonlinear-eml-parity-receipt-v1.json',
 'lie':B.parent/'review/integral/filtered-Lie-reconstruction-v1.md',
 'equality':B.parent/'review/integral/semialgebraic-and-source-guard-receipt-v1.json',
 'equality-proof':B.parent/'review/integral/semialgebraic-term-equality-probe-v1.md',
 'density':O/'changed-density-and-adjoint-receipt-v1.json',
 'profile':O/'bounded-request-resource-profile-v1.json',
 'analytic':B.parent/'analytic/proof-v1.md',
 'analytic-exact':B.parent/'analytic/exact-controls-receipt-v2.json',
 'geom-cm':B.parent/'geometry/primitive-CM11-divisor-support-proof-v1.md',
 'geom-jet':B.parent/'geometry/theta-actual-full-jet-receipt-v1.json',
 'geom-jet-proof':B.parent/'geometry/theta-actual-full-jet-adapter-v1.md',
 'geom-spin':B.parent/'geometry/nielsen-square-spin-and-integral-fibre-proof-v2.md',
 'own-proof':B/'advisory-proof-v2.md'}
allpins={k:pin(p) for k,p in paths.items()}
groups={
 'power':[3,43,44,46,48,50,52,53,75,94,97,98,101,122],
 'bar':[3,15,18,21,35,39,94,96,101,121],
 'right':[17,27,29,31,42,54,55,56,57,58,59,60,95,100],
 'building':[16,26,37,45,49,50,51,53,89],
 'jet':[19,20,23,66,75,76,90,109,123],
 'branch':[76,90],
 'source-native':[0,1,4,6,7,8,9,10,11,12,22,30,31,32,33,34,62,63,72,78,80,81,82,83,84,85,92,93,102,106,107,108],
 'parity':[61,66,70,74,116,117],
 'lie':[3,15,18,21,28,30,32,34,35,37,38,39,41,47,80],
 'equality':[61,66,67,69,70,73,74,87,116,117,119,120,123],
 'equality-proof':[61,66,67,69,70,73,74,87,116,117,119,120,123],
 'density':[19,20,23,77,134,135,136],
 'profile':[114,115],
 'analytic':[13,14,24,38,75,77,90,103,104,105,108,111,116,124,125,126,127,130,131,133,134,135,136],
 'analytic-exact':[13,14,24,77,103,104,105,111,124,125,126,130,133,134,136],
 'geom-cm':[25,86,88,89,91,99],
 'geom-jet':[19,20,23,66,75,76,90,109,110,123],
 'geom-jet-proof':[19,20,23,66,75,76,90,109,110,123],
 'geom-spin':[40,76,90,109,132],
 'own-proof':list(range(137))}
# Exact facet-wide constructor statements are deliberately narrower than the
# fact that another local computation can constrain a prospective facet.
completed_local={19:'new nested-density hostile',20:'new ordered Nambu-density hostile',
 39:'fullG signed bar comparison through4 and restriction guard',
 41:'reviewer-repaired filtered Lie matching/cylinder through2',
 76:'actual full/lower/top S jets plus fibre-square ramification',
 111:'damped two-independent-leg Stein construction',
 115:'bounded identical-request resource/reuse control',
 120:'decidable finite real algebraic graph language, imported RCF foundation',
 121:'actual diamond all-k/both-orientation group realization',
 122:'first character-correct integral power cone',
 136:'weighted adjoint-mode/norm-index hostile'}
records=[];producers=[]
for i,(q,s,m) in enumerate(zip(qs,ss,manual)):
 assert q['facet_id']==s['facet_id']
 context=at(view,q['full_context_ref']['context_pointer'])
 assert hashlib.sha256(canonical(context)).hexdigest()==q['full_context_ref']['full_context_sha256']
 source=s['selected_full_original_source']['source']
 own_source=m[1];probe=m[2];feedback=m[3]
 keys=[k for k,v in groups.items() if i in v]
 watchid='theory369.private.required-producer.'+q['facet_id']
 inherited=context.get('current_remaining_operand',context.get('current_receiver_missing_operand',context))
 producers.append({'id':watchid,'registration_authority':'private campaign-local watched operand; NOT authoritative atlas producer',
  'existing_facet_registration':q['full_context_ref'],
  'full_inherited_missing_operand':inherited,
  'concrete_new_required_operand_or_test':feedback,'prospective_probe':probe,
  'supplied':False,'broad_original_constructor_remains_pending':True})
 r={'index':i,'facet_id':q['facet_id'],'full_actual_question':q['question'],
  'full_actual_interpretation_context':context,
  'full_actual_context_ref':q['full_context_ref'],
  'fresh_source_retrieval_receipt':s['fresh_query_receipt'],
  'full_selected_source_ref':pin(O/'individual-source-hypotheses-v1.json',f'/{i}/selected_full_original_source'),
  'selected_mechanism_id':source.get('mechanism_id'),
  'full_source_hypotheses_preserved':True,
  'source_reading_authority':'new manual full frozen mechanism hypothesis/limitation comparison; primary text read only where separate native source pin says so',
  'new_individual_source_hypothesis_investigation':own_source,
  'source_hypothesis_investigation_status':'completed receiver-local hypothesis/guard comparison; no source theorem promoted',
  'question_proposal_probe_feedback':{
   'question':q['question'],'proposal':'Proposed receiver-local action: '+probe,
   'probe':probe,'feedback':feedback},
  'actual_pinned_new_mathematical_inputs':[dict(key=k,**allpins[k]) for k in keys],
  'local_construction_status':completed_local.get(i,'prospective original constructor; the concrete probe is registered, not claimed executed'),
  'local_constructor_executed':i in completed_local,
  'guarded_successor_missing_producer_ref':{'path':str(O/'required-producer-registry-v1.json'),'json_pointer':f'/records/{i}'},
  'broader_facet_and_parent_remain_pending':True,'automatic_promotions':0,
  'uncovered_investigation':False,
  'formal_authority':'none claimed by this addendum'}
 # Keep a completed scoped result separate from a still-unsupplied native map.
 r['executed_receipt_scope']=completed_local.get(i)
 records.append(r)
producer_manifest=dump('required-producer-registry-v1.json',{'schema':'Theory369PrivateRequiredProducerRegistry-v1','baseline':'7db0dad2','automatic_promotions':0,'records':producers})
# Pins cannot be made before the registry exists: replace the initial manifest
# references after writing it. (An absent previous registry is allowed.)
for i,r in enumerate(records):r['guarded_successor_missing_producer_ref']=dict(producer_manifest,json_pointer=f'/records/{i}')
facet_manifest=dump('individual-facet-feedback-v1.json',{'schema':'Theory369IndividualIntegralFacetFeedback-v1','baseline':'7db0dad2','automatic_promotions':0,'records':records})
indices={r['facet_id']:i for i,r in enumerate(records)}
parents={p['commitment_id']:(i,p) for i,p in enumerate(view['parents'])}
bindings=[]
for i,b in enumerate(inc):
 f=indices[b['facet_id']];pi,p=parents[b['commitment_id']]
 bindings.append({'parent':b['commitment_id'],'facet_id':b['facet_id'],
  'full_original_operative_incidence':b,
  'operative_binding_ref':pin(B/'assigned-operative-incidences-v1.json',f'/{i}'),
  'individual_substantive_facet_pass_ref':dict(facet_manifest,json_pointer=f'/records/{f}'),
  'specific_new_probe':records[f]['question_proposal_probe_feedback']['probe'],
  'specific_feedback':records[f]['question_proposal_probe_feedback']['feedback'],
  'parent_registration_ref':pin(B/'assigned-parent-view-v1.json',f'/parents/{pi}'),
  'full_parent_completion_test':p.get('completion_test'),
  'original_parent_question':p.get('question'),
  'full_inherited_binding_guards_and_remaining_operand_retained':True,
  'substantive_pass_authority':'individual source-hypothesis investigation and registered concrete prospective probe; only explicitly scoped local constructions executed',
  'original_native_parent_bridge_executed':False,
  'parent_closure_authorized':False,'automatic_promotions':0})
binding_manifest=dump('operative-parent-facet-feedback-v1.json',{'schema':'Theory369IntegralIndividualOperativeBindings-v1','baseline':'7db0dad2','automatic_promotions':0,'records':bindings})
actions=json.loads((B/'source-action-feedback-v1.json').read_text())['records']
action_facets=[[17,29,42],[45,49,50,51],[54,55,56,57,58,59,60],[35,36,40,79],
 [22,76,82,90],[62,63,81,82,85],[30,32,34,40,41,77,78,79,80],[30,31,54],
 [54,55,57,59],[92,93,95,98,100],[102,106,107,108,109,110],[112,113,114,115],
 [68,74,87,118,119],[16,121],[16,121],[61,64,66,67,69,70,116,117,120],
 [30,32,80],[18,28,35,41],[22,78,83,135,136],[30,32,34,41],[75,77,90,131,132],[62,72,78,83]]
ar=[]
for i,(a,fs) in enumerate(zip(actions,action_facets)):
 ar.append({'index':i,'parent':a['parent'],'full_original_action_and_prior_advisory':a,
  'original_action_ref':pin(B/'source-action-feedback-v1.json',f'/records/{i}'),
  'new_source_hypothesis_investigations_and_guarded_probes':[
   {'facet':records[j]['facet_id'],'individual_investigation_ref':dict(facet_manifest,json_pointer=f'/records/{j}'),
    'specific_source_comparison':records[j]['new_individual_source_hypothesis_investigation'],
    'specific_changed_input_or_prospective_probe':records[j]['question_proposal_probe_feedback']['probe'],
    'missing_operand':records[j]['question_proposal_probe_feedback']['feedback']} for j in fs],
  'accepted_source_action_remains_pending':True,'automatic_promotions':0})
action_manifest=dump('accepted-source-action-addendum-v1.json',{'schema':'Theory369IntegralAcceptedSourceActionIndividualAddendum-v1','baseline':'7db0dad2','records':ar,'automatic_promotions':0})
native=[
 ('../poly-assist/sources/arxiv/2609.34923/source/LMCF_in_Kummer_K3.tex',319,390,'Actual native empty norm index set and bounded-drift compatibility statement read; no whole-source certification.'),
 ('../poly-assist/sources/arxiv/2609.23738v1/source/Equicontinuity_Final.tex',474,510,'Actual half-divergence and boundary energy/work term read.'),
 ('../poly-assist/sources/arxiv/2609.22898v1/source/semigroupCampanatospaces2.tex',340,400,'Actual weakstar sector/resolvent definitions and imported equivalence read.')]
nativepins=[dict(pin(p),start_line=a,end_line=b,reading_scope=t) for p,a,b,t in native]
source_manifest=dump('new-native-source-pins-v1.json',{'schema':'Theory369IntegralAddendumNativePins-v1','automatic_promotions':0,'sources':nativepins})
manifest=dump('advisory-addendum-v1.json',{'schema':'Theory369IntegralIndividualCoverageAdvisory-v1','baseline':'7db0dad2',
 'automatic_promotions':0,'owner':'private integral-history coverage-addendum only',
 'old_packet_preserved':{p:pin(B/p) for p in old_expected},
 'distinct_facets':137,'operative_bindings':420,'parents':30,'accepted_source_actions':22,
 'individual_facet_feedback':facet_manifest,'operative_parent_facet_feedback':binding_manifest,
 'source_action_feedback':action_manifest,'required_producer_registry':producer_manifest,
 'mathematical_qualification':pin(O/'mathematical-qualification-v1.md'),
 'native_source_pins':source_manifest,'new_input_pins':allpins,
 'genuinely_uncovered_individual_investigations':[],
 'facets_with_new_scoped_local_constructor_or_hostile':len(completed_local),
 'broad_original_constructors_not_executed_count':137,
 'all_broad_parent_completion_tests_remain_pending':True,
 'authority':'private advisory source hypothesis/guard investigation; exact controls and independent written constructions separately pinned; no native or formal promotion'})
print(json.dumps({'status':'PASS','manifest':manifest,'distinct_facets':len(records),'bindings':len(bindings),'source_actions':len(ar)},indent=2))
