"""Current live search: broad source memory and separately bound exact receivers."""
from copy import deepcopy
from types import MappingProxyType
import json
from theory257_adjudication import ROOT,file_sha
from theory260_search import ConfiguredQuestionSearch
from theory261_live_search import AtlasObjectBoundSearch as Parent
from theory262_live_search import catalogue as old_catalogue
from theory263_search import engine

CURRENT={'atlas':'atlas-deltas/theory263/atlas/manifest.json',
 'grammar':'atlas-deltas/theory263/grammar-manifest.json',
 'coordinates':'theory263-coordinate-delta.json',
 'registry':'adjudication/theory263/operational-records-v1.jsonl.gz'}

def catalogue():
    d=json.loads((ROOT/'theory263-native-objects.json').read_text())
    for r in d['objects']:
        p=r['binding_evidence'];assert file_sha(ROOT/p['path'])==p['sha256']
    return old_catalogue()+[{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')} for r in d['objects']]

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        self.source=ConfiguredQuestionSearch(deepcopy(config or CURRENT))
        pins=dict(self.source.pins)
        for p in ('apoly/theory263_live_search.py','theory263-native-objects.json','apoly/theory261_live_search.py'):
            pins[p]=file_sha(ROOT/p)
        self._pins=MappingProxyType(pins);self._issued={}

def build_catalogue():
    from theory257_adjudication import install,json_data
    from theory263_comparison import fixture as comparison
    from theory263_metric import fixture as metric
    from theory263_leaf_trees import fixture as leaf
    from theory263_transport import fixture as transport
    objects=[]
    for i,t,v,doc in (
      ('t263-swap','PrescribedComparisonInput',comparison(),'theory263-comparison.md'),
      ('t263-conflict','PrescribedComparisonInput',comparison(conflict=True),'theory263-comparison.md'),
      ('t263-shortcut','MetricFoldInput',metric(),'theory263-metric.md'),
      ('t263-leaf-rank-one','LeafTreeInput',leaf(),'theory263-leaf-trees.md'),
      ('t263-two-order','FilteredRoosTransportInput',transport(3),'theory263-transport.md')):
        objects.append({'id':i,'type':t,'value':v,'binding_evidence':{'path':doc,'sha256':file_sha(ROOT/doc)},
          'authority':'explicit main-supplied native fixture; not a generic historical record binding'})
    install('theory263-native-objects.json',json_data({'schema':'Theory263NativeCatalogue-v1',
      'objects':objects,'parent_catalogue':'theory262-native-objects-v2.json','automatic_promotions':0}))

if __name__=='__main__':build_catalogue()
