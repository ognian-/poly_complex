"""Theory290 current atlas and explicit receiver construction services."""
from copy import deepcopy
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha
from theory289_live_search_current import AtlasObjectBoundSearch as Parent
from theory269_live_search import catalogue
from theory290_native import engine,pins
CURRENT={'atlas':'atlas-deltas/theory290/atlas/manifest.json',
 'grammar':'atlas-deltas/theory290/grammar-manifest.json',
 'coordinates':'theory290-coordinate-delta.json',
 'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        super().__init__(given=(),use_catalogue=use_catalogue,config=config or CURRENT)
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        p='apoly/theory290_live_search_current.py'
        self._pins=MappingProxyType({**self._pins,**pins(),p:file_sha(ROOT/p)})
        self.verify()
