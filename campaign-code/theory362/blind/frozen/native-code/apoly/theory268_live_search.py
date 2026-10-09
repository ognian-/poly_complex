"""Current object-bound native search with inherited whole-atlas source memory."""
from copy import deepcopy
from types import MappingProxyType
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory267_live_search import AtlasObjectBoundSearch as Parent, catalogue as inherited
from theory268_search import engine, implementation_pins

CURRENT={'atlas':'atlas-deltas/theory268/atlas/manifest.json',
 'grammar':'atlas-deltas/theory268/grammar-manifest.json',
 'coordinates':'theory268-coordinate-delta.json',
 'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}

def catalogue():
    d=json.loads((ROOT/'theory268-native-objects.json').read_text())
    for row in d['objects']:
        p=row['binding_evidence']
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('changed T268 native evidence')
    return inherited()+[{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')} for r in d['objects']]

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        super().__init__(given=(),use_catalogue=False,config=config or CURRENT)
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        pins={**dict(self._pins),**implementation_pins(),
          'apoly/theory268_live_search.py':file_sha(ROOT/'apoly/theory268_live_search.py'),
          'theory268-native-objects.json':file_sha(ROOT/'theory268-native-objects.json')}
        for row in json.loads((ROOT/'theory268-native-objects.json').read_text())['objects']:
            p=row['binding_evidence'];pins[p['path']]=p['sha256']
        self._pins=MappingProxyType(pins)

def build_catalogue():
    rows=[('t268-fan4','ToricResolutionInput',{'m':4},'theory268-hodge.md'),
      ('t268-R','ToricCharacterInput',{'character':[1,0,0,1]},'theory268-hodge.md'),
      ('t268-double-R','ToricCharacterInput',{'character':[2,0,0,2]},'theory268-hodge.md'),
      ('t268-outer-denominator','OuterDenominatorInput',{'kind':'global_to_rowwise','proposed_bound':5,'p':3},'theory268-solid.md'),
      ('t268-swap','ACSwapInput',{'state':[[1],[2]],'i':0,'j':1},'theory268-ac.md')]
    install('theory268-native-objects.json',json_data({'schema':'Theory268NativeCatalogue-v1',
      'parent_catalogue':'theory267-native-objects-v2.json',
      'objects':[{'id':i,'type':t,'value':v,'binding_evidence':{'path':p,'sha256':file_sha(ROOT/p)},
                  'authority':'main supplied literal input, not generic record casting'} for i,t,v,p in rows],
      'automatic_promotions':0}))

if __name__=='__main__':build_catalogue()
