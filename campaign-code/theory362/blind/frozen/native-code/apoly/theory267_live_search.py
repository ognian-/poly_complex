"""Full historical source memory, distinct from typed native construction."""
from copy import deepcopy
from types import MappingProxyType
import ast,json
from pathlib import Path
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory260_search import ConfiguredQuestionSearch
from theory261_live_search import AtlasObjectBoundSearch as Parent
from theory266_live_search import catalogue as old_catalogue
from theory267_search import engine
from theory267_retrieval import DeterministicTextIndex

CURRENT={'atlas':'atlas-deltas/theory267/atlas/manifest-v3.json',
 'grammar':'atlas-deltas/theory267/grammar-manifest.json',
 'coordinates':'theory267-coordinate-delta.json',
 'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}

def catalogue():
    d=json.loads((ROOT/'theory267-native-objects-v2.json').read_text())
    for row in d['objects']:
        p=row['binding_evidence']
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('changed native binding evidence')
    return old_catalogue()+[{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')} for r in d['objects']]

def live_implementation_pins():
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
        # Only deterministic summation is made default. The failed lexical
        # anchor portfolio remains an experiment, never a production filter.
        for attr in ('metadata','reviewed'):
            old=getattr(self.source,attr)
            setattr(self.source,attr,DeterministicTextIndex(old.rows.values(),concepts=old.concepts))
        rid='coord-t235-transient-cycle'
        for index in (self.source.metadata,self.source.reviewed):
            if rid in index.rows:
                index.rows[rid]['source_interpretation_warning']={
                  'decision':'rejected-source-interpretation','evidence':'theory266-coordinate-erratum.json',
                  'reason':'source reports client census, not modulus/tail/cycle',
                  'replacement_has_different_carrier':'coord-t266-corrected-t235-census'}
        supplement=json.loads((ROOT/'theory267-coordinate-bindings.json').read_text())
        for row in supplement['bindings']:
            for index in (self.source.metadata,self.source.reviewed):
                if row['id'] in index.rows:
                    index.rows[row['id']]['coordinate_binding_supplement']=deepcopy(row)
        self._pins=MappingProxyType({**self.source.pins,**live_implementation_pins(),
                                    'theory266-coordinate-erratum.json':file_sha(ROOT/'theory266-coordinate-erratum.json'),
                                    'theory267-coordinate-bindings.json':file_sha(ROOT/'theory267-coordinate-bindings.json')})
        pins=dict(self._pins);path='theory267-native-objects-v2.json'
        while path:
            pins[path]=file_sha(ROOT/path);data=json.loads((ROOT/path).read_text())
            for row in data['objects']:
                p=row['binding_evidence'];pins[p['path']]=p['sha256']
            path=data.get('parent_catalogue')
        self._pins=MappingProxyType(pins);self._issued={}

def build_catalogue():
    rows=[
      ('t267-support-loss','SupportDescentInput',{'contraction':[[1,0,0],[0,1,0]],'detector':[[0,0,2]]},'theory267-hodge.md'),
      ('t267-support-descends','SupportDescentInput',{'contraction':[[1,0,0],[0,1,0]],'detector':[[3,-2,0]]},'theory267-hodge.md'),
      ('t267-nonunit','PolynomialLocalizationInput',{'q':[6,1,-2]},'theory267-solid.md'),
      ('t267-unit','PolynomialLocalizationInput',{'q':[1,0,1]},'theory267-solid.md'),
      ('t267-coefficient','CoefficientFalsifierInput',{'p':3,'denominator_power':7},'theory267-solid.md'),
      ('t267-native-mask','ACMaskInput',{'state':[[1,2],[2]],'spec':'sac-r8-v1'},'theory267-ac.md'),
      ('t267-native-exposure','ACExposureInput',{'source':[[-1,2,2,2,-1],[-1,2,1,2,-1]],
       'arm':'exposing','budget':4096,'named_budget':16384,'prefix_depth':3,'prefix_states':64},'theory267-ac.md')]
    install('theory267-native-objects-v2.json',json_data({'schema':'Theory267NativeCatalogue-v2',
      'retained_invalid_predecessor':'theory267-native-objects.json',
      'correction':'The two supplied detectors are single-row matrices, not flat vectors. Found in independent prevalidation audit; no prior successful live binding claimed.',
      'parent_catalogue':'theory266-native-objects.json','objects':[{'id':i,'type':t,'value':v,
        'binding_evidence':{'path':p,'sha256':file_sha(ROOT/p)},
        'authority':'main supplied literal input; not a generic atlas-record cast'} for i,t,v,p in rows],
      'automatic_promotions':0}))

if __name__=='__main__':build_catalogue()
