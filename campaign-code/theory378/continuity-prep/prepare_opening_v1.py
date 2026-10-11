"""Advisory opening scope; preserves all inherited mathematical evidence."""
from pathlib import Path
from hashlib import sha256
import json, subprocess, sys
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import research_commitments as rc

def pin(path):
 p=ROOT/path; b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,value):
 b=(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
 assert len(b)<100_000_000
 p=OUT/name
 if p.exists(): assert p.read_bytes()==b,'Refusing to rewrite frozen draft'
 else:p.write_bytes(b)
 return pin(str(p.relative_to(ROOT)))
base_path='planning/after-theory377/scope-v1.json'
pointer=json.loads((ROOT/'research-frontier-current.json').read_bytes())
s=json.loads((ROOT/base_path).read_bytes())
raw=(ROOT/rc.EVENTS).read_bytes(); events=[json.loads(x) for x in raw.splitlines()]
assert len(events)==1540 and events[-1]['event']=='change'
old_fields=['scope_id','opening_event_count','opening_prefix','campaign','campaign_index','baseline','campaign_baseline_requirement','execution_status','root_finalization_pending','successor_opened','operative_view']
s['historical_operational_metadata_before378']={k:s.get(k) for k in old_fields}
s.update(scope_id='theory378-complete-frontier-v1',campaign='Theory378',campaign_index=378,opening_event_count=1540,opening_prefix={'bytes':len(raw),'sha256':sha256(raw).hexdigest()},execution_status='Advisory complete opening scope; root adoption required before campaign execution.',root_finalization_pending=True,successor_opened=False,campaign_baseline_requirement='Root must pin the actual clean opening commit and frozen atlas/grammar/search/source versions before execution.')
s['proposed_clean_baseline_commit']=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
s['parent_complete_scope']=pin(base_path)
s['operative_view']=s['operative_binding_view']
s['accepted_discussion_supplements_for_theory378']=pointer['pending_discussion_supplements']
s['discussion_supplement_integration']={'opening_event':1540,'all_supplement_questions_and_tests_mandatory':True,'supplement_applies_to_existing_bindings':True,'does_not_replace_inherited_questions':True,'all_original_question_records_byte_semantics_preserved':True,'new_mathematical_claims':0,'new_broad_parents':0}
s['current_campaign_policy']=pointer['current_campaign_policy']
s['paper_to_execution_allocation']={
 'effort_unit':'One predeclared bounded substantive investigation/implementation work unit. Each unit is one named construction family with a concrete receiver, implementation attempt, changed-input probe, hostile guard test and documented receiver-local outcome; report actual agent effort separately where measured. Units are estimates, not elapsed time or independent mathematical examples.',
 'planned_primary_substantive_units':12,'additional_independent_review_units':3,'additional_root_cross_line_trajectory_units':1,'planned_substantive_units':16,'minimum_paper_to_execution_units':6,'planned_paper_to_execution_fraction':'3/8','required_minimum_fraction':'1/4','estimates':True,'administration_and_reading_only_credited':False,'concurrent_agents_counted_separately':True,'double_counting_allowed':False,
 'reconciliation':'Root reports each actual unit and outcome in the existing closure. If substantive work expands, preserve >=25% actual allocation by adding implementation units. No successful-promotion quota. Blocked implementation preserves its obligation and the remaining allocation is spent on its missing producer or another source mechanism.',
 'units':[
 {'id':'I1','lane':'integral-history','paper_to_execution':True,'family':'Integral/exterior source mechanism to marked cochain and higher-action checker','receiver':'Original marked poly/Work2 X3 and changed addressed maps','source_portfolio':'Quantitative filling correction and exterior Schreyer relations; select and pin exact source after blind freeze','success_boundary':'Reusable typed constructor/checker invocation with changed valid input and hostile coefficient/variance guard, or actual bounded failed implementation with retained producer.'},
 {'id':'I2','lane':'integral-history','paper_to_execution':True,'family':'Finite filtered source mechanism to thickness/minor checker','receiver':'Actual finite perfect filtered complex and condensed-perfectoid receiver','source_portfolio':'Finite Nygaard specialization and thickness-sensitive minors; select and pin exact source after blind freeze','success_boundary':'Guarded finite receiver computation and explicit obstruction to unlicensed tower/solid transfer.'},
 {'id':'I3','lane':'integral-history','paper_to_execution':False,'family':'Original rank2/rank3 maps, higher Laurent/partial attachments and full Work2 phase frontier'},
 {'id':'I4','lane':'integral-history','paper_to_execution':False,'family':'Full initialized Fold/EML/group histories, original operation and all assigned unfinished facets'},
 {'id':'A1','lane':'analytic','paper_to_execution':True,'family':'Source analytic mechanism to outward CDF/sampler or retained-chart kernel','receiver':'Actual declared Gamma/clock receiver with cutoff, precision, tolerance and observer','source_portfolio':'Source-backed positive transform/inversion, finite Gamma mixture and retained conditional mechanisms; select and pin exact source after blind freeze','success_boundary':'Callable guarded implementation on changed valid input with hostile domain/observer controls; retain score/TV/Fox-H obligations separately.'},
 {'id':'A2','lane':'analytic','paper_to_execution':True,'family':'Source entropy/state comparison mechanism to guarded checker on original or ancillary receiver','source_portfolio':'Declared source-backed entropy or semigroup regularity comparison with exact original state/reference/core guards; select and pin source after blind freeze','success_boundary':'Actual implementation attempt with changed valid receiver and hostile state/core guard, retaining unbounded and entangled debt.'},
 {'id':'A3','lane':'analytic','paper_to_execution':False,'family':'Quantitative clock errors, hard-selection uniqueness and declared Hilbert/Linfinity/cb observers'},
 {'id':'A4','lane':'analytic','paper_to_execution':False,'family':'Full metric/Jacobian/RDIC/Fox-H receiver frontier and all assigned unfinished facets'},
 {'id':'G1','lane':'geometry','paper_to_execution':True,'family':'Rational Hodge-map and ordered surface-cup contract to guarded executable checker','receiver':'CM15 same smooth projective surface, Work2/poly cochains and object-per-dimension retained structure','source_portfolio':'Pinned CM Hodge paper lem:weight-one-maps and prop:surface-switch in accepted supplement','success_boundary':'Actual implementation tests rationality/cochain/Hodge/CM/cup inputs; no synthetic projective surface or promotion from a bare complex period. A callable checker is not automatically a native constructor.'},
 {'id':'G2','lane':'geometry','paper_to_execution':True,'family':'Source Hodge or categorical retained-structure mechanism to reusable exact map/kernel checker','source_portfolio':'CM15 same-surface rational H1 realization or rank-eleven categorical jet/response source; select and pin exact source after blind freeze','success_boundary':'Actual implementation attempt on retained structures with changed input and hostile guard; preserve surface realization, exceptional cycles/integral gluing, original response and full supplement.'},
 {'id':'G3','lane':'geometry','paper_to_execution':False,'family':'Cubic nonplane surfaces/marked residuals and CM19 new correspondences/proper CH2 seed'},
 {'id':'G4','lane':'geometry','paper_to_execution':False,'family':'Categorical jet/response, retained choices and all assigned unfinished facets'}]}
s['campaign_success_criteria']=s['campaign_success_criteria']+['Consume the accepted event1540 CM15 Work2/object H1 producer question under its existing four bindings and five parents, preserving the actual surface, rational Hodge, ordered cup, mixed receiver, and twelve-cycle/integral gluing guards.','Reconcile at least25% actual substantive effort for paper-to-execution; distinguish native composition, separately callable guarded checker and written result.']
s['campaign_hostile_controls']=s['campaign_hostile_controls']+json.loads((ROOT/pointer['pending_discussion_supplements'][0]['path']).read_bytes())['hostile_controls']
s['complete_scope_rule']='All63 pending parents,557 operative facets,2298 bindings,5307 historical context occurrences,46 literal source actions,86 completed local inputs and the event1540 supplement are retained. Execution ordering never drops a question; completed local inputs do not close broader parents.'
rc.validate_scope(events,s,raw)
base=json.loads((ROOT/base_path).read_bytes())
assert s['questions']==base['questions']
view=json.loads((ROOT/s['operative_binding_view']['path']).read_bytes())
assert len(view['operative_pairs'])==2298 and len({x[1] for x in view['operative_pairs']})==557 and len(view['completed_local_pairs'])==86
sup=json.loads((ROOT/pointer['pending_discussion_supplements'][0]['path']).read_bytes())
assert all([x['commitment_id'],x['facet_id']] in view['operative_pairs'] for x in sup['existing_bindings'])
assert set(sup['cross_line_parent_ids'])<=set(s['must_attempt_commitment_ids'])
ref=write('opening-scope-draft-v2.json',s)
print(json.dumps(ref,sort_keys=True))
