"""Root-activated literal constructors with mathematical authority kept scoped."""
from hashlib import sha256
import importlib
import json
from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal

DEPENDENCY_PATH = 'theory357-runtime-dependencies.json'
DEPENDENCY_SHA = '723dd8aa62e6097bcb4a25bd504317def69da146d4aca5f42a223611310feade'

def verify():
    verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
    manifest=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    source=(ROOT/'apoly/theory357_services.py').read_text()
    active="DEPENDENCY_SHA = '"+DEPENDENCY_SHA+"'"
    if source.count(active)!=1:raise ValueError('sole reviewed activation literal required')
    draft=source.replace(active,"DEPENDENCY_SHA = 'PENDING'",1)
    ref=manifest['reviewed_unactivated_service']
    if ref['path']!='apoly/theory357_services.py' or sha256(draft.encode()).hexdigest()!=ref['sha256']:
        raise ValueError('service changed beyond reviewed activation')

def pins():
    verify()
    refs=json.loads((ROOT/DEPENDENCY_PATH).read_text())['pins']
    result={r['path']:r['sha256'] for r in refs}
    for p in (DEPENDENCY_PATH,'apoly/theory357_services.py','apoly/theory357_interfaces.py'):
        result[p]=file_sha(ROOT/p)
    return result

def _call(family,packet):
    verify();literal(packet)
    module=importlib.import_module('theory357_'+family)
    out=module.receive_packet(packet)
    if type(out) is not dict:raise ValueError('actual literal construction required')
    # Diffuse and computation constructors return their results directly; this changes only
    # the service envelope and preserves the exact mathematical output sort.
    if out.get('output_sort')==module.OUTPUT_SORT:
        out=dict(accepted=True,automatic_promotions=0,analysis=dict(result=out))
    result=out.get('analysis',{}).get('result')
    if out.get('accepted') is not True or type(result) is not dict or result.get('output_sort')!=module.OUTPUT_SORT:
        raise ValueError('native receiver output; no source metadata cast')
    for value in (out,result):
        if type(value.get('automatic_promotions')) is not int or value['automatic_promotions']!=0:
            raise ValueError('automatic promotion forbidden')
    verify();return out

def gamma(packet):return _call('gamma',packet)
def diffuse(packet):return _call('diffuse',packet)
def cases(packet):return _call('cases',packet)
def computation(packet):return _call('computation',packet)
