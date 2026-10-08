"""Actual359 atlas and receiver-aware retrieval, preserving source federation."""
from copy import deepcopy
from types import MappingProxyType
from theory358_live_search_current import AtlasObjectBoundSearch as Parent
from theory359_adjudication import query as bindings
from theory359_interfaces import engine
from theory269_live_search import catalogue
from theory257_adjudication import ROOT,file_sha
CURRENT=dict(atlas='atlas-deltas/theory359-addendum/atlas/manifest.json',grammar='atlas-deltas/theory359-addendum/grammar-manifest.json',coordinates='theory359-addendum-coordinate-delta.json',registry='adjudication/theory267/operational-records-v1.jsonl.gz')

class Source:
    def __init__(self,parent,verify):self.parent=parent;self.verify=verify
    def __getattr__(self,name):return getattr(self.parent,name)
    def query(self,question,*,limit=4,**intent):
        binding_result=bindings(question,limit=limit,**intent)
        if binding_result['status'] in {'conflicting-declared-intent','declared-intent-not-visible'}:
            raise ValueError(binding_result['status'])
        self.verify()
        result=deepcopy(self.parent.query(question,limit=limit))
        result['current_manual_receiver_bindings']=binding_result
        result['retained_question_context']=question_context(question)
        self.verify()
        return result

def question_context(question):
    import json
    inventory=json.loads((ROOT/'theory359-question-context.json').read_text())
    return {'authority':'root-reviewed source identity and receiver obligations; advisory, no inferred native input',
            'automatic_promotions':0,'query_variant':'exact original registered question context',
            'rows':[r for r in inventory['rows'] if r['question']==question]}

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self._current359_source=None
        super().__init__(given=(),use_catalogue=False,config=deepcopy(config or CURRENT))
        self.native=engine((catalogue()if use_catalogue else [])+deepcopy(list(given)))
        pins={**self._pins,**self.native._pins}
        for p in ['apoly/theory359_live_search_current.py','apoly/theory359_adjudication.py','apoly/theory359_binding_search.py','adjudication/theory359/manifest.json','theory359-question-context.json']:pins[p]=file_sha(ROOT/p)
        self._pins=MappingProxyType(pins);self._current359_source=None;self.verify()
    @property
    def source(self):
        if self._current359_source is None:self._current359_source=Source(super().source,self.verify)
        return self._current359_source
