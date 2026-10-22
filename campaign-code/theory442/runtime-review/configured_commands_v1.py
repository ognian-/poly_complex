"""Independent bounded configured-route tests; writes only runtime-review/."""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import hashlib,json,os,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
CONFIG='theory442-search-current-v1.json';MANUAL='theory442-search-manual-v1.md'
OUT=HERE/'configured-runs-v1'
NEW=json.loads((ROOT/'campaign-code/theory442/root/selected-records-v1.json').read_text())['records']
QUALS=json.loads((ROOT/'campaign-code/theory442/root/receiver-qualifications-v1.json').read_text())['qualifications']
SERVICES=json.loads((ROOT/'campaign-code/theory442/root/selected-services-v1.json').read_text())['services']

def pin(path):
 p=ROOT/path;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,value):
 p=OUT/name;p.write_text(json.dumps(value,indent=2)+'\n');return pin(p)
def command(label,argv,expected=0):
 cfg,manual=pin(CONFIG),pin(MANUAL);start=time.monotonic()
 p=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=360,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 stdout=OUT/(label+'.stdout.json');stderr=OUT/(label+'.stderr.txt');stdout.write_text(p.stdout);stderr.write_text(p.stderr)
 rec=dict(label=label,argv=argv,expected_exit=expected,exit_code=p.returncode,seconds=time.monotonic()-start,
          stdout=pin(stdout),stderr=pin(stderr),configuration=cfg,manual=manual,
          configuration_unchanged=pin(CONFIG)==cfg,manual_unchanged=pin(MANUAL)==manual)
 save(label+'.command.json',rec);print(json.dumps({'label':label,'exit':p.returncode}),flush=True)
 assert p.returncode==expected and rec['configuration_unchanged'] and rec['manual_unchanged'],rec
 value=json.loads(p.stdout);assert value['automatic_promotions']==0
 return value
def querycheck(value,limit):
 assert value['library_records']==4389 and value['query']=='Theory442'
 assert value['atlas_mutations']==0 and value['native_checker_calls']==0 and not value['native_input_inferred']
 assert {r['id'] for r in NEW}<=(set(value['full_eligible_order']))
 assert len(value['matches'])<=limit
 for m in value['matches']:
  assert m['id']==m['record']['id'] and m['record']['automatic_promotions']==0
  assert m['record']['semantic_executable'] is False
def retrieval():
 sys.path.insert(0,str(ROOT/'apoly'))
 from reviewed_frontier_qualified_435 import QualifiedReviewedFrontier
 cfg=json.loads((ROOT/CONFIG).read_text());owner=QualifiedReviewedFrontier(cfg,root=ROOT)
 try:
  gets={row['id']:owner.get(row['id'])for row in NEW};qualified={row['record_id']:owner.get(row['record_id'])for row in QUALS}
  for row in NEW:
   got=gets[row['id']];assert got['found'] and got['record']==row and got['library_records']==4389
   assert not got['native_input_inferred'] and got['native_checker_calls']==got['automatic_promotions']==got['atlas_mutations']==0
  for row in QUALS:
   got=qualified[row['record_id']];v=got['record'];assert got['found'] and v['current_receiver_qualification']==row
   for public,qual in [('actual_receiver','current_actual_receiver'),('statement','current_statement'),('guards','current_guards'),('remaining_operand','current_remaining_operand'),('next_exact_test','current_next_exact_test')]:assert v[public]==row[qual]
   assert all('historical_'+k in v for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test'])
   assert v['automatic_promotions']==0 and not v['semantic_executable']
  owner.verify();save('batch-get.stdout.json',dict(schema='Theory442ConfiguredBatchGet-v1',configuration=pin(CONFIG),owner=pin('apoly/reviewed_frontier_qualified_435.py'),new_records=gets,qualified_records=qualified,automatic_promotions=0,semantic_checks='All4 newrows equal admitted records; all4 current qualification fields/history retained.'))
  print(json.dumps({'batch-get':'PASS','new':len(gets),'qualified':len(qualified)}),flush=True)
 finally:owner.close()
 prefix=['python3','apoly/reviewed_frontier_qualified_435.py','--config',CONFIG]
 info=command('reviewed-info',[*prefix,'info']);assert info['records']==4389 and not info['native_execution'] and {r['id']for r in NEW}<=set(info['ids'])
 querycheck(command('reviewed-query',[*prefix,'query','Theory442','--limit','12']),12)
 save('retrieval-semantic-checks.json',{'status':'PASS','new_exact_gets':4,'qualified_exact_gets':4,'info_records':4389,'query_new_records_present':True,'automatic_promotions':0})
def services():
 prefix=['python3','apoly/checked_source_service_context_429.py','--config',CONFIG]
 discovery=command('service-list',[*prefix,'list','--query','Theory442'])
 assert {s['id']for s in SERVICES}<={s['id']for s in discovery['matches']} and discovery['execution_requires_literal_input']
 checks=[]
 for s in SERVICES:
  kind='k3'if 'k3-'in s['id']else'octic'
  cases=[('positive',s['positive'],0),('changed',s['changed'],0),('guard',s['hostiles'][0],2)]
  if kind=='octic':cases += [(Path(p['path']).stem,p,0)for p in s['additional_valid']]
  for label,ref,code in cases:
   assert pin(ref['path'])==ref
   v=command(kind+'-'+label,[*prefix,'execute',s['id'],'--input',ref['path']],code)
   assert v['service']==s['id'] and v['child_returncode']==code and v['status']==('checked'if code==0 else'guard-rejected')
   assert v['atlas_mutated'] is False and v['native_source_port'] is False and v['geometry_or_unsupplied_receiver_inferred'] is False
   ctx=v['admitted_service_context'];assert ctx['guards']==s['guards'] and ctx['authority']==s['authority'] and ctx['child_output_preserved']
   o=v['output'];assert o['schema']==s['output_schema'] and o['automatic_promotions']==0
   request=json.loads((ROOT/ref['path']).read_text())
   if code:
    assert o['status'] in ['rejected','guard-rejected']
    if kind=='k3':assert o['guard']=='wrong-branch'
    else:assert 'complement' in o['error']
   elif kind=='k3':
    assert o['status']=='accepted';a,S,V=map(Q,[request['a'],request['S'],request['V']]);D=a*a-1;b=S-12;c=2*S-16+8/D
    coeff=[729*c*c-(-4*b**3-27*c*c)*(-4*V**3-108)/4,162*b*V*c,9*b*b*V*V,-54*c,-6*b*V,Q(0),Q(1)]
    assert list(map(Q,o['hoshi_miyake']['coefficients_ascending']))==coeff
    assert Q(o['cardona_quer']['j_actual'])==-27*D*(9*a*a-1)**3/(a*a)
    assert o['marks']['P']==['0',str(4/D)] and o['cardona_quer']['moduli_identity_only']
   else:
    a=list(map(Q,request['residual_basis_coefficients']));h=Q(request['hyperplane_coefficient']);N=lcm(*(x.denominator for x in [h]+a))
    assert o['status']=='checked' and o['integral']==(N==1) and o['least_positive_integral_multiplier']==N
    assert Q(o['projective_plane_period'])==h and o['multiple_cycle_recipe']['class_multiple']==N
    if label=='projective-hostile':assert not o['integral'] and o['all_affine_periods_integral'] and o['separating_integral_cycle']['cycle_type']=='degree-one-plane' and o['separating_integral_cycle']['period']=='1/2'
    if label=='algebraic-pairing-hostile':assert not o['integral'] and o['all_pairings_with_residual_algebraic_basis_integral'] and o['separating_integral_cycle']['cycle_type']=='integral-Pham-translate'
   checks.append({'label':kind+'-'+label,'exit_code':code,'outer_status':v['status'],'child_status':o['status'],'semantic_checked':True})
 save('service-semantic-checks.json',{'status':'PASS','checks':checks,'automatic_promotions':0})
def combined():
 prefix=['python3','campaign-code/theory440/runtime/split_route_v1.py','run','--config',CONFIG,'--directory','/home/ogi-agent/github/poly_complex-theory439-independent-v2','--']
 checks=[]
 for label,args in [('combined-info',['info']),('combined-query',['query','Theory442','--limit','4']),('combined-reviewed-query',['query','Theory442','--reviewed-only','--limit','12'])]:
  v=command(label,[*prefix,*args]);assert v['configuration']==v['reviewed_configuration']==pin(CONFIG)
  assert v['inherited_configuration']==pin('theory439-search-current-v2.json') and v['native_contracts_unchanged'] and not v['new_filesystem_view_created']
  f=v['result']['reviewed_frontier']
  if label=='combined-info':assert f['records']==4389 and not f['native_execution']
  else:querycheck(f,12 if label=='combined-reviewed-query' else 4)
  if label=='combined-reviewed-query':assert v['inherited_execution'] is None
  else:assert v['inherited_execution']['current_native_admission_checked_before_and_after'] and v['inherited_execution']['automatic_promotions']==0
  checks.append({'label':label,'reviewed_configuration':v['reviewed_configuration'],'inherited_configuration':v['inherited_configuration'],'inherited_execution':v['inherited_execution'] is not None,'semantic_checked':True})
 save('combined-semantic-checks.json',{'status':'PASS','checks':checks,'automatic_promotions':0})
if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True);{'retrieval':retrieval,'services':services,'combined':combined}[sys.argv[1]]()
