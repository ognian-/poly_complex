"""Root-published literal examples; no proposal or metadata hydration."""
from pathlib import Path
from hashlib import sha256
import json
import theory357_gamma as g
import theory357_diffuse as d
import theory357_cases as c
import theory357_computation as m
R=Path(__file__).resolve().parents[2]
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(json.dumps(v,sort_keys=True,indent=2)+'\n');return pin(p)
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
rows=[];refs=[]
families=[('gamma',g,'gamma-tilted-observer-and-finite-ancilla',g.MODES),('diffuse',d,'actual-diffuse-commutator-gamma',['actual-a1']),('cases',c,'named-cross-lineage-construction',c.PROFILES),('computation',m,'eml-recorder-and-smooth-routing',m.MODES)]
for family,module,interface,profiles in families:
 for profile in profiles:
  packet=module.fixture() if family=='diffuse' else module.fixture(profile)
  occurrence='input_t357_'+family+'_'+profile
  prefix='search-examples/t357-'+family+'-'+profile
  pp=prefix+'-inputs.json';rp=prefix+'-request.json';gp=prefix+'-goal.json'
  refs.extend([write(pp,[dict(id=occurrence,type=module.INPUT_SORT,value=packet)]),write(rp,dict(interface=interface,inputs=[occurrence])),write(gp,dict(output_type=module.OUTPUT_SORT,alternatives=[dict(rule=interface,inputs=[dict(object=occurrence)])],accepted_statuses=['constructed','obstructed'],label=interface))])
  proof={'gamma':'theory357-analytic-adjudication.md','diffuse':'theory357-analytic-adjudication.md','cases':'theory357-main-integration.md','computation':'theory357-computation-adjudication.md'}[family]
  if family=='cases':proof= {'geometry':'theory357-geometric-adjudication.md','poly-work2':'theory357-poly-adjudication.md','primitive-cm':'theory357-primitive-cm-adjudication.md','cutoff-spectral':'theory357-discovery-followups.md'}[packet['family']]
  tags={'gamma':['Gamma','Stein','observer','regularity','entropy','ancilla'],'diffuse':['Gamma','RDIC','diffuse','von Neumann','commutator','domain'],'cases':list(profile.split('-'))+['poly','Work2','compiler','geometric','variety','retained'],'computation':['EML','Fold','recorder','dispatch','cutoff','Gamma','full-tail']}[family]
  if profile=='primitive-cm':tags+=['Hodge','CM','Poincare','divisor','quartic']
  if profile=='cutoff-spectral-mellin':tags+=['Gamma','RDIC','Fox-H','spectral gap','flat']
  rows.append(dict(schema='Theory357ManualReceiverBinding-v1',id='t357-binding-'+family+'-'+profile,title='Actual '+profile+' '+family+' receiver construction',receiver=packet.get('receiver',packet.get('operator','literal '+family+' '+profile+' receiver')),tags=tags,adjudicated_by='root',automatic_promotions=0,authority_class='exact finite constructor with explicitly separate receiver-local written realization',source_card_cast=False,universal_benchmark_discharge=False,native_binding=dict(input_path=pp,request_path=rp,goal_path=gp,input_sort=module.INPUT_SORT,output_sort=module.OUTPUT_SORT,interface=interface,profile=profile),evidence=[pin(proof)],guards=['all literal receiver/coefficient/domain/trace/branch fields retained','no prose/source-to-object input inference','new hard benchmark discharge=0'],residual='See original commitment and exact proof for wider unsupplied producers; a named fixture is not broad completion'))
path='adjudication/theory357/records.jsonl';q=R/path;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows))
for p in ['apoly/theory357_adjudication.py','apoly/theory357_cases.py','apoly/theory357_computation.py','apoly/theory357_gamma.py','apoly/theory357_diffuse.py','apoly/theory357_geometry.py','apoly/theory357_poly_work2.py','apoly/theory357_primitive_cm.py','apoly/theory357_cutoff_spectral.py',*{r['evidence'][0]['path'] for r in rows}]:refs.append(pin(p))
write('adjudication/theory357/manifest.json',dict(schema='Theory357ManualReceiverRegistry-v1',automatic_promotions=0,records=pin(path),record_count=len(rows),pins=sorted(refs,key=lambda r:r['path']),authority='root-adjudicated named literal bindings; source cards stay advisory'))
print('manual bindings',len(rows),'example triples',len(refs))
