"""Root-owned359 registry, using the frozen reviewed visibility algorithm.

Load a private instance of that algorithm with this registry. The advisory
opening46-row instance and every inherited byte remain unchanged.
"""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,sys
ROOT=Path(__file__).resolve().parents[1]
MANIFEST='adjudication/theory359/manifest-v2.json'

def records():
    p=ROOT/MANIFEST
    if not p.exists():return [],{}
    m=json.loads(p.read_text())
    if type(m.get('automatic_promotions'))is not int or m['automatic_promotions']!=0 or m.get('adjudicated_by')!='root':raise ValueError('root-reviewed zero-promotion registry required')
    for ref in [m['records']]+m['pins']:
        q=(ROOT/ref['path']).resolve()
        if not q.is_relative_to(ROOT)or sha256(q.read_bytes()).hexdigest()!=ref['sha256']:raise ValueError('changed reviewed binding evidence: '+ref['path'])
    rows=[json.loads(s)for s in (ROOT/m['records']['path']).read_text().splitlines()]
    if len(rows)!=m['record_count']or len({r['id']for r in rows})!=len(rows):raise ValueError('binding count or identity changed')
    if any(r.get('adjudicated_by')!='root'or type(r.get('automatic_promotions'))is not int or r['automatic_promotions']!=0 for r in rows):raise ValueError('unreviewed binding')
    return rows,m

_algorithm=None
def algorithm():
    global _algorithm
    if _algorithm is None:
        spec=importlib.util.spec_from_file_location('_theory359_root_binding_index_v2',ROOT/'apoly/theory359_binding_search.py')
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        mod.inherited=sys.modules[__name__];mod.MANIFEST=MANIFEST
        _algorithm=mod
    return _algorithm

def query(question,*,limit=4,**intent):
    result=algorithm().query(question,limit=limit,**intent)
    result['authority']='advisory retrieval of root-reviewed literal359 registry; no execution or promotion'
    result['registry_version']='theory359-v2'
    return result
