"""Lazy advisory source memory; exact native planning needs no text index.

Lazy means unmaterialized, not unpinned. All configured source artifacts and
the implementation closure are checked before issuance and before execution.
"""
import ast,json
from copy import deepcopy
from pathlib import Path
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha
from theory261_live_search import AtlasObjectBoundSearch as Methods
from theory261_search import digest
from theory258_lowering import QuestionLowerer
from theory269_live_search import AtlasObjectBoundSearch as Eager,catalogue
from theory269_search import discover
from theory270_search import engine

CURRENT={'atlas':'atlas-deltas/theory270/atlas/manifest.json',
 'grammar':'atlas-deltas/theory270/grammar-manifest.json',
 'coordinates':'theory270-coordinate-delta.json',
 'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}

def local_pins():
    pending=[Path(__file__).resolve()];seen={}
    while pending:
        path=pending.pop()
        if path in seen:continue
        seen[path]=file_sha(path)
        for node in ast.walk(ast.parse(path.read_bytes())):
            names=([node.module] if isinstance(node,ast.ImportFrom) and node.module else
              [a.name for a in node.names] if isinstance(node,ast.Import) else [])
            for name in names:
                p=ROOT/'apoly'/(name.split('.')[0]+'.py')
                if p.is_file():pending.append(p)
    return {str(p.relative_to(ROOT)):h for p,h in seen.items()}

class AtlasObjectBoundSearch(Methods):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self.config=deepcopy(config or CURRENT);self._eager=None;self._closed=False
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        pins={**local_pins(),**QuestionLowerer().pins}
        for p in self.config.values():pins[p]=file_sha(ROOT/p)
        coord=json.loads((ROOT/self.config['coordinates']).read_text())
        pins[coord['jsonl']]=file_sha(ROOT/coord['jsonl'])
        for p in ('theory266-coordinate-erratum.json','theory267-coordinate-bindings.json',
                  'theory269-source-clarifications.json'):
            pins[p]=file_sha(ROOT/p)
        path='theory269-native-objects.json'
        while path:
            pins[path]=file_sha(ROOT/path);d=json.loads((ROOT/path).read_text())
            for row in d['objects']:
                p=row['binding_evidence'];pins[p['path']]=p['sha256']
            path=d.get('parent_catalogue')
        self._pins=MappingProxyType(pins);self._issued={}
        self.verify()

    def verify(self):
        if self._closed:raise ValueError('closed live instance')
        super().verify()

    @property
    def source(self):
        self.verify()
        if self._eager is None:
            parent=Eager(given=(),use_catalogue=False,config=self.config)
            try:
                parent.verify()
                for p,h in parent._pins.items():
                    if self._pins.get(p)!=h:raise ValueError('unbound lazy dependency: '+p)
            except BaseException:
                parent.close();raise
            self._eager=parent
        return self._eager.source

    @property
    def source_materialized(self):return self._eager is not None

    def interfaces(self,output_sort,limit=16):
        self.verify();return discover(self.native,output_sort,limit)

    def propose(self,question,*,max_steps=4,include_source=False):
        self.verify()
        if type(include_source)is not bool:raise ValueError('literal include_source flag required')
        text=question if isinstance(question,str) else json.dumps(question,sort_keys=True)
        source=(self.source.query(text) if include_source else
          {'status':'not-requested','materialized':self.source_materialized,
           'reason':'structured native planning does not use advisory text matches',
           'not_a_no_path_result':True,'automatic_promotions':0})
        translated=self.native.translate(question)
        plan=self.native.plan(translated['goal'],max_steps=max_steps) if translated['status']=='bound' else None
        result=deepcopy({'schema':'Theory270LazyObjectEnvelope-v1','question':question,
          'source_retrieval':source,'translation':translated,'construction_plan':plan,
          'source_pins':dict(self._pins),'automatic_promotions':0,
          'channels':'lazy advisory retrieval and supplied native construction stay separate',
          'generic_record_to_port_binding':False})
        result['envelope_digest']=digest(result);self._issued[result['envelope_digest']]=True
        if len(self._issued)>128:self._issued.pop(next(iter(self._issued)))
        return result

    def close(self):
        if self._eager is not None:self._eager.close()
        self._eager=None;self._closed=True
