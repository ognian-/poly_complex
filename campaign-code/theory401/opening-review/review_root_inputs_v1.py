"""Review the frozen current scope, allocation and complete producer/source handoff."""
from pathlib import Path
from hashlib import sha256
import gzip,importlib.util,json,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;INPUTS={}
def need(ok,why):
    if not ok:raise ValueError(why)
def pin(path):
    b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(ref):
    if isinstance(ref,str):ref=pin(ref)
    need(pin(ref['path'])==ref,'Changed pin: '+ref['path']);INPUTS[ref['path']]=ref
    raw=(R/ref['path']).read_bytes();return json.loads(gzip.decompress(raw)if ref['path'].endswith('.gz')else raw)
manifest=read('campaign-code/theory399-402/engineering/captures-v3/theory401/capture-manifest-v1.json')
c=read(manifest['outputs']['campaign-code/theory401/prep/predecessor-capture-v1.json']['preview'])
scope_ref=pin('campaign-code/theory401/root/mathematical-scope-v1.md');INPUTS[scope_ref['path']]=scope_ref
scope=(R/scope_ref['path']).read_text()
root='campaign-code/theory401/root/'
evidence={key:pin(root+name)for key,name in dict(goal='active-goal-receipt-v1.json',prospective_effort_budget='prospective-effort-budget-v1.json',baseline_observation='baseline-observation-v1.json').items()}
goal=read(evidence['goal'])['goal'];budget=read(evidence['prospective_effort_budget']);observation=read(evidence['baseline_observation'])
pointer=read(c['predecessor_pointer']);oldgoal=read(pointer['campaign_goal'])['goal']
sys.path.insert(0,str(R/'campaign-code/theory399-402/engineering'))
spec=importlib.util.spec_from_file_location('t401_current_opening',R/'campaign-code/theory399-402/engineering/prepare_opening_v3.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
module.adapter.base.goal_gate(401,goal,oldgoal,dict(evidence,requested_campaign_count=4,authorized_campaigns=[399,400,401,402]),pointer)
module.adapter.base.current_budget(401,evidence)
need(budget['total_substantive_units']==400 and budget['protected_implementation_units']==160,'Current allocation differs')
need(observation['baseline_commit']==c['repository_commit']==manifest['repository_commit'] and observation['clean_tree_observed_before_campaign_writes']is True and observation['current_tree_claimed_clean']is False,'Actual baseline/current tree boundary missing')
need(observation['predecessor_final_verification']==c['actual_predecessor_final_verification'],'Baseline verification differs')
need(observation['goal']==evidence['goal'],'Baseline goal differs')
portfolio=read(c['inputs']['portfolio']);sources=read(c['inputs']['literal_and_supplemental_sources'])
discoveries=read(portfolio['new_discovery_handoff']);consumers=read(portfolio['source_consumer_probes'])
groups=discoveries['questions'];pairs={(q['id'],ordinal)for q in groups for ordinal in q['tests']}
need(len(groups)==len({q['id']for q in groups})==200 and len(pairs)==sum(len(q['tests'])for q in groups)==968,'Discovery consumer pair loss or duplication')
need(all(q['mandatory_successor_consumers']is True and q['whole_parent_closed']is False and q['automatic_promotions']==0 for q in groups),'Discovery closure or disposition changed')
source_rows=consumers['rows']+consumers['new_appended_source_consumer_probes']
need(len(consumers['rows'])==204 and len(consumers['new_appended_source_consumer_probes'])==7 and len(source_rows)==211,'Source consumer inventory differs')
need(all(1<=r['consumer_test_ordinal']<=75 and r['automatic_promotions']==0 and r['new_implementation_claim_from_association']is False for r in source_rows),'Source association acquired implementation credit')
need({(r['source_id'],r['consumer_test_ordinal'])for r in consumers['new_appended_source_consumer_probes']}=={('puchta-2002-fabry-gap',64),('puchta-2002-fabry-gap',71),('puchta-2002-fabry-gap',74),('lipman-1969-rational-singularities',23),('lipman-1969-rational-singularities',24),('lipman-1969-rational-singularities',32),('lipman-1969-rational-singularities',33)},'New source consumers differ')
candidate=read(discoveries['root_prospective_addendum'])
need(candidate['consumers']==[66,73] and candidate['claim_admitted']is False and candidate['effort_credit']==0,'Six-factor future candidate boundary changed')
# These literal scope markers support a human review of its prospective framing;
# they are not proofs of any mathematical statement or execution claim.
for phrase in ['third campaign','968 consumer pairs','211 source mappings','one chosen\nvertex value and integer differences','it is a question until','six-factor Picard candidate','Derive the decay and compactness argument','Written results,\nbounded executable checks and native constructors remain distinct.','400 normalized substantive units','Theory402']:
    need(phrase in scope,'Scope marker missing: '+phrase)
for path,ref in INPUTS.items():need(pin(path)==ref,'Input changed during review')
report=dict(schema='Theory401OpeningRootInputsReview-v1',status='PASS-ADVISORY',automatic_promotions=0,authority_writes_performed=False,implementation=pin(str(Path(__file__).relative_to(R))),evidence=evidence,mathematical_scope=scope_ref,inputs=list(INPUTS.values()),same_active_enclosing_goal=True,actual_captured_baseline=True,current_preparation_tree_not_claimed_clean=True,total_units=400,protected_units=160,minimum_fraction='1/4',prospective_fraction='2/5',discovery_groups=200,discovery_consumer_pairs=968,source_consumers=211,literal_sources=46,supplemental_sources=29,six_factor_candidate_preserved_for=[66,73],manual_scope_review=['The anchored integral basis, full Krylov closure, and compact-equivariant heat obstruction are explicitly prospective tests with receiver and falsifier qualifications.','Original Work2, chain/cup, state/domain/clock, Hodge and the three other benchmark predicates are preserved; changed-carrier constructions cannot discharge original predicates.','Current K3 Chow projector and rank-18 result are consumed as producers; the actual kernel Ext obstruction is retained.','The complete source/discovery portfolio is required in addition to headline scope; routing supplies ownership and earns no substantive credit.'],remaining=['Frozen continuity routing and exact assignment reconstruction','Frozen blind seal and root blind adjudication','Root opening preview/adoption and actual installation'],campaign_opened=False,mathematical_research_credit=0)
out=D/'root-inputs-review-v1.json';need(not out.exists(),'Review already exists');out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(pin(str(out.relative_to(R)))))
