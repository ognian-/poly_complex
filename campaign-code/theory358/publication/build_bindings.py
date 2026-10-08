from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,d):q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
import theory358_phase as phase,theory358_flow as flow,theory358_thorin as thorin
from theory358_interfaces import SPECS
specs={fn.__name__:(name,ins,out)for name,ins,out,fn in SPECS}
profiles=[]
def add(family,label,packet,proof,tags):profiles.append((family,label,packet,proof,tags))
add('phase','affine-phase',phase.fixture(),'theory358-affine-phase.md',['poly','affine','integral','metric','meridian'])
add('flow','sharp-flow',flow.fixture(),'theory358-work2-flow.md',['Work2','integral','correction','optimum','period'])
add('thorin','thorin-quadrature',thorin.fixture(),'theory358-thorin-quadrature.md',['Gamma','Stein','quadrature','clock','observer'])
for p in sorted((R/'campaign-code/theory358/geometry/native/examples').glob('*-input.json')):
 add('geometry',p.name.removesuffix('-input.json'),json.loads(p.read_text()),'theory358-geometric-adjudication.md',['compiler','Hodge','geometry',p.name.removesuffix('-input.json')])
p=read('campaign-code/theory358/forcing/native-forcing-input.json')
for mode in ['steady-ramp','slow-clock']:
 q=deepcopy(p);q['mode']=mode
 add('forcing','forcing-'+mode,q,'theory358-eml-fold-adjudication.md',['EML','Fold','recorder','forcing','RDIC','smooth','NavierStokes'])
for n in [7,257,10**12]:add('sparse','sparse-ancilla-'+str(n),read(f'campaign-code/theory358/gamma-sparse/n{n}-input.json'),'theory358-analytic-adjudication.md',['Gamma','entropy','ancilla','clock','matrix','RDIC'])
for p in read('campaign-code/theory358/search/native-profiles.json')['profiles']:
 family={'cosine-principal-range':'cosine','odd-inverse-law-separator':'odd','cosine-gamma-heat-metric':'chebyshev'}[p['profile']]
 add(family,p['profile'],read(p['literal_input']['path']),'theory358-eml-fold-adjudication.md',['EML','object', 'Gamma',p['profile']])
add('periods','snc-triple-torus',read('campaign-code/theory358/periods/native-period-input.json'),'theory358-period-adjudication.md',['poly','Gamma','SNC','period','integral','weight'])
old_manifest=read('adjudication/theory357/manifest.json')
rows=[json.loads(s)for s in (R/old_manifest['records']['path']).read_text().splitlines()]
assert len(rows)==27
pins={r['path']:r for r in old_manifest['pins']}
pins['adjudication/theory357/manifest.json']=pin('adjudication/theory357/manifest.json')
pins[old_manifest['records']['path']]=old_manifest['records']
for family,label,packet,proof,tags in profiles:
 interface,ins,out=specs[family];oid='input_t358_'+label
 prefix='search-examples/t358-'+label
 inputs=prefix+'-inputs.json';request=prefix+'-request.json';goal=prefix+'-goal.json'
 write(inputs,[dict(id=oid,type=ins,value=packet)])
 write(request,dict(interface=interface,inputs=[oid]))
 write(goal,dict(label=interface,output_type=out,accepted_statuses=['constructed','obstructed'],alternatives=[dict(rule=interface,inputs=[dict(object=oid)])]))
 binding=dict(profile=label,input_sort=ins,output_sort=out,interface=interface,input_path=inputs,request_path=request,goal_path=goal)
 rows.append(dict(schema='Theory358ManualReceiverBinding-v1',id='t358-binding-'+label,title='Actual '+label+' native construction',receiver=packet.get('schema','actual bounded receiver'),tags=tags,guards=['literal actualinput and exact coefficient/domain/branch/trace/orientation','strictinteger automatic_promotions0','outputsort distinct from standing hard gates'],native_binding=binding,evidence=[pin(proof)],authority_class='receiverlocal written/sourcepremised and exactfinite construction; formal authority separate',adjudicated_by='root',automatic_promotions=0,source_card_cast=False,universal_benchmark_discharge=False,residual='Original fullquestion and explicit residuals retained in theory358-commitment-adjudication.json'))
 for path in [inputs,request,goal,proof]:pins[path]=pin(path)
path='adjudication/theory358/records.jsonl';q=R/path;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(''.join(json.dumps(r,sort_keys=True)+'\n'for r in rows))
write('adjudication/theory358/manifest.json',dict(schema='Theory358ManualReceiverManifest-v1',parent_manifest=pin('adjudication/theory357/manifest.json'),records=pin(path),record_count=len(rows),inherited_records=27,new_records=len(profiles),native_interfaces=len(SPECS),pins=list(pins.values()),automatic_promotions=0,adjudicated_by='root'))
write('campaign-code/theory358/publication/native-profiles.json',dict(schema='Theory358RootNativeProfiles-v1',profiles=[r['native_binding']for r in rows if r['id'].startswith('t358-')],inherited27preserved=True,automatic_promotions=0))
print('nativeinterfaces',len(SPECS),'profiles',len(profiles),'allbindings',len(rows))
