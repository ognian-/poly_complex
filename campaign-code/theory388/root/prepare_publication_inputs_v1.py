"""Root publication choices; requires complete receiver and successor adoption."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory388/';B=D+'root/'
sys.path.insert(0,str(R/D/'publication-prep'))
from input_versions_v1 import ROLE_STEMS
from campaign_context_v1 import load_capture
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x,raw=False):
 b=x.encode() if raw else (json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert len(b)<100_000_000
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
selection=B+'selected-records-input-v2.json'
records=read(selection)['records'];groups=read(B+'work-groups-families-v1.json')
coverage=read(B+'complete-receiver-coverage-v1.json')
assert coverage['root_adjudicated'] and coverage['bindings']==2290
portfolio=read(B+'successor-test-portfolio-v1.json');assert portfolio['root_adjudicated']
binding_review=read(D+'review-publication/local-binding-closure-review-v1.json')
assert binding_review['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX' and binding_review['new_whole_binding_closures']==0
registry=read('atlas-deltas/theory388/checked-source-services-v1.json')
assert len(registry['services'])==155 and registry['root_adjudicated']
capture=load_capture()
rows=[
 ('integral primary',24,8,D+'integral-history/effort-accounting-v1.json','Root caps10 claimed paper units at8, excluding context-only higher-weight/polygraph attribution'),
 ('analytic primary','45/2','25/2',D+'analytic/effort-v1.json','Declared changed law, source and receiver implementation'),
 ('geometry primary',24,6,D+'geometry/effort-and-successor-v1.json','Root caps11 claimed units at6 for actual source-guided geometry/algorithm implementation; independent CM lattice computations and guard-only attribution excluded'),
 ('integral independent reconstruction',16,4,D+'review-integral/effort-accounting-v1.json','Root caps6 at4: corrected Borel, strict Schreyer, actual cochain and signature-aware curvature implementation; guard-only comparison excluded'),
 ('analytic independent reconstruction','27/2',7,D+'review-analytic/effort-v1.json','Root caps9.5 at7 for adaptive-domain repair, actual jump-tail and law/transform implementations; reading/guard-only portions excluded'),
 ('geometry independent reconstruction',16,3,D+'review-geometry/effort-v1.json','Root caps7 at3 for literal finite phase, Hermitian and Stachowiak/period mechanisms; K3 source rereading and independent lattice reconstruction not credited as paper execution'),
 ('root mathematics',18,4,B+'root-effort-v1.json','Only constrained positive Schur and signature-aware Nomizu/Ricci adaptations receive source credit'),
 ('fresh blind benchmark and surprise',3,0,D+'blind/seal-v1.json','Bounded sentinels and rounding obstruction; no literature credit'),
 ('runtime and trajectory',6,0,D+'review-runtime/effort-v1.json','Changed contracts and actual typed evaluation; no literature credit'),
 ('independent integration audit',3,0,D+'review-publication/effort-v1.json','Source-to-record distinctions and literal receiver authority checks; no paper implementation credit'),
 ('literal missing-producer investigations',6,0,D+'continuity-review/summary-v3.json','Prospective availability investigations; no construction or paper credit'),
 ('complete successor research planning',3,0,D+'successor-review/summary-v1.json','Concrete changed mathematical tests; no paper credit')]
put(B+'root-effort-v1.json',dict(schema='Theory388RootSubstantiveEffort-v1',estimated_total=18,estimated_paper_implementation=4,
 unit='Retrospective substantive task unit, not wall-clock measurement or evidence/sample count',
 allocation=[['constrained optimum constructor',4,2],['actual cube and composition',3,0],['CM11 cocycle and coefficient complex',3,0],['signed projectors',2,0],['Lean kernel',1,0],['positive/Lorentz Nomizu and Ricci-flow adaptation',3,2],['finite-cover heat and corrected source inequality reconstruction',2,0]],
 excluded=['source reading alone','queries','admin and publication files','unchanged replays','companion evidence as independent samples'],automatic_promotions=0))
total=sum(Fraction(str(n)) for _,n,_,_,_ in rows);protected=sum(Fraction(str(n)) for _,_,n,_,_ in rows)
assert protected/total>=Fraction(1,4)
put(B+'paper-execution-effort-v1.json',dict(schema='Theory388SubstantiveEffortReconciliation-v1',status='PASS',root_adjudicated=True,automatic_promotions=0,
 minimum_fraction='1/4',protected_fraction=str(protected/total),protected_implementation_units=str(protected),total_substantive_units=str(total),
 method='Retrospective estimated substantive task units, not measured wall time, unique papers or independent experiments. Generation, reading alone and administration excluded.',
 rows=[dict(lane=l,total_units=str(n),protected_units=str(p),evidence=pin(e),conversion=w) for l,n,p,e,w in rows],
 first_origin_claim=False,native_source_additions=0,written_callable_and_local_composition_distinct=True))
phases=['root/prospective-questions-v1.json','root/source-mechanism-read-v1.json','root/chain-optimization-v1.json','root/nilmanifold-prospective-v1.json','root/nilmanifold-source-read-v1.json','root/nilmanifold-freeze-v1.json','integral-history/prospective-scope-v1.json','integral-history/source-exact-reads-v1.json.gz','integral-history/per-source-action-results-v2.json','analytic/prospective-questions-v1.json','analytic/source-read-pins-v1.json','analytic/source-action-applications-v1.json','geometry/prospective-scope-v1.json','geometry/source-read-spans-v1.txt','geometry/source-action-results-v1.json']
source=dict(literal_source_actions=46,paper_execution_effort_receipt=B+'paper-execution-effort-v1.json',phase_evidence=[pin(D+p) for p in phases],
 after_feedback_retained=True,source_before_constructor_qualification='Fresh blind seal precedes conditioned exposure. Pinned questions, source reads, actual probes and review feedback retain chronology. A later source association is not first-origin evidence.',
 source_review_packets=coverage['source_action_reviews'],current_receiver_coverage=pin(B+'complete-receiver-coverage-v1.json'),
 source_association_classification=pin(B+'source-association-classification-v1.json'),coverage_field_precedence=pin(B+'coverage-field-precedence-v1.json'),
 source_actions_completed_whole=0,native_source_additions=0,
 local_typed_compositions='Euler/Beta/final reciprocal interval program and polar Gamma-half/Stein program; supplied chain optimizer and actual CM11 producer are separately callable. Finite-cover evolving heat relation is written mathematics.')
halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=capture['hard_gates'],hard_gates_closed=0,original_ASTs_unchanged=True,
 blind_native_no_path_bound='Fresh blind native initialization stopped for resources: inconclusive. Typed sentinels preserve all15 hard gates; no universal absence theorem.',
 conditioned=[pin(D+'review-'+x+'/review-v1.json') for x in ['integral','analytic','geometry']],root_conclusions=[
 'Hodge: actual whole-order CM11 norm/polarization span enlarges the recipe by243; degree5 and order-five equivariance remain. A3(3,2,1) integral block hasrank760. K3 source Extbound passes but prescribed algebraicCliffordp ismissing; CM15 commoncover/H1 and actualoutside-familycycles remain.',
 'Categorical Kahler: explicit resonant doublecovers and lowerMC slots; actual reducible nonseparating theta stabilitywall and proper supportedRees specialization. Complete diskcounts, orientations, quiltresponse and marked/unmarked targetcomparison remain.',
 'Discrete Lie: integral Heisenbergbar3cycle, actualvaryingmetric, Ricciflow and changed-scale finitecover heatidentity. Original Work2commutator map fails; full buildingboundary/arithmeticity and original generatortransport remain.',
 'Condensed perfectoid: perfect-scalar tensor/Roos exchange on specified solidpro-system hascontractible exchangecone, distinctfromoriginalnonzerocomparisoncone. ActualAinfbasechange and analyticcompletion remainmissing.'])
put(B+'record-assembly-input-v1.json',dict(**groups,source_context=source,halo=halo))
put(B+'publication-contract-v1.json',dict(record_count=len(records),coordinate_count=len(read(B+'coordinate-specs-v1.json')['coordinates']),work_count=len(groups['work_groups']),
 first_work_number=42033,new_checked_services=21,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,current_historical_pending_records=245,current_locally_completed_historical_questions=1,
 root_adjudicated=True,automatic_promotions=0,coverage_field_precedence=pin(B+'coverage-field-precedence-v1.json')))
put(B+'local-binding-completion-v1.json',dict(schema='Theory388RootLocalBindingCompletion-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
 record_ids=[],completed_bindings=[],new_whole_binding_closures=0,full_parent_closed=False,remaining_broader_questions_retained=True,
 old_completed_inputs=94,new_completed_inputs=94,prospective_binding_investigations=2290,independent_binding_experiments=0,
 successor_operative_bindings=2290,successor_operative_facets=556,broad_parents_pending=63,historical_contexts_preserved=5307,
 reason='The62 bounded clauses are completed inputs. Exact bounded missing-producer investigations are substantive prospective attempts; they do not execute or close every original literal guard.',
 independent_review=pin(D+'review-publication/local-binding-closure-review-v1.json'),evidence=[pin(D+'review-publication/local-binding-closure-review-v1.json'),pin(B+'complete-receiver-coverage-v1.json')]))
put(B+'continuity-change-reason-v1.txt','Theory388 adds62 reviewed scoped results acrossall57inherited tests, exact Work2wallprofiles, globallyoptimal chainsections and a noncomposition obstruction, actual CM11orderlattices/order-fivechoicecocycle, correlatedIto transport and Heisenbergfinite-cover Ricciflow. All2290originalbindings receive exact prospective missing-producer investigations, with original questions recovered where old triage used bare facet IDs. All46sourceactions remain guarded and all63parents pending.\n',raw=True)
put(B+'successor-primary-frontier-v1.txt','Construct actual composition and descent maps using the new operands: correct composed optimal chain sections on originalcells; test Work2 wallattachments and higherhistory maps; build Heisenbergbarorientation and normalized finitecoverheat/entropy comparisons; seek a nonhomomorphicCM11curve outside the entire order lattice with marked degree/descent, and construct the prescribed K3algebraicMukai component. Preserve original Gamma/RDIC globalstate/core/force and every other inherited source/benchmark question. Execute the complete successor portfolio and all2290operative bindings/46sourceactions; treat new proofs asinputs and require an actualmap at each receiver.\n',raw=True)
versions={k:1 for k in ROLE_STEMS};versions.update(selected_records=2,reviewed_mathematics=3)
put(B+'input-versions-v1.json',dict(schema='Theory388RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,
 inputs={k:pin(B+stem+'-v'+str(versions[k])+'.json') for k,stem in ROLE_STEMS.items()}))
print(json.dumps(dict(status='ROOT-PUBLICATION-INPUTS-READY',records=len(records),services=155,paper_fraction=str(protected/total),successor_tests=len(portfolio['tests']))))
