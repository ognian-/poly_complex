"""Lossless public receipt qualification and independent advisory sealing."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip,importlib.util,json
R=Path.cwd();D=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def put(p,x):
 b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
v1=read(D/'public-review-v1.json');assert v1['status']=='PASS'
v2=deepcopy(v1);v2['schema']='Theory415ActualCurrentPublicReview-v2'
v2['unqualified_actual_review']=pin(D/'public-review-v1.json')
for row in v2['native_invocations']:
 if row['name']=='Euler-changed-delegation':
  actual=read(row['output']['path'])['result']['result']['result']['result']
  assert actual['sort']=='DirichletInterval388' and actual['arithmetic_nodes']==len(actual['trace'])
  row['primitive_costs_reported']={'arithmetic_nodes':actual['arithmetic_nodes']}
  row['primitive_costs_complete']=False
  row['cost_qualification']='Source-machine and recorder counters are inapplicable to this Euler receiver. Its output reports arithmetic nodes; underlying interval arithmetic primitive cost is not fully measured.'
v2['cost_qualification_only']={'execution_receipts_changed':False,'commands_or_results_rerun':False,'native_counts_changed':False,'reason':'Omit inapplicable zero recorder/source counters from the Euler observation; retain its actual reported222 arithmetic nodes without claiming complete primitive costs.'}
put(D/'public-review-v2.json',v2)
path=R/'campaign-code/theory415/publication-engineering/finish_campaign_v6.py'
spec=importlib.util.spec_from_file_location('independent_public_shape415',path);F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
publication=F.read('theory415-scoped-math-publication-v1.json')
services=F.read('campaign-code/theory415/root/candidate-service-contracts-v1.json')['services']
counts=F.public_review_counts(v2,{s['id']for s in services},publication)
adoption=F.load_adoption(F.read,F.pin);runtime=F.read(adoption['roles']['runtime']['path']);native=F.read(adoption['roles']['native']['path'])
projected=F.runtime_with_native_counts(runtime,native,v2,F.load_capture(),adoption)
F.checked_pin_tree(v2)
put(D/'closure-shape-validation-v1.json',dict(schema='Theory415ActualPublicClosureShapeValidation-v1',status='PASS',review=pin(D/'public-review-v2.json'),implementation=pin(path),public_counts=counts,native_counts={k:projected[k]for k in ['inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union','new_native_rules','new_native_interfaces']},all_review_input_output_pins_checked=True,root_public_receipt_written=False,automatic_promotions=0))
put(D/'effort-v1.json',dict(schema='Theory415ActualPublicValidationEffort-v1',status='RETROSPECTIVE',new_substantive_research_or_receiver_implementation_units=0,paper_to_execution_units=0,protected_source_implementation_units=0,prepublication_review_units_already_counted=50,additional_work_performed=['Prepared and executed the first activated public-route validation harness.','Preserved actual command/input/output receipts and compared installed records/qualifications with already-adjudicated inputs.','Qualified displayed cost categories and checked closure receipt compatibility.'],classification='Routine activation validation, administrative harness/receipt implementation and integrity comparison; no new mathematical receiver, source application, construction or guard was developed. No new defect or research result emerged from these public runs.',repeated_private_arithmetic_is_not_new_substantive_credit=True,ordinary_validation_and_serialization_excluded=True,automatic_promotions=0))
receipts=list((D/'outputs-v1').glob('*-receipt.json'));assert len(receipts)==54
for p in receipts:
 x=read(p);assert x['passed']is True and x['returncode']==x['expected_returncode']
 for k in ('output','stderr'):assert pin(x[k]['path'])==x[k]
assert pin('theory415-search-current-v1.json')==v2['current_configuration'] and pin('theory415-search-manual-v1.md')==v2['current_manual']
assert(R/'search-current.json').read_bytes()==(R/'theory415-search-current-v1.json').read_bytes()
assert(R/'search-manual.md').read_bytes()==(R/'theory415-search-manual-v1.md').read_bytes()
advisory=dict(schema='Theory415IndependentActualPublicAdvisory-v1',status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,public_review=pin(D/'public-review-v2.json'),raw_actual_review=pin(D/'public-review-v1.json'),closure_shape_validation=pin(D/'closure-shape-validation-v1.json'),current_field_review=pin(D/'current-fields-review-v1.json'),effort=pin(D/'effort-v1.json'),actual_distinct_subprocess_commands=54,literal_manual_commands=20,checked_service_invocations=24,new_checked_services_successfully_executed=7,native_planning_and_execution_invocations=16,actual_native_checker_callbacks=15,RecorderPrincipal_callbacks=12,Euler_callbacks=3,Source_interface_checker_callbacks=0,current_selected_rows_and_guards_checked=89,mandatory_current_qualifications_checked=96,reviewed_library=v2['reviewed_library'],recommended_root_public_receipt='campaign-code/theory415/root/public-validation/review-v1.json',root_should_adopt_exact_public_review_v2=True,primary_bytes_changed=False,sealed_prepublication_review_changed=False,global_aliases_or_admissions_mutated=False,live_policy_view='../poly_complex-theory415-search-view',conditions=['Root must adopt the exact actual review; this independent packet does not perform root or campaign closure.','Receipt categories overlap;54 actual subprocesses are not20+24+16 separate samples.','15 actual native callbacks here are a distinct public test suite, not additions to private17 or trajectory48 measurements.','Source interface delegation has explicit empty supplied inputs and an absent requested receiver; its empty result is not a global mathematical no-path claim.','The local recorder budget7 stops at6 actual completed transitions; the output preserves that honest partial.','Failed principal-attempt counts and nonbinary primitive costs are not completely instrumented; Euler222 arithmetic nodes are not222 elementary hardware operations.','Corpus/ranker/history recipes and repeated arithmetic are operational validation, not paper-to-execution or new theorem credit.'])
put(D/'advisory-review-v1.json',advisory)
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json']
assert all(x['bytes']<100000000 for x in files)
put(D/'seal-v1.json',dict(schema='Theory415IndependentActualPublicSeal-v1',status='SEALED-ADVISORY',file_count=len(files),files=files,all_files_below_100MB=True,automatic_promotions=0,root_adjudicated=False))
print(json.dumps(dict(advisory=pin(D/'advisory-review-v1.json'),public_review=pin(D/'public-review-v2.json'),seal=pin(D/'seal-v1.json')),indent=2))
