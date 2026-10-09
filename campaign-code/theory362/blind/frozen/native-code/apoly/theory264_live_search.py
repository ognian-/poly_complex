"""Current source-memory plus independently requested, bound native search."""
from copy import deepcopy
from types import MappingProxyType
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory260_search import ConfiguredQuestionSearch
from theory261_live_search import AtlasObjectBoundSearch as Parent
from theory263_live_search import catalogue as old_catalogue
from theory264_search import engine

CURRENT = {'atlas':'atlas-deltas/theory264/atlas/manifest.json',
    'grammar':'atlas-deltas/theory264/grammar-manifest.json',
    'coordinates':'theory264-coordinate-delta.json',
    'registry':'adjudication/theory264/operational-records-v1.jsonl.gz'}


def catalogue():
    data = json.loads((ROOT/'theory264-native-objects.json').read_text())
    for row in data['objects']:
        pin = row['binding_evidence']
        if file_sha(ROOT/pin['path']) != pin['sha256']:
            raise ValueError('changed native evidence')
    return old_catalogue()+[{k:deepcopy(v) for k,v in row.items() if k in ('id','type','value','names')}
                            for row in data['objects']]


class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        self.native = engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        self.source = ConfiguredQuestionSearch(deepcopy(config or CURRENT))
        pins = dict(self.source.pins)
        for p in ('apoly/theory264_live_search.py','apoly/theory264_search.py',
                  'theory264-native-objects.json','apoly/theory261_live_search.py'):
            pins[p] = file_sha(ROOT/p)
        self._pins = MappingProxyType(pins); self._issued = {}


def build_catalogue():
    from theory264_plane_cover import FAMILY
    from theory264_transport import fixture
    context = {'carrier_id':'t264-square-product', 'support_ids':['00','10','01','11']}
    rows = [
        ('t264-measure','PositiveFeatureMeasure', {**context,'masses':[1,3,2,6],
            'features':[[0,0],[2,0],[0,3],[2,3]]},'theory264-fisher.md'),
        ('t264-statistic','FiniteStatistic',{**context,'labels':[0,1,0,1]},'theory264-fisher.md'),
        ('t264-plane','PlaneCoverTransportInput',{'unit_exponent':1,'central_t':2,
            'reduced_source':False,'family':FAMILY},'theory264-plane-cover.md'),
        ('t264-triangle','CoherentRoosInput',fixture(3),'theory264-transport.md'),
        ('t264-ac-disks','ACReplayInput',{'source':[[-1],[-2]],'moves':[0,1],
            'spec':'ac-r2-v1','target':[[1],[2]]},'theory264-ac.md')]
    install('theory264-native-objects.json',json_data({'schema':'Theory264NativeCatalogue-v1',
        'objects':[{'id':i,'type':t,'value':v,
            'binding_evidence':{'path':p,'sha256':file_sha(ROOT/p)},
            'authority':'main supplied structured input, not a historical record cast'} for i,t,v,p in rows],
        'parent_catalogue':'theory263-native-objects.json','automatic_promotions':0}))

if __name__ == '__main__': build_catalogue()
