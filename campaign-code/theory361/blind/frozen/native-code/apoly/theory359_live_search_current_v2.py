"""Append-only goal-reference and scoped metadata view; actual359 ports unchanged."""
from copy import deepcopy
from pathlib import Path
from hashlib import sha256
from types import MappingProxyType
import json
from autonomous_runtime import verify_manifest
from theory359_live_search_current import AtlasObjectBoundSearch as Parent
from theory359_adjudication_v2 import query as bindings
from theory257_adjudication import ROOT,file_sha
EXTENSION_PATH='theory359-search-revision-dependencies.json'
EXTENSION_SHA='5f3d41cd52deec43684928f05e7161fbb27e006f7169e0e16b122b62d99a9f83'
CURRENT=dict(atlas='atlas-deltas/theory359-scope/atlas/manifest.json',grammar='atlas-deltas/theory359-addendum/grammar-manifest.json',coordinates='theory359-addendum-coordinate-delta.json',registry='adjudication/theory267/operational-records-v1.jsonl.gz')

def verify_revision():
    verify_manifest(EXTENSION_PATH,EXTENSION_SHA)
    manifest=json.loads((ROOT/EXTENSION_PATH).read_text())
    source=(ROOT/'apoly/theory359_live_search_current_v2.py').read_text()
    active="EXTENSION_SHA='"+EXTENSION_SHA+"'"
    if source.count(active)!=1:raise ValueError('sole reviewed extension activation required')
    ref=manifest['reviewed_unactivated_backend']
    if ref['path']!='apoly/theory359_live_search_current_v2.py' or sha256(source.replace(active,"EXTENSION_SHA='PENDING'",1).encode()).hexdigest()!=ref['sha256']:raise ValueError('changed reviewed extension beyond activation')

def clarify(result):
    corrections={r['node_id']:r for r in json.loads((ROOT/'theory359-receiver-scope-clarification.json').read_text())['corrections']}
    def visit(value):
        if type(value)is dict:
            for child in list(value.values()):visit(child)
            if type(value.get('id'))is str and value['id']in corrections:
                c=corrections[value['id']]
                value.update(frozen_receiver_scope=value.get('receiver_scope'),receiver_scope=c['actual_receiver_scope'],remaining_parent_obligation=c['remaining_parent_obligation'],receiver_scope_clarification={'path':'theory359-receiver-scope-clarification.json','sha256':file_sha(ROOT/'theory359-receiver-scope-clarification.json')})
        elif type(value)is list:
            for child in value:visit(child)
    visit(result)
    result['receiver_scope_clarification']={'path':'theory359-receiver-scope-clarification.json','authority':'root-reviewed domain versus remaining parent debt; frozen rows retained','automatic_promotions':0}
    return result

class Source:
    def __init__(self,parent,verify):self.parent=parent;self.verify=verify
    def __getattr__(self,name):return getattr(self.parent,name)
    def query(self,question,*,limit=4,**intent):
        found=bindings(question,limit=limit,**intent)
        if found['status']in{'conflicting-declared-intent','declared-intent-not-visible'}:raise ValueError(found['status'])
        self.verify();result=deepcopy(self.parent.query(question,limit=limit,**intent))
        result['current_manual_receiver_bindings']=found
        result=clarify(result);self.verify();return result

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        verify_revision();self._v2_source=None
        super().__init__(given=given,use_catalogue=use_catalogue,config=deepcopy(config or CURRENT))
        pins=dict(self._pins)
        for r in json.loads((ROOT/EXTENSION_PATH).read_text())['pins']:pins[r['path']]=r['sha256']
        for p in [EXTENSION_PATH,'apoly/theory359_live_search_current_v2.py']:pins[p]=file_sha(ROOT/p)
        self._pins=MappingProxyType(pins);self.verify()
    def verify(self):super().verify();verify_revision()
    @property
    def source(self):
        if self._v2_source is None:self._v2_source=Source(Parent.source.fget(self),self.verify)
        return self._v2_source
