"""Current358 native atlas, maintained manual bindings and advisory literature."""
from copy import deepcopy
from types import MappingProxyType
from theory357_live_search_current import AtlasObjectBoundSearch as Parent
from theory358_adjudication import query as bindings
from theory358_interfaces import engine
from theory269_live_search import catalogue
from theory257_adjudication import ROOT,file_sha

CURRENT=dict(atlas='atlas-deltas/theory358-addendum/atlas/manifest.json',
             grammar='atlas-deltas/theory358-addendum/grammar-manifest.json',
             coordinates='theory358-addendum-coordinate-delta.json',
             registry='adjudication/theory267/operational-records-v1.jsonl.gz')


class Source:
    def __init__(self,parent):self.parent=parent
    def __getattr__(self,name):return getattr(self.parent,name)
    def query(self,question,*,limit=4):
        result=self.parent.query(question,limit=limit)
        result['current_manual_receiver_bindings']=bindings(question,limit=limit)
        result['reviewed_proposal_service'].update(module='theory358_mechanisms')
        return result


class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self._current358_source=None
        super().__init__(given=(),use_catalogue=False,config=deepcopy(config or CURRENT))
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        pins={**self._pins,**self.native._pins}
        for path in ['apoly/theory358_live_search_current.py','apoly/theory358_adjudication.py',
                     'apoly/theory358_mechanisms.py','adjudication/theory358/manifest.json']:
            pins[path]=file_sha(ROOT/path)
        self._pins=MappingProxyType(pins)
        self._current358_source=None
        self.verify()

    @property
    def source(self):
        if self._current358_source is None:self._current358_source=Source(super().source)
        return self._current358_source
