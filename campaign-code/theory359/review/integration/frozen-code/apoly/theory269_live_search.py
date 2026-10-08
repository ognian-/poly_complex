"""Theory269 current data federation and explicitly supplied native operands."""
from copy import deepcopy
from types import MappingProxyType
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory268_live_search import AtlasObjectBoundSearch as Parent,catalogue as inherited
from theory269_search import engine,implementation_pins,discover
from theory269_source_annotations import apply_clarifications

CURRENT={'atlas':'atlas-deltas/theory269/atlas/manifest.json',
 'grammar':'atlas-deltas/theory269/grammar-manifest.json',
 'coordinates':'theory269-coordinate-delta.json',
 'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}

def catalogue():
    d=json.loads((ROOT/'theory269-native-objects.json').read_text())
    for row in d['objects']:
        p=row['binding_evidence']
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('changed T269 evidence')
    return inherited()+[{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')} for r in d['objects']]

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        super().__init__(given=(),use_catalogue=False,config=config or CURRENT)
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        interpretation=json.loads((ROOT/'theory269-source-clarifications.json').read_text())
        apply_clarifications(self.source,interpretation)
        pins={**dict(self._pins),**implementation_pins(),
          'apoly/theory269_live_search.py':file_sha(ROOT/'apoly/theory269_live_search.py'),
          'apoly/theory269_source_annotations.py':file_sha(ROOT/'apoly/theory269_source_annotations.py'),
          'theory269-source-clarifications.json':file_sha(ROOT/'theory269-source-clarifications.json'),
          'theory269-native-objects.json':file_sha(ROOT/'theory269-native-objects.json')}
        for row in json.loads((ROOT/'theory269-native-objects.json').read_text())['objects']:
            p=row['binding_evidence'];pins[p['path']]=p['sha256']
        self._pins=MappingProxyType(pins)
    def interfaces(self,output_sort,limit=16):
        self.verify();return discover(self.native,output_sort,limit)

def build_catalogue():
    rows=[('t269-endpoint','EndpointChartInput',{'block':'first','chart':'slope'},'theory269-hodge.md'),
      ('t269-Roos','FiniteJordanRoosInput',{'size':3,'period':2},'theory269-solid.md'),
      ('t269-AC','OrientedACSearchInput',{'source':[[-1],[1,2]],'target':[[1],[2]],'atoms':3,'peak':5,'work':20,'budget':384},'theory269-ac.md')]
    install('theory269-native-objects.json',json_data({'schema':'Theory269NativeCatalogue-v1','parent_catalogue':'theory268-native-objects.json',
      'objects':[{'id':i,'type':t,'value':v,'binding_evidence':{'path':p,'sha256':file_sha(ROOT/p)},
        'authority':'main supplied literal input, not historical source casting'} for i,t,v,p in rows],
      'automatic_promotions':0}))

if __name__=='__main__':build_catalogue()
