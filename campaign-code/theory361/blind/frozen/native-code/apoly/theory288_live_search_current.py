"""Theory288 current atlas; shifted contour and dual-path literal services."""
from copy import deepcopy
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha
from theory287_live_search_current import AtlasObjectBoundSearch as Parent
from theory269_live_search import catalogue
from theory288_native import engine,pins
CURRENT={'atlas':'atlas-deltas/theory288/atlas/manifest.json',
 'grammar':'atlas-deltas/theory288/grammar-manifest.json',
 'coordinates':'theory288-coordinate-delta.json',
 'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        super().__init__(given=(),use_catalogue=use_catalogue,config=config or CURRENT)
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        p='apoly/theory288_live_search_current.py'
        self._pins=MappingProxyType({**self._pins,**pins(),p:file_sha(ROOT/p)})
        self.verify()
