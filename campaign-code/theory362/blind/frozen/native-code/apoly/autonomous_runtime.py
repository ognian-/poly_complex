"""Shared runtime plumbing; mathematical receivers remain campaign-local."""
import importlib
import json
from copy import deepcopy
from functools import wraps
from hashlib import sha256
from types import MappingProxyType
import theory321_runtime as runtime
from theory295_native import wrap
from theory261_search import Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal

def verify_manifest(path, expected):
    if expected=='PENDING':raise ValueError('unreviewed dependency boundary')
    raw=(ROOT/path).read_bytes()
    if sha256(raw).hexdigest()!=expected:raise ValueError('changed reviewed manifest')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT/row['path'])!=row['sha256']:
            raise ValueError('changed reviewed source '+row['path'])

def invoke(n,family,packet,path,expected):
    verify_manifest(path,expected);literal(packet)
    fn=importlib.import_module(f'theory{n}_'+family).receive_packet
    out=deepcopy(fn(deepcopy(packet)))
    if type(out)==dict and out.get('accepted') is False:
        raise ValueError(out.get('error','receiver rejected literal'))
    verify_manifest(path,expected);return out

def declarations(n,specs):
    rules=tuple(Rule(name,(ins,),out,wrap(fn),f'T{n}-'+name+'-v1') for name,ins,out,fn in specs)
    interfaces=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in rules)
    return rules,interfaces,frozenset(s[1] for s in specs)

def extra_pins(n,path,expected):
    verify_manifest(path,expected)
    parent=importlib.import_module(f'theory{n-1}_interfaces')
    result=parent.pins()
    for row in json.loads((ROOT/path).read_text())['pins']:
        if row['path'] in result and result[row['path']]!=row['sha256']:
            raise ValueError('conflicting inherited pin '+row['path'])
        result[row['path']]=row['sha256']
    for p in (path,f'apoly/theory{n}_services.py',f'apoly/theory{n}_interfaces.py'):
        result[p]=file_sha(ROOT/p)
    return result

def extended_engine(n,given,pins,include_new=True):
    modules=tuple(importlib.import_module(f'theory{i}_interfaces') for i in range(317,n+1 if include_new else n))
    return runtime.engine(given,extra_rules=sum((m.RULES for m in modules),()),
       extra_interfaces=sum((m.INTERFACES for m in modules),()),
       extra_raw_types=frozenset().union(*(m.RAW_TYPES for m in modules)),extra_pins=pins())

def backend(n,current,engine,pins):
    from theory331_live_search_current import AtlasObjectBoundSearch as Parent
    from theory269_live_search import catalogue
    class AtlasObjectBoundSearch(Parent):
        def __init__(self,*,given=(),use_catalogue=True,config=None):
            super().__init__(given=(),use_catalogue=False,config=deepcopy(config or current))
            self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
            joined={**self._pins,**pins(),**self.native._pins}
            for i in range(332,n+1):
                p=f'apoly/theory{i}_live_search_current.py';joined[p]=file_sha(ROOT/p)
            joined['apoly/autonomous_runtime.py']=file_sha(ROOT/'apoly/autonomous_runtime.py')
            self._pins=MappingProxyType(joined);self.verify()
    return AtlasObjectBoundSearch
