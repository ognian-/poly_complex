"""Root-reviewed metric clients; an unreviewed dependency manifest cannot execute."""
from hashlib import sha256
import importlib
import json
from autonomous_runtime import invoke, verify_manifest
from theory257_adjudication import ROOT

DEPENDENCY_PATH = 'theory346-runtime-dependencies.json'
DEPENDENCY_SHA = '368fccb6b648c3475ed02353eecdfa3860fadcdb127196ab6c191613613043da'


def verify():
    verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
    manifest=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    source=(ROOT/'apoly/theory346_services.py').read_text()
    active="DEPENDENCY_SHA = '"+DEPENDENCY_SHA+"'"
    if source.count(active)!=1:raise ValueError('sole reviewed activation literal required')
    draft=source.replace(active,"DEPENDENCY_SHA = 'PENDING'",1)
    reviewed=manifest['reviewed_unactivated_service']
    if reviewed['path']!='apoly/theory346_services.py' or sha256(draft.encode()).hexdigest()!=reviewed['sha256']:
        raise ValueError('service changed beyond reviewed activation')


def _call(family,packet):
    verify()
    if type(packet) is not dict:raise ValueError('literal native metric packet')
    out=invoke(346,family,packet,DEPENDENCY_PATH,DEPENDENCY_SHA)
    expected=importlib.import_module('theory346_'+family).OUTPUT_SORT
    if type(out) is not dict or out.get('accepted') is not True or type(out.get('analysis')) is not dict:
        raise ValueError('receiver-local analysis required')
    result=out['analysis'].get('result')
    if type(result) is not dict or result.get('output_sort')!=expected:
        raise ValueError('native output sort required; no metadata cast')
    if type(out.get('automatic_promotions')) is not int or out['automatic_promotions']!=0:
        raise ValueError('automatic promotions forbidden')
    verify();return out


def metric(p):return _call('metric',p)
def lie(p):return _call('lie',p)
def combinatorial(p):return _call('combinatorial',p)
def singular(p):return _call('singular',p)
