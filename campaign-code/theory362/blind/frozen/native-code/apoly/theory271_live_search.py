"""Lazy native search plus opt-in reviewed receiver reading portfolios."""
import ast
from pathlib import Path
from types import MappingProxyType
from theory270_live_search import AtlasObjectBoundSearch as Parent
from theory271_retrieval import ReceiverPortfolio
from theory257_adjudication import ROOT,file_sha

CURRENT={'atlas':'atlas-deltas/theory271/atlas/manifest.json',
 'grammar':'atlas-deltas/theory271/grammar-manifest.json',
 'coordinates':'theory271-coordinate-delta.json',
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

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        super().__init__(given=given,use_catalogue=use_catalogue,config=config or CURRENT)
        self.reading=ReceiverPortfolio()
        self._pins=MappingProxyType({**self._pins,**self.reading.pins,**local_pins()})
        self.verify()

    def source_proposals(self,question,scope,limit=8,polarity=None):
        self.verify()
        if scope not in self.reading.scopes:raise ValueError('unknown reviewed reading scope')
        a=self.source.metadata.search(question,64)['portfolio']
        b=self.source.reviewed.search(question,64)['portfolio']
        seen=set();pool=[]
        for pair in zip(a,b):
            for r in pair:
                if r['id']not in seen:pool.append(r);seen.add(r['id'])
        for r in a+b:
            if r['id']not in seen:pool.append(r);seen.add(r['id'])
        result=self.reading.select(question,scope,pool,limit,polarity)
        result['global_pool_counts']={'metadata':len(a),'reviewed_roles':len(b)}
        return result
