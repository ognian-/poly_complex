"""Theory283 supplied pole geometry, with the parent query defaults unchanged."""
from copy import deepcopy
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha
from theory282_live_search_current import AtlasObjectBoundSearch as Parent
from theory269_live_search import catalogue
from theory283_native import engine,pins

CURRENT={'atlas':'atlas-deltas/theory283/atlas/manifest.json',
 'grammar':'atlas-deltas/theory283/grammar-manifest.json',
 'coordinates':'theory283-coordinate-delta.json',
 'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        super().__init__(given=(),use_catalogue=use_catalogue,config=config or CURRENT)
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        path='apoly/theory283_live_search_current.py'
        self._pins=MappingProxyType({**self._pins,**pins(),path:file_sha(ROOT/path)})
        self.verify()
