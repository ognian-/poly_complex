"""Current source-memory and guarded native construction, separately addressed."""
from copy import deepcopy
from types import MappingProxyType
import json
from dataclasses import asdict
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory260_search import ConfiguredQuestionSearch
from theory261_live_search import AtlasObjectBoundSearch as Parent
from theory264_live_search import catalogue as old_catalogue
from theory265_search import engine,clean

CURRENT={'atlas':'atlas-deltas/theory265/atlas/manifest.json',
    'grammar':'atlas-deltas/theory265/grammar-manifest.json',
    'coordinates':'theory265-coordinate-delta.json',
    'registry':'adjudication/theory265/operational-records-v1.jsonl.gz'}

def catalogue():
    d=json.loads((ROOT/'theory265-native-objects.json').read_text())
    for row in d['objects']:
        p=row['binding_evidence']
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('changed native binding evidence')
    return old_catalogue()+[{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')} for r in d['objects']]

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        self.source=ConfiguredQuestionSearch(deepcopy(config or CURRENT))
        pins=dict(self.source.pins)
        for p in ('apoly/theory265_live_search.py','theory265-native-objects.json','apoly/theory261_live_search.py'):
            pins[p]=file_sha(ROOT/p)
        self._pins=MappingProxyType(pins);self._issued={}

def build_catalogue():
    from theory264_plane_cover import FAMILY
    from theory265_ac_geometry import prospective_polygon
    context={'carrier_id':'t265-parameter-plane','support_ids':['00','10','01','11']}
    rows=[
      ('t265-measure','PositiveFeatureMeasure',{**context,'masses':[1,3,2,6],'features':[[0,0],[2,0],[0,3],[2,3]]},'theory265-inputs.md'),
      ('t265-parameter','ParameterTangent',{**context,'columns':[[1,0]]},'theory265-inputs.md'),
      ('t265-surface','SemistableSurfaceInput',{'family':FAMILY,'central_t':2,'unit_exponent':1},'theory265-hodge.md'),
      ('t265-cokernel','LinearCokernelInput',{'matrix':[[0,1,0],[0,0,0],[0,0,0]],'vector':[0,0,7]},'theory265-inputs.md'),
      ('t265-denominators','DenominatorFamilyInput',{'p':3,'c':1,'r':0,'s':2},'theory265-solid.md'),
      ('t265-null-word','NormalClosureIntroduction',{'source':[[1,2],[2]],'word':[1],
         'factors':[{'row':0,'sign':1,'conjugator':[]},{'row':1,'sign':-1,'conjugator':[]}]},'theory265-ac.md'),
      ('t265-polygon','EmbeddedPolygon',clean(asdict(prospective_polygon(6,3,2))),'theory265-ac.md')]
    install('theory265-native-objects.json',json_data({'schema':'Theory265NativeCatalogue-v1',
      'parent_catalogue':'theory264-native-objects.json','objects':[{'id':i,'type':t,'value':v,
      'binding_evidence':{'path':p,'sha256':file_sha(ROOT/p)},
      'authority':'main supplied structured input, not a generic atlas-record cast'} for i,t,v,p in rows],
      'automatic_promotions':0}))

if __name__=='__main__':build_catalogue()
