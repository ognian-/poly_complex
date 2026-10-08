"""Current atlas retrieval with reviewed finite-precision/residual constructors."""
from copy import deepcopy
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha
from theory260_search import ConfiguredQuestionSearch
from theory261_live_search import AtlasObjectBoundSearch as Parent, catalogue as old_catalogue
from theory262_search import engine

CURRENT={'atlas':'atlas-deltas/theory262/atlas/manifest-v2.json',
 'grammar':'atlas-deltas/theory262/grammar-manifest-v2.json',
 'coordinates':'theory262-coordinate-delta-v2.json',
 'registry':'adjudication/theory262/operational-records-v1.jsonl.gz'}

def catalogue():
    import json
    d=json.loads((ROOT/'theory262-native-objects-v2.json').read_text())
    for r in d['objects']:
        p=r['binding_evidence'];assert file_sha(ROOT/p['path'])==p['sha256']
    return old_catalogue()+[{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')} for r in d['objects']]

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        self.source=ConfiguredQuestionSearch(deepcopy(config or CURRENT))
        pins=dict(self.source.pins)
        for p in ('apoly/theory262_live_search.py','theory262-native-objects-v2.json','apoly/theory261_live_search.py'):
            pins[p]=file_sha(ROOT/p)
        self._pins=MappingProxyType(pins);self._issued={}
