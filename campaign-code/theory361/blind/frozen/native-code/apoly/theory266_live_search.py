"""Current full source memory and separately bound native Theory266 inputs."""
from copy import deepcopy
from types import MappingProxyType
import ast,json
from pathlib import Path
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory260_search import ConfiguredQuestionSearch
from theory261_live_search import AtlasObjectBoundSearch as Parent
from theory265_live_search import catalogue as old_catalogue
from theory266_search import engine

CURRENT={'atlas':'atlas-deltas/theory266/atlas/manifest.json',
 'grammar':'atlas-deltas/theory266/grammar-manifest.json',
 'coordinates':'theory266-coordinate-delta.json',
 'registry':'adjudication/theory266/operational-records-v1.jsonl.gz'}

def catalogue():
    d=json.loads((ROOT/'theory266-native-objects.json').read_text())
    for row in d['objects']:
        p=row['binding_evidence']
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('changed native binding evidence')
    return old_catalogue()+[{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')} for r in d['objects']]

def live_implementation_pins():
    """Static local imports of retrieval, catalogue and execution, not dynamic imports."""
    pending=[Path(__file__).resolve()];seen={}
    while pending:
        path=pending.pop()
        if path in seen:continue
        seen[path]=file_sha(path)
        for node in ast.walk(ast.parse(path.read_bytes())):
            names=([node.module] if isinstance(node,ast.ImportFrom) and node.module else
                   [a.name for a in node.names] if isinstance(node,ast.Import) else [])
            for name in names:
                local=ROOT/'apoly'/(name.split('.')[0]+'.py')
                if local.is_file():pending.append(local)
    return {p.relative_to(ROOT).as_posix():h for p,h in sorted(seen.items())}

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        self.source=ConfiguredQuestionSearch(deepcopy(config or CURRENT))
        # Retain rejected history visibly. Neither metadata nor source memory
        # can promote this old numeric tuple into a valid mathematical profile.
        rid='coord-t235-transient-cycle'
        for index in (self.source.metadata,self.source.reviewed):
            if rid in index.rows:
                index.rows[rid]['source_interpretation_warning']={
                  'decision':'rejected-source-interpretation','evidence':'theory266-coordinate-erratum.json',
                  'reason':'source reports client census, not modulus/tail/cycle',
                  'replacement_has_different_carrier':'coord-t266-corrected-t235-census'}
        pins={**self.source.pins,**live_implementation_pins()}
        for p in ('apoly/theory266_live_search.py','theory266-native-objects.json',
                  'apoly/theory261_live_search.py','theory266-coordinate-erratum.json'):
            pins[p]=file_sha(ROOT/p)
        path='theory266-native-objects.json'
        while path:
            pins[path]=file_sha(ROOT/path)
            data=json.loads((ROOT/path).read_text())
            for row in data['objects']:
                p=row['binding_evidence'];pins[p['path']]=p['sha256']
            path=data.get('parent_catalogue')
        self._pins=MappingProxyType(pins);self._issued={}

def build_catalogue():
    from theory266_hodge import pilot
    from theory264_plane_cover import FAMILY
    rows=[
      ('t266-pairing','PolarizedRetractionInput',pilot()['input'],'theory266-hodge.md'),
      ('t266-detector','SourceCoinvariantDetector',{'source_detector':[[0,0,1,0],[0,0,0,1]],'source_vector':[0,0,0,1]},'theory266-hodge.md'),
      ('t266-join','NamedJoinInput',{'family':FAMILY,'central_t':2,'unit_exponent':1},'theory266-hodge.md'),
      ('t266-tower','GrowingSolidTowerInput',{'m':7},'theory266-solid.md'),
      ('t266-tail','SolidNilpotentInput',{'precision':9,'rows':11},'theory266-solid.md'),
      ('t266-denominators','GrowingDenominatorInput',{'p':3,'c':0,'r':1,'s':0},'theory266-solid.md'),
      ('t266-raw-AC','ACRawAcquisitionInput',{'source':[[2,-1,-1,-2,1],[1,1,2,1,1]],
        'acquisition_limits':{'max_row_generator_scans':4,'max_occurrence_rewrites':40,'max_intermediate_word_length':160},
        'native_budget':4096,'native_limits':{'max_path_length':300,'max_total_relator_length':180,'max_work':20000}},'theory266-ac.md')]
    install('theory266-native-objects.json',json_data({'schema':'Theory266NativeCatalogue-v1',
      'parent_catalogue':'theory265-native-objects.json','objects':[{'id':i,'type':t,'value':v,
        'binding_evidence':{'path':p,'sha256':file_sha(ROOT/p)},
        'authority':'main supplied explicit input; not a generic atlas-record cast'} for i,t,v,p in rows],
      'automatic_promotions':0}))

if __name__=='__main__':build_catalogue()
