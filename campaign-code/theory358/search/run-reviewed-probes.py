from pathlib import Path
import json,sys,hashlib
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'apoly'),str(D)]
from theory358_mechanisms import ReviewedMechanismService
from theory357_computation import primitive_dag_jets,serialize_jet,branch_apply,receive_packet,fixture,dispatch_pack,dispatch_unpack,rho_polynomials,flat_seam_bound
from cosine_constructor import fixture as cosinefixture,receive_packet as cosine_receive
from odd_inverse_constructor import fixture as oddfixture,receive_packet as odd_receive
import sympy as s

def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def jsonable(x):
 if isinstance(x,F):return str(x)
 if isinstance(x,dict):return {str(k):jsonable(v) for k,v in x.items()}
 if isinstance(x,(tuple,list)):return [jsonable(v) for v in x]
 return x

service=ReviewedMechanismService()
states=json.loads((D/'states-before-proposals.json').read_text())['states']
# Actual newtable. Its broad nativecomparison obligations are retained.
p=fixture('recorder-routing');p['parameters'].update(states=['start','halt'],table=[['start','blank','halt','blank',0]])
route=receive_packet(p);assert route['analysis']['routing']['branch_count']==47
assert route['analysis']['routing']['slot_count']==235
(D/'new-recorder-literal-input.json').write_text(json.dumps(p,sort_keys=True,indent=2)+'\n')
(D/'new-recorder-local-output.json').write_text(json.dumps(route,sort_keys=True,indent=2)+'\n')

def probe(state):
 cid=state['id'].split('.')[-1]
 if cid in ('376-eml-affine-jet','eml-raw-jet-execution'):
  dag={'nodes':[['variable','x'],['variable','y'],['E',0,1]],'outputs':[2]}
  r=primitive_dag_jets(dag,{'x':'1/3','y':'2/5'});j=r['outputs'][0]
  assert s.simplify(j.gradient[0]-s.exp(s.Rational(1,3)))==0
  assert j.gradient[1]==-s.Rational(5,2) and j.hessian[1][1]==s.Rational(25,4)
  try:primitive_dag_jets(dag,{'x':'1/3','y':'0'})
  except ValueError as e:bad=str(e)
  else:raise AssertionError('bad real-logdomain accepted')
  return {'positive':serialize_jet(j),'dag':dag,'variable_order':list(r['names']),'literal_nodes_executed':3,'hostile':bad,'original_source_affine_branch_port':'genericactualderivaterecurrence verified; arbitrarysourcebranchcomparison remains receiver-specific'}
 if cid=='376-fold-full-tail-history':
  branches=state['objects']['receiver']['data']['geometry']['branches'];controls=[]
  for index in [0,1,17,46,124]:
   old=branches[index];b={k:tuple(map(F,old[k])) if k in ('diagonal','offset') else tuple(tuple(map(F,z)) for z in old[k]) for k in ('source','target','diagonal','offset')}
   point=tuple(a+(z-a)*F(7,13) for a,z in b['source']);target=branch_apply(b,point);back=branch_apply(b,target,inverse=True);assert point==back
   controls.append({'index':index,'point':point,'target':target,'back':back,'determinant':b['diagonal'][0]*b['diagonal'][1]})
  # Removingonecoordinate destroys injectivity evenon an actualfullbox.
  b0=branches[0];y=sum(map(F,b0['source'][1]),F(0))/2;xa,xb=map(F,b0['source'][0]);assert xa!=xb
  return jsonable({'positive':controls,'history_erasure_hostile':{'distinctpoints':[[xa,y],[xb,y]],'same_retained_y':y,'fullconfiguration_equal':False},'finite_roundtrip_does_not_prove_unboundedprecision_or_universalTM':True})
 if cid in ('t356-true-recorder','recorder-simultaneous-routing'):
  rr=route['analysis']['routing'];assert all(F(slot['clearance'])>0 for slot in rr['slots'])
  bad=fixture('recorder-routing');bad['parameters']['table'].append(bad['parameters']['table'][0])
  try:receive_packet(bad)
  except ValueError as e:hostile=str(e)
  else:raise AssertionError('duplicateinstruction accepted')
  return {'literal_newtable_ref':'campaign-code/theory358/search/new-recorder-literal-input.json','output_ref':'campaign-code/theory358/search/new-recorder-local-output.json','branches':47,'slots':235,'every_slot_positive':True,'radius':rr['neighborhood_radius'],'hostile':hostile,'original_poly_or_forcing_adapter':False}
 if cid=='eml-generator-activation':
  p=fixture('activation-reconstruction');p['parameters']['z']='2/3';r=receive_packet(p)
  assert all(r['analysis']['absolute_error_comparison_less_than_2_pow_minus128'])
  p['parameters']['z']='0'
  try:receive_packet(p)
  except ValueError as e:hostile=str(e)
  else:raise AssertionError('activationzero accepted')
  return {'literalnative_new_point':'2/3','output':r,'zero_hostile':hostile,'complex_branch_cast':False}
 if cid=='eml-generator-laws':
  # Actual3S inverseextraction rootexpectedformalacos0 fails realprincipalchart.
  p={'schema':'Theory358StrictCosinePrimitive-v1','nodes':[['one'],['a'],['S',1,0],['S',2,0],['S',1,3],['variable','x'],['S',4,5],['S',6,0],['S',4,7]],'outputs':[8],'point':{'x':'0'},'automatic_promotions':0,'source_card_cast':False}
  r=cosine_receive(p);actual=s.sympify(r['outputs'][0]);assert s.simplify(actual-(2-s.pi/2))==0 and s.simplify(actual-s.pi/2)!=0
  odd=odd_receive(oddfixture());assert odd['all_terms_jointly_odd']
  return {'cosine_formal_inverse_hostile':r,'expected':'pi/2','actual':'2-pi/2','source_global_inverse_rejected':True,'odd_global_pair_actual_DAG':odd,'multiplication_generation_still_excluded':True}
 if cid=='eml-generator-dispatch':
  controls=[]
  for payload in [F(-7,5),F(2,7),F(11,3)]:
   for level in range(6):
    encoded=dispatch_pack(payload,level);back=dispatch_unpack(encoded);assert back==(payload,level)
    controls.append({'payload':payload,'level':level,'encoded':encoded,'decoded':back})
  assert dispatch_pack(F(2,7),0)!=dispatch_pack(F(2,7),1)
  return jsonable({'positive_roundtrips':controls,'payload_only_hostile':{'payload':'2/7','levels':[0,1],'distinctencodings':True,'state_erasure_rejected':True},'floor_seams_analytic_cast':False,'originalchain_adapter':False})
 if cid=='eml-flat-cutoff-compilation':
  polys=rho_polynomials(9);z=s.symbols('z');f=lambda p:sum(c*z**k for k,c in p.items())
  assert s.expand(f(polys[9])-z*z*(f(polys[8])-s.diff(f(polys[8]),z)))==0
  bounds={str(power):flat_seam_bound(9,power) for power in [0,1,4,7]};assert all(b>0 for b in bounds.values())
  try:rho_polynomials(-1)
  except ValueError as e:hostile=str(e)
  else:raise AssertionError('negativeorder accepted')
  return {'new_derivative_order':9,'polynomial':polys[9],'exact_seam_bounds':bounds,'negativeorder_hostile':hostile,'strict_analytic_flat_gate':False}
 raise ValueError('unknown frozenstate')

rows=[]
for st in states:
 pinned=service.pin_question(st)
 first=service.run(pinned,round_id=st['id']+'-reviewed-strict',limit=3,index_limit=64)
 abductive=service.run(pinned,round_id=st['id']+'-reviewed-abductive',allow_missing=True,limit=3,index_limit=64)
 assert len(first['portfolio'])==1,(st['id'],first['portfolio'])
 result=probe(st);cid=st['id'].split('.')[-1]
 probe_path=D/(cid+'-probe.json');probe_path.write_text(json.dumps({'schema':'Theory358ReceiverLocalProbe-v1','commitment_id':cid,'question':st['question'],'result':result,'authority':'bounded actualnativechecks plus retainedwrittenproof; rootadjudication alone promotes','automatic_promotions':0},sort_keys=True,indent=2)+'\n')
 contract=first['portfolio'][0];event={'id':st['id']+'-actual-probe','candidate_id':contract['id'],'outcome':'narrowed-hypothesis','evidence':[{'path':str(probe_path.relative_to(ROOT)),'sha256':sha(str(probe_path.relative_to(ROOT)))}],'guard_updates':{'native-local-probe-executed':'certified'},'notes':'Localport was actuallyexecuted. Originalquestionunchanged andmissingnativecomparison remains unknown. No genericprobe supplies a nativepoly/Floer/prismaticproducer.'}
 after=service.feedback(first,event,round_id=st['id']+'-after-probe')
 assert after['state']['question']==st['question'] and after['state']['objects']==st['objects']
 rows.append({'commitment_id':cid,'first':first,'abductive':abductive,'probe_event':event,'feedback':after,'source_first_round_ref':'campaign-code/theory358/search/first-retrieval-and-baseline.json','original_parent_closed':False})
 print(cid,'1actualrecipe,actualnativeprobe,feedbackPASS',flush=True)
(D/'proposal-probe-feedback.json').write_text(json.dumps({'schema':'Theory358ActualReviewedServiceFeedback-v1','rounds':rows,'contract_inventory':service.audit,'new_recipe_families':7,'former49library_baseline_abstained':9,'actual_recipe_matches':9,'original_parent_closures':0,'in_sample_newcontracts_not_independent_discovery_examples':True,'automatic_promotions':0},sort_keys=True,indent=2)+'\n')
