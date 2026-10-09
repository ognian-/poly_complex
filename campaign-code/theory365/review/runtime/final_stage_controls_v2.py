"""Check final365 staging, using virtual sole activation bytes; never activate."""
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
PREP=ROOT/'campaign-code/theory365/runtime-prep'
checks=[]


def digest(raw):return sha256(raw).hexdigest()
def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(name)
def raw(path):return (ROOT/path).read_bytes()
def load(path):return json.loads(raw(path))
def ref(path):
    b=raw(path);return dict(path=path,bytes=len(b),sha256=digest(b))
def strict_map(rows):
    m={}
    for row in rows:
        check('literal digest ref '+row['path'],type(row['path']) is str and type(row['sha256']) is str)
        if row['path'] in m:check('duplicate consistency '+row['path'],m[row['path']]==row['sha256'])
        m[row['path']]=row['sha256']
    return m


initial_path='campaign-code/theory365/review/runtime/advisory-packet-v1.json'
initial_manifest_path='campaign-code/theory365/review/runtime/manifest-v1.json'
check('sealed initial packet',digest(raw(initial_path))=='3d0a6369b6452c59cdfeba0e10c8df2748fb5b79f776d86235a8ed2beb10dc77')
check('sealed initial manifest',digest(raw(initial_manifest_path))=='37ac00137f9f4c3bc043ff564db144573a643c84cdd056082ff96ef160dab827')
initial=load(initial_path); manifest=load(initial_manifest_path)
for p in manifest['files']+manifest['reviewed_external']:
    check('initial file unchanged '+p['path'],digest(raw(p['path']))==p['sha256'])
runtime_path='campaign-code/theory365/runtime-prep/theory365-runtime-dependencies.staged-v1.json'
search_path='campaign-code/theory365/runtime-prep/theory365-search-revision-dependencies.staged-v1.json'
check('exact runtime staged hash',digest(raw(runtime_path))=='2de63630598f3daa822edbc923efa663c154377c9631e472c34a734eb1d2e9ce')
check('exact search staged hash',digest(raw(search_path))=='496e71205b188d2483f884c2cf8dd0a698bf3e4a8babc1f19b252d07df88add5')
runtime=load(runtime_path); search=load(search_path)
receipt_path='campaign-code/theory365/runtime-prep/freeze-receipt-v1.json'; receipt=load(receipt_path)
packet_path='campaign-code/theory365/runtime-prep/prepared-packet-v1.json'; packet=load(packet_path)
triples=[['marked-gem-map-metric-arithmetic','MarkedSamplingArithmeticInput365','MarkedGEMMapMetricArithmetic365'],
         ['original-graph-local-metric-arithmetic','OriginalGraphLocalMetricArithmeticInput365','OriginalGraphLocalMetricArithmetic365'],
         ['original-clock-variational-arguments-arithmetic','OriginalClockVariationalArgumentsInput365','OriginalClockVariationalArguments365']]
for name,value in [('runtime',runtime),('search',search)]:
    for key,want in [('automatic_promotions',0),('new_native_rules',3),('new_native_interfaces',3),
                     ('native_rules',423),('native_interfaces',435)]:
        check(name+' strict '+key,type(value[key]) is int and value[key]==want)
    check(name+' finite/root boundary',value['finite_arithmetic_only'] is True and value['root_review_accepted'] is True)
    check(name+' exact3 ports',value['literal_ports']==triples)
    check(name+' initial review pin',value['root_review_evidence']==dict(path=initial_path,sha256=digest(raw(initial_path))))
runtime_map=strict_map(runtime['pins']); search_map=strict_map(search['pins'])
check('runtime29/search278',len(runtime_map)==29 and len(search_map)==278)
check('runtime dependency exact',search['runtime_dependency']==dict(path='theory365-runtime-dependencies.json',sha256=digest(raw(runtime_path))))
check('current data unchanged',search['current']==load('theory365-publication.json')['current'])
check('full63/current30',search['full_original_question_count']==63 and search['current_discovery_facets']==30)
check('external cards nonnative',search['external_source_cards_are_native_inputs'] is False)
check('no mirrored corpus changes',search['mirrored_corpus_counts_changed'] is False)

virtual={'theory365-runtime-dependencies.json':raw(runtime_path),
         'theory365-search-revision-dependencies.json':raw(search_path)}
reviewed_codes={r['path']:r['sha256'] for r in initial['reviewed_staged_code']}
for row in packet['code']:
    b=raw(row['draft_path'])
    check('same reviewed draft '+row['draft_path'],digest(b)==row['sha256']==reviewed_codes[row['draft_path']])
    virtual[row['target_path']]=b
check('exact6 draft modules',len(packet['code'])==6)
service='apoly/theory365_services.py'; backend='apoly/theory365_live_search_current.py'
for target,key,pin_sha in [(service,'DEPENDENCY_SHA',digest(raw(runtime_path))),
                           (backend,'EXTENSION_SHA',digest(raw(search_path)))]:
    b=virtual[target]; token=(key+"='PENDING'").encode(); active=(key+"='"+pin_sha+"'").encode()
    check('sole pending declaration '+target,b.splitlines().count(token)==1)
    virtual[target]=b.replace(token+b'\n',active+b'\n',1)
    check('normalized source identical '+target,virtual[target].replace(active+b'\n',token+b'\n',1)==b)
check('predicted active service',digest(virtual[service])==receipt['sole_activated_service_sha256']==search_map[service])
check('predicted active backend',digest(virtual[backend])==receipt['sole_activated_backend_sha256'])
check('runtime acyclic own targets excluded',service not in runtime_map and backend not in runtime_map
      and 'theory365-runtime-dependencies.json' not in runtime_map)
check('revision backend digest excluded',backend not in search_map and 'theory365-search-revision-dependencies.json' not in search_map)
check('reviewed unactivated service',runtime['reviewed_unactivated_service']==dict(path=service,sha256=digest(raw('campaign-code/theory365/runtime-prep/apoly/theory365_services.py'))))
check('reviewed unactivated backend',search['reviewed_unactivated_backend']==dict(path=backend,sha256=digest(raw('campaign-code/theory365/runtime-prep/apoly/theory365_live_search_current.py'))))
for name,value in [('runtime',runtime),('search',search)]:
    for row in value['pins']+value['parent_manifests']:
        b=virtual[row['path']] if row['path'] in virtual else raw(row['path'])
        check(name+' physical/virtual closure '+row['path'],digest(b)==row['sha256'])
closure=load(initial['current_data_closure']['path'])
for row in closure['pins']:
    check('full reviewed current data retained '+row['path'],search_map.get(row['path'])==row['sha256'])
    check('full reviewed current data unchanged '+row['path'],digest(raw(row['path']))==row['sha256'])

# Obtain exactly the inherited expected maps used by the actual constructor.
# These APIs verify the old manifests; they do not instantiate a Source/engine.
sys.path.insert(0,str(ROOT/'apoly'))
from theory361_services import pins as parent_pins
from continuation_search_extension import extension_pins
parent=parent_pins()
previous=extension_pins('theory364-search-revision-dependencies.json','apoly/theory364_live_search_current.py')
parent362=extension_pins('theory362-search-revision-dependencies.json','apoly/theory362_live_search_current.py')
inherited=dict(parent)
for supplied in (parent362,previous):
    for p,s in supplied.items():
        check('inherited expected digest consistency '+p,p not in inherited or inherited[p]==s)
        inherited[p]=s
check('full inherited7254 expected refs',len(inherited)==7254==search['inherited_strict_pins_referenced'])
check('full previous364132 expected refs',len(previous)==132==receipt['inherited_previous364_pins_retained'])
for p,s in previous.items():check('complete previous364 union retained '+p,search_map.get(p)==s)
combined=dict(inherited)
for supplied in (runtime_map,search_map,strict_map(runtime['parent_manifests']),strict_map(search['parent_manifests']),
                 {'theory365-runtime-dependencies.json':digest(raw(runtime_path)),
                  'theory365-search-revision-dependencies.json':digest(raw(search_path)),
                  service:digest(virtual[service]),backend:digest(virtual[backend])}):
    for p,s in supplied.items():
        check('full resulting union conflict-free '+p,p not in combined or combined[p]==s)
        combined[p]=s
for p,s in inherited.items():check('full inherited union retained '+p,combined[p]==s)

out=dict(schema='Theory365IndependentFinalPreactivationRuntimeReview-v1',
    status='ACCEPTED_PENDING_ROOT_SOLE_ACTIVATION',automatic_promotions=0,
    authority='independent exact final staging comparison; root alone admits and activates',
    initial_review_pin=ref(initial_path),initial_review_manifest_pin=ref(initial_manifest_path),
    staged_manifest_refs=[ref(runtime_path),ref(search_path)],freeze_receipt_ref=ref(receipt_path),
    prepared_packet_ref=ref(packet_path),controls_script=ref(str(Path(__file__).resolve().relative_to(ROOT))),
    checks=len(checks),runtime_pins=len(runtime_map),search_pins=len(search_map),
    previous364_expected_pins_retained=len(previous),full_inherited_expected_pins_retained=len(inherited),
    combined_authorized_expected_pins=len(combined),current_data_pins_retained=len(closure['pins']),
    predicted_sole_activation_refs=[dict(path=service,sha256=digest(virtual[service])),
                                    dict(path=backend,sha256=digest(virtual[backend]))],
    reviewed_code=packet['code'],Source_backend_instances=0,native_engine_instances=0,
    global_mutations=0,commits=0,old_helper_unchanged=True,
    pending=['Root exact six-copy/sole-digest activation and final installed hash comparison.',
             'Root actual native423/435, CLI, Source, hostile and inherited compatibility validation.'],
    nonclaims=['This acceptance does not assert an actual initialized native engine or live Source seal.',
               'Only3 exact finite arithmetic ports; no analytic or geometric native realization.'])
target=HERE/'preactivation-final-review-v1.json'
with target.open('x') as f:f.write(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],checks=len(checks),full_inherited_pins=len(inherited),
                     combined_pins=len(combined),review=ref(str(target.relative_to(ROOT)))),sort_keys=True))
