"""Prospective bounded runtime review. New service execution needs root release."""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse
import contextlib
import importlib
import io
import json
import sys
import time

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT))
def digest(path):return sha256(path.read_bytes()).hexdigest()
def write(name,value):(OUT/name).write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
def read(name):return json.loads((OUT/name).read_text())
PORTS={
 'gamma':('gamma-tilted-observer-and-finite-ancilla','Theory357GammaReceiverInput','Theory357GammaReceiverConstruction'),
 'diffuse':('actual-diffuse-commutator-gamma','Theory357DiffuseGammaInput','Theory357DiffuseGammaConstruction'),
 'cases':('named-cross-lineage-construction','Theory357NamedCaseInput','Theory357NamedCaseConstruction'),
 'computation':('eml-fold-native-construction','Theory357EMLFoldInput','Theory357EMLFoldConstruction'),
}

def prepare():
 """Fixtures are literal input descriptions; no receiver constructors execute."""
 freeze=OUT/'runtime-preparation.json'
 if freeze.exists():raise ValueError('prospective runtime input packet already frozen')
 prospective=read('runtime-prospective-queries.json');valid=[];controls=[]
 for family in PORTS:
  module=importlib.import_module('theory357_'+family)
  if family=='cases':selectors=list(module.PROFILES)
  elif family=='diffuse':selectors=[None]
  else:selectors=list(module.MODES)
  for selector in selectors:
   packet=module.fixture() if selector is None else module.fixture(selector)
   valid.append(dict(id='runtime-357-'+family+'-'+str(selector or 'actual'),family=family,
                     input_sort=module.INPUT_SORT,output_sort=module.OUTPUT_SORT,packet=packet))
  base=module.fixture()
  for label,value in [('false',False),('one',1),('string','0'),('none',None),('absent','REMOVE')]:
   packet=deepcopy(base)
   if value=='REMOVE':packet.pop('automatic_promotions')
   else:packet['automatic_promotions']=value
   controls.append(dict(id='runtime-hostile-'+family+'-promotion-'+label,family=family,
                        input_sort=module.INPUT_SORT,packet=packet,expected='rejected'))
  changes={
   'gamma':[('coefficient','Q'),('law','source-card-law')],
   'diffuse':[('trace','unnormalized matrix trace'),('domain','all L2 without maximal-domain guard'),('coefficient','Q')],
   'cases':[('coefficient','Q'),('receiver','source-card receiver')],
   'computation':[('source_card_cast',True),('schema','SourceMetadata-v1')],
  }[family]
  for key,value in changes:
   packet=deepcopy(base);packet[key]=value
   controls.append(dict(id='runtime-hostile-'+family+'-'+key,family=family,
                        input_sort=module.INPUT_SORT,packet=packet,expected='rejected'))
 for family in ('geometry','computation'):
  module=importlib.import_module('theory356_'+family)
  for selector in module.MODES:
   valid.append(dict(id='runtime-356-'+family+'-'+selector,family='old-'+family,
                     input_sort=module.INPUT_SORT,output_sort=module.OUTPUT_SORT,packet=module.fixture(selector)))
 old=importlib.import_module('theory342_pole')
 controls.append(dict(id='runtime-hostile-inherited-forcing-chart',family='forcing',
                      input_sort='AbelForcingCovarianceInput',packet=old.fixture('chart-isometry'),expected='rejected'))
 write('runtime-preparation.json',dict(schema='Theory357RuntimeInputFreeze-v1',
  prospective_query_sha256=digest(OUT/'runtime-prospective-queries.json'),
  fixtures_only=True,new_services_executed=False,automatic_promotions=0,
  no_first_origin_credit=True,valid=valid,controls=controls,
  preactivation_pins={p:digest(ROOT/p) for p in [
   'apoly/theory357_services.py','apoly/theory357_interfaces.py',
   'apoly/theory357_live_search_current.py','apoly/theory357_policy.py',
   'apoly/theory357_cases.py','apoly/theory357_gamma.py','apoly/theory357_diffuse.py',
   'apoly/theory357_computation.py','search-current.json']}))
 print(json.dumps({'prepared_valid_modes':len(valid),'prospective_hostile_controls':len(controls),
                   'new_services_executed':False,'packet_sha256':digest(freeze)}))

def semantic_result(row,value):
 assert value['accepted'] is True and type(value['automatic_promotions']) is int and value['automatic_promotions']==0
 result=value['analysis']['result']
 assert result['output_sort']==row['output_sort'] and type(result['automatic_promotions']) is int and result['automatic_promotions']==0
 assert result.get('authority') and row['output_sort'] in read('runtime-prospective-queries.json')['required_new_output_sorts'] or row['family'].startswith('old-')
 family=row['family']
 if family=='gamma':
  c=result['construction'];mode=row['packet']['mode']
  if mode=='finite-ancilla':
   size=81*row['packet']['ancilla'];real=F(0);imag=F(0)
   for i,j,pair in c['rho']:
    if i==j:real+=F(pair[0]);imag+=F(pair[1])
   assert real/size==1 and imag==0 and c['trace']=='Tr/'+str(size)
   assert c['infinite_ancilla_supplied'] is False
  elif mode=='semigroup-difference':assert c['exact_polynomial_checked'] and not c['analytic_norm_equivalence_supplied']
  else:assert c['finite_atom_cast'] is False and c['positive_heat_FoxH_supplied'] is False and c['weak_convergence_guard']=='tightness plus discrepancy->0'
 elif family=='diffuse':
  c=result['construction'];a,x=map(F,(row['packet']['a'],row['packet']['x']))
  assert F(c['gap_squared'])==x**4+a*a and len(c['matrix_unit_actions'])==4
  assert c['maximal_domain']==row['packet']['domain'] and c['carrier']==row['packet']['trace']
  assert not c['multiplier_heat_identified_with_commutator_heat']
 elif family=='cases':
  assert result['case']==row['packet']['case'] and result['construction']
  assert not result['generic_source_cast'] and not result['universal_benchmark_discharge']
  if result['case']=='gale':assert result['construction']['map_degree']==16
  if result['case']=='integral-thimble':assert result['construction']['cone_boundary_equals_sphere'] and not result['construction']['fiberwise_filler']
  if result['case']=='primitive-cm':
   c=result['construction']
   assert all(c['eigenchecks']) and c['top_wedge_equals_determinant'] and c['nonzero_period_factor']
   assert c['rational_component_rank']==4 and c['output_codimension']==2
   assert c['entire_cohomology_route_agreement'] and 'notanexoticcycle' in c['nonclaims']
   assert c['formal_invariant_companion']['not_substituted_for_actual_principal_theta']
  if result['case']=='cutoff-spectral-mellin':
   c=result['construction'];h=F(c['gap_squared'])
   assert h==17 and F(c['uniform_gap'])==1 and len(c['conditional_expectation'])==4
   assert c['mellin_convergence']=='Re(s)<0' and c['branch']=='positive real logarithm of H_Q'
   assert c['fixed_zero_sector']=='retained E_A; Mellin applied only to F_t-E_A'
   assert c['integer_mellin_values']=={'-1':'1/17','-2':'1/289','-3':'2/4913','-4':'6/83521'}
   assert not c['positive_heat_FoxH_supplied'] and not c['full_forcing_supplied']
 elif family=='computation':
  assert result['mode']==row['packet']['mode'] and result['source_card_cast'] is False
  assert result['analysis']
  if result['mode']=='raw-jet':assert result['analysis']['macro_derivative_substitutions']==0
  if result['mode']=='activation-reconstruction':assert result['analysis']['macro_value_substitutions']==0 and not result['analysis']['complex_branch_extension']
 return result

def execute():
 import theory357_services as services
 if services.DEPENDENCY_SHA=='PENDING':raise ValueError('root activation required before actual service execution')
 config=json.loads((ROOT/'search-current.json').read_text())
 if config['backend']!='theory357_live_search_current' or config['data']['atlas']!='atlas-deltas/theory357/atlas/manifest.json':
  raise ValueError('root publication of current Theory357 data required')
 preparation=read('runtime-preparation.json');prospective=read('runtime-prospective-queries.json')
 assert preparation['prospective_query_sha256']==digest(OUT/'runtime-prospective-queries.json')
 services.verify()
 import theory357_interfaces as interfaces
 expected=set(prospective['required_new_output_sorts'])
 assert {x[2] for x in interfaces.SPECS}==expected
 # Exact declared names are resolved at activation; the sort questions and
 # literal packets above remain frozen independently of draft naming.
 actual={spec[1]:(spec[0],spec[2]) for spec in interfaces.SPECS}
 import theory357_policy as policy
 policy_receipt=policy.verify();assert policy_receipt['all_mathematical_pins_preserved']
 import theory357_live_search_current as backend
 logs=[];started=time.monotonic()
 def run_batch(rows):
  given=[dict(id=row['id'],type=row['input_sort'],value=row['packet']) for row in rows]
  live=backend.AtlasObjectBoundSearch(given=given,use_catalogue=False,config=config['data'])
  try:
   for row in rows:
    family=row['family']
    name=actual[row['input_sort']][0] if family in PORTS else {'old-geometry':'named-geometric-producer','old-computation':'finite-computation-component','forcing':'forcing-covariance'}[family]
    request=row.get('published_request',dict(interface=name,inputs=[row['id']]))
    assert request==dict(interface=name,inputs=[row['id']])
    envelope=live.propose(request,max_steps=1)
    assert envelope['translation']['status']=='bound' and envelope['generic_record_to_port_binding'] is False
    independently_bound_goal=live.native.bind(name,[row['id']]).to_dict()
    goal=row.get('published_goal',independently_bound_goal)
    assert goal==independently_bound_goal
    result=live.run(envelope,goal=goal,reviewer='Theory357 independent skeptical runtime review',
                    evidence='frozen literal receiver packet '+row['id'],checker_budget=1)
    assert result['automatic_promotions']==0 and result['checker_calls']==1
    if row.get('expected')=='rejected':
     assert result['certificate'] is None and result['result'] is None and result['events'][0]['result']['status']=='rejected',row['id']
    else:
     assert result['status']=='constructed',row['id'];semantic_result(row,result['result'])
    logs.append(dict(id=row['id'],input_sort=row['input_sort'],interface=name,execution=result,
                     published_binding=row.get('published_binding')))
    write('runtime-native-executions.json',logs)
    print(json.dumps({'native_probe':row['id'],'status':result['status']}),flush=True)
   # Native output certificates are not admitted as raw source inputs.
   from theory261_search import ObjectRegistry
   for sort in expected:
    try:ObjectRegistry([dict(id='unreviewed-certificate',type=sort,value={'source_card':'metadata'})],extra_raw_types=live.native.registry.raw_types)
    except ValueError:pass
    else:raise AssertionError('native output admitted as unverified raw input '+sort)
   if rows and rows[0].get('expected') is None:
    row=rows[0];name=actual[row['input_sort']][0];e=live.propose(dict(interface=name,inputs=[row['id']]),max_steps=1)
    z=live.run(e,goal=live.native.bind(name,[row['id']]).to_dict(),reviewer='independent budget guard',evidence='zero budget hostile control',checker_budget=0)
    assert z['status']=='budget-stop' and z['checker_calls']==0 and z['certificate'] is None
  finally:live.close()
 supplement=read('runtime-supplement-prospective.json')
 assert supplement['original_preparation_unchanged_sha256']==digest(OUT/'runtime-preparation.json')
 for row in supplement['valid']:
  for ref in row['binding_refs'].values():assert digest(ROOT/ref['path'])==ref['sha256']
 run_batch(preparation['valid']+supplement['valid'])
 run_batch(preparation['controls'])
 # Actual maintained default CLI dispatch, within this installed interpreter.
 import theory357_search as cli
 queries=[];selected_card=None
 for question in prospective['queries']:
  output=io.StringIO();error=io.StringIO()
  with contextlib.redirect_stdout(output),contextlib.redirect_stderr(error):status=cli.main(['query',question,'--limit','4'])
  assert status==0,error.getvalue();packet=json.loads(output.getvalue())
  assert packet['backend']=='theory357_live_search_current' and not packet['atlas_mutated']
  source=packet['result'];fed=source['literature_candidates'];bindings=source['current_manual_receiver_bindings']
  assert fed['automatic_promotions']==0 and fed['native_checker_calls']==0 and not fed['composable'] and not fed['no_path_claimed']
  assert {r['library'] for r in fed['libraries']}=={'literature/september-2026','literature/october-2026-high-value'}
  assert bindings['registry_record_count']>0 and not bindings['query_executes_constructors'] and not bindings['native_input_inferred_from_question']
  cards=[c for lib in fed['libraries'] for c in lib['mechanisms']['matches']]
  for card in cards:
   assert not card['composable'] and not card['input_objects_supplied'] and not card['record_to_port_binding']
  if cards and selected_card is None:selected_card=cards[0]
  if question=='2609.16345':
   mechanisms={c['mechanism_id'] for c in cards if c['paper_id'].startswith('2609.16345')}
   assert len(mechanisms)>1,'actual multi-mechanism paper retrieval collapsed'
  queries.append(dict(question=question,result=packet))
  write('runtime-default-query-results.json',queries)
  print(json.dumps({'default_query':question,'mechanism_cards':len(cards),'manual_bindings':len(bindings['matches'])}),flush=True)
 assert selected_card is not None
 card_controls=[]
 for family in PORTS:
  base=next(r for r in preparation['valid'] if r['family']==family)
  card_controls.append(dict(id='runtime-source-card-'+family,family=family,input_sort=base['input_sort'],packet=selected_card,expected='rejected'))
 run_batch(card_controls)
 records,registry_manifest=importlib.import_module('theory357_adjudication').records()
 assert records and all(r['adjudicated_by']=='root' and type(r['automatic_promotions']) is int and r['automatic_promotions']==0 for r in records)
 # Execute the actual published input/request/goal triples. Compare packets
 # against the prospective literal freeze, so a title or source card cannot
 # silently become an operand after publication.
 published_rows=[]
 frozen_new=[r for r in preparation['valid']+supplement['valid'] if r['family'] in PORTS]
 pin_map={p['path']:p['sha256'] for p in registry_manifest['pins']}
 family_by_sort={sort:family for family,(_,sort,_) in PORTS.items()}
 for record in records:
  binding=record['native_binding'];paths={k:binding[k] for k in ('input_path','request_path','goal_path')}
  for path in paths.values():assert digest(ROOT/path)==pin_map[path]
  inputs=json.loads((ROOT/paths['input_path']).read_text())
  request=json.loads((ROOT/paths['request_path']).read_text());goal=json.loads((ROOT/paths['goal_path']).read_text())
  assert len(inputs)==1 and set(inputs[0])=={'id','type','value'}
  given=inputs[0];assert given['type']==binding['input_sort']
  assert actual[given['type']]==(binding['interface'],binding['output_sort'])
  family=family_by_sort[given['type']]
  matching=[r for r in frozen_new if r['family']==family and r['packet']==given['value']]
  assert len(matching)==1,'published packet is not a unique frozen literal receiver '+record['id']
  published_rows.append(dict(id=given['id'],family=family,input_sort=given['type'],output_sort=binding['output_sort'],
      packet=given['value'],published_request=request,published_goal=goal,published_binding=record['id']))
 assert {r['family'] for r in published_rows}==set(PORTS)
 assert len(published_rows)==len(frozen_new) and len({r['id'] for r in published_rows})==len(published_rows)
 run_batch(published_rows)
 manifest=json.loads((ROOT/'theory357-runtime-dependencies.json').read_text())
 for pin in manifest['pins']:assert digest(ROOT/pin['path'])==pin['sha256']
 write('runtime-review.json',dict(schema='Theory357SkepticalRuntimeReview-v1',status='PASS',
  automatic_promotions=0,source_cards_promoted=0,mathematical_promotion_authorized=False,
  prospective_query_sha256=digest(OUT/'runtime-prospective-queries.json'),preparation_sha256=digest(OUT/'runtime-preparation.json'),
  actual_output_sorts=sorted(expected),native_execution_count=len(logs),
  valid_count=len(preparation['valid'])+len(supplement['valid']),original_frozen_valid_count=len(preparation['valid']),
  supplemental_prospective_cases_sha256=digest(OUT/'runtime-supplement-prospective.json'),
  hostile_count=len(preparation['controls'])+len(card_controls),
  existing_forcing_rejection_preserved=True,old356_modes_executed=9,
  policy_occurrence_bridge=policy_receipt,default_queries=len(queries),
  manual_bindings_count=len(records),manual_records=records,
  manual_binding_triples_executed=len(published_rows),manual_registry_manifest_sha256=digest(ROOT/'adjudication/theory357/manifest.json'),
  runtime_manifest_sha256=digest(ROOT/'theory357-runtime-dependencies.json'),
  source_integrity_rechecked=True,seconds=time.monotonic()-started,
  limits='Actual finite/typed native computations and guarded partial analytic construction views; written mathematics remains subject to root adjudication. No first-origin discovery claim.'))
 print(json.dumps({'review':'PASS','executions':len(logs),'queries':len(queries)}))

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--prepare',action='store_true');parser.add_argument('--execute',action='store_true')
 args=parser.parse_args()
 if args.prepare==args.execute:raise ValueError('choose exactly one preparation or released execution phase')
 prepare() if args.prepare else execute()
