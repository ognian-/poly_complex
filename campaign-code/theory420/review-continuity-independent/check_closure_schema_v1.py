"""Independent closure serialization check, requiring actual publication/public receipts.
Read-only outside this review directory. It does not run the closure mutator or replay mathematics.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json,gzip,sys,copy,difflib
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory420/'
sys.path[:0]=[str(R/(D+'publication-prep')),str(R/(D+'publication-engineering'))]
import finish_campaign_v7 as finish
from campaign_context_v2 import load_capture
from input_versions_v1 import validate_input_versions
from publication_evidence_v2 import load_adoption,runtime_publication_view,native_publication_view,trajectory_v2_check
from review_count_view_v2 import review_count_view

def pin(p):
 p=str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def verify(ref):assert pin(ref['path'])=={k:ref[k]for k in ['path','bytes','sha256']},ref['path'];return read(ref['path'])
checks=[]
def ok(name,yes=True):assert yes,name;checks.append(dict(check=name,result='PASS'))
def rejects(name,fn):
 try:fn()
 except(ValueError,KeyError,AssertionError,TypeError):ok(name)
 else:raise AssertionError('Hostile accepted: '+name)
public_path=D+'review-publication-final/review-v1.json'
assert (R/public_path).is_file(),'Actual final public review not yet available; no closure review emitted'
public=read(public_path);ok('actual public review present and PASS',public['status']=='PASS' and public['automatic_promotions']==0)
versions=validate_input_versions(R);roles=versions['inputs'];ok('operative selectedv2',roles['selected_records']==pin(D+'root/selected-records-input-v2.json'))
contract=read(D+'root/publication-contract-v1.json');decisions=verify(contract['root_publication_decisions']);ok('actual root decisions and continuityv2',decisions['root_adjudicated']is True and decisions['continuity_input']==pin(D+'review-continuity/advisory-packet-v2.json') and decisions['current_producer_precedence']==pin(D+'root/current-producer-precedence-v2.json'))
verify(decisions['continuity_input']);verify(decisions['current_producer_precedence'])
audit=verify(decisions['effort_audit']);ok('current conservative source-effort audit',decisions['effort_audit']==pin(D+'review-continuity-independent/source-effort-audit-v1.json'))
effort=read(finish.effort_path());accepted={r['role']:(Fraction(str(r['total'])),Fraction(str(r['accepted_protected'])))for r in audit['known_common_unit_rows']};published={r['lane']:(Fraction(str(r['total'])),Fraction(str(r['protected'])))for r in effort['rows']};ok('actual effort rows preserve accepted discounts',accepted==published)
t=sum(a for a,b in accepted.values());p=sum(b for a,b in accepted.values());ok('actual effort exact arithmetic and uncertainty source',Fraction(effort['total_substantive_units'])==t and Fraction(effort['protected_implementation_units'])==p and Fraction(effort['protected_fraction'])==p/t==Fraction(409,1584) and p/t>=Fraction(1,4))
local_ref=decisions['local_binding_independent_review'];local=verify(local_ref);scope=read(D+'root/execution-scope-v1.json');projected,projection=review_count_view(local,local_ref,scope['operative_binding_view'],roles['selected_records'],read,pin);ok('zero-discharge view derives actual completed partition',projection['old_completed_inputs']==projection['total_completed_inputs']==158 and projection['new_completed_bindings']==0 and projected['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX')
bad=copy.deepcopy(roles['selected_records']);bad['bytes']+=1;rejects('changed selected pin rejected by review count bridge',lambda:review_count_view(local,local_ref,scope['operative_binding_view'],bad,read,pin))
cap=load_capture();ok('actual root adopted419/420/421 capture',(cap['previous_campaign'],cap['campaign'],cap['successor_campaign'])==(419,420,421))
adopt=load_adoption(read,pin);ok('actual nine raw evidence roles plus root adoption',len(adopt['roles'])==10 and 'native'not in adopt['roles'] and contract['publication_evidence_adoption']==pin(D+'root/publication-evidence-adoption-v1.json'))
runtime=runtime_publication_view(read,pin,adopt,cap);native=native_publication_view(read,pin,adopt,cap);view=finish.runtime_with_native_counts(runtime,native,public,cap,adopt);ok('runtime/native bridge is a labeled view',runtime['view_is_execution_receipt']is False and native['view_is_execution_receipt']is False and native['old_native_engine_replayed']is False)
ok('actual counts:293 services4 additions and436/443 native union',view['total_services']==293 and view['new_services']==4 and view['current_entrypoint_rule_union']==436 and view['current_entrypoint_interface_union']==443 and view['inherited_Source_rules']==427 and view['inherited_Source_interfaces']==439 and view['new_native_rules']==view['new_native_interfaces']==0)
bad=copy.deepcopy(public);bad['current_entrypoint_rule_union']+=1;rejects('wrong actual public native count rejected',lambda:finish.runtime_with_native_counts(runtime,native,bad,cap,adopt))
registry=read('atlas-deltas/theory420/checked-source-services-v1.json');old=read('atlas-deltas/theory419/checked-source-services-v1.json');ok('published registry inherited289 exact prefix',len(old['services'])==289 and len(registry['services'])==293 and registry['services'][:289]==old['services'])
newids={r['id']for r in registry['services'][289:]};pub=read('theory420-scoped-math-publication-v1.json');calls=finish.public_review_counts(public,newids,pub);ok('all new services have actual successful public calls',calls['public_runtime_invocations']>=4)
ok('published written library counts',pub['cumulative_reviewed_records']==3554 and pub['cumulative_scoped']==3309 and pub['cumulative_pending']==245)
config='theory420-search-current-v1.json';manual='theory420-search-manual-v1.md';ok('actual live aliases match published snapshots',(R/'search-current.json').read_bytes()==(R/config).read_bytes() and (R/'search-manual.md').read_bytes()==(R/manual).read_bytes() and public['current_configuration']==pin(config) and public['current_manual']==pin(manual))
ok('actual postactivation native positive changed partial hostile calls',{'positive','changed','partial','hostile'}<={r['case_class']for r in public['native_invocations']} and all(r['passed']is True for r in public['native_invocations']))
# The final integrity agent owns the broad public-artifact pin scan; this review checks operative publication pins and schema fields.
trajectory=read(adopt['roles']['evaluation']['path']);tc=trajectory_v2_check(trajectory,read,pin);ok('actual trajectory13calls4families3wholelineages and training0',tc['actual_policy_checker_calls']==13 and tc['executed_mathematical_families']==4 and trajectory['independent_lineages']==3 and tc['training_ESS']==0)
# Verify installed helpers against the already independently reviewed exact stage.
stage=read(D+'publication-engineering/publication-helper-stage-map-v3.json')
for f in stage['files']:
 b=(R/f['destination']).read_bytes();ok('installed exact helper '+f['destination'].rsplit('/',1)[-1],len(b)==f['staged']['bytes'] and sha256(b).hexdigest()==f['staged']['sha256'])
quals=[]
for stem in ['capture-builder','closure-input']:
 path=D+'root/'+stem+'-qualification-v1.json';q=read(path);ok('root '+stem+' qualification authority',q['root_adjudicated']is True and q['adjudicated_by']=='root' and q['mathematics_changed']is False and q['automatic_promotions']==0)
 for k in ['original','operative']:assert pin(q[k]['path'])==q[k]
 oldtext=(R/q['original']['path']).read_text();newtext=(R/q['operative']['path']).read_text()
 if stem=='closure-input':ok('closure helper only switches current continuity validation to v2',newtext==oldtext.replace('review-continuity/independent-full-validation-v1.json','review-continuity/independent-full-validation-v2.json'))
 else:
  expected=oldtext.replace('campaign=420,previous_campaign=420,successor_campaign=421','campaign=420,previous_campaign=419,successor_campaign=421').replace('    capture_ref=put(E+',"    require((capture['previous_campaign'],capture['campaign'],capture['successor_campaign'])==(419,420,421),'Exact predecessor/current/successor required')\n    capture_ref=put(E+")
  ok('capture helper only fixes predecessor and asserts exact succession',newtext==expected)
 quals.append(pin(path))
valid=read(D+'review-continuity/independent-full-validation-v2.json');ok('actual corrected continuity validation PASS',valid['status'].startswith('PASS'))
successor=read('planning/after-theory420/scope-v1.json');ok('successor421 is frozen unopened',(successor['successor_campaign'],successor['successor_opened'],successor['goal_complete'])==(421,False,False))
refs=[D+'root/input-versions-v1.json',D+'root/publication-contract-v1.json',D+'root/publication-decisions-v1.json',D+'root/publication-support-v1.json',D+'root/publication-evidence-adoption-v1.json',D+'root/selected-records-input-v2.json',D+'root/current-producer-precedence-v2.json',D+'review-continuity/advisory-packet-v2.json',D+'review-continuity/independent-full-validation-v2.json',D+'review-continuity-independent/source-effort-audit-v1.json',finish.effort_path(),D+'review-continuity-independent/local-binding-review-v1.json',D+'publication-engineering/finish_campaign_v7.py',D+'publication-engineering/review_count_view_v2.py',D+'publication-prep/publication_evidence_v2.py',D+'publication-prep/trajectory_schema_v1.py',D+'root/capture-builder-qualification-v1.json',D+'root/closure-input-qualification-v1.json',public_path,config,manual,'atlas-deltas/theory420/checked-source-services-v1.json','theory420-scoped-math-publication-v1.json','planning/after-theory420/scope-v1.json']
out=dict(schema='Theory420IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,root_adjudicated=False,inputs=[pin(p)for p in refs],checks=checks,derived_review_projection=projection,actual_public_validation=pin(public_path),actual_public_invocation_counts=calls,trajectory_counts=tc,source_effort=dict(total=str(t),accepted_protected=str(p),fraction=str(p/t),is_uncertain_point_estimate=True),root_helper_qualifications=quals,publication_schema_authority='Installed serialization and authority/count bridges only. No mathematical replay, atlas promotion, closure mutation, commit, push or goal completion performed.',additional_research_effort=0,additional_paper_execution_credit=0,administrative_schema_validation_excluded_from_effort=True,remaining='Root executes the complete finish_campaign_v7 validation and actual clean/push closure checks; this independent receipt does not substitute for them.')
# Avoid comprehension variable reuse shadowing Fraction p above.
out['source_effort']=dict(total=str(t),accepted_protected=str(sum(b for a,b in accepted.values())),fraction=str(Fraction(409,1584)),is_uncertain_point_estimate=True)
target=O/'closure-schema-review-v1.json';raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();assert not target.exists()or target.read_bytes()==raw;target.write_bytes(raw);print(json.dumps(dict(status=out['status'],checks=len(checks))))
