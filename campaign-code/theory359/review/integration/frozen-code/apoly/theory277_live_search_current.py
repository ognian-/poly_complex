"""Reviewed T277 data and one explicit, finite weighted-root constructor."""
from copy import deepcopy
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha
from theory276_live_search_current import AtlasObjectBoundSearch as Parent
from theory269_live_search import catalogue
from theory277_native import engine,pins

CURRENT={
    'atlas':'atlas-deltas/theory277/atlas/manifest.json',
    'grammar':'atlas-deltas/theory277/grammar-manifest.json',
    'coordinates':'theory277-coordinate-delta.json',
    'registry':'adjudication/theory267/operational-records-v1.jsonl.gz',
}

class AtlasObjectBoundSearch(Parent):
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        # The parent receiver cannot validate a newly declared raw sort.
        # Preserve its source/pin lifecycle, then build the reviewed extension.
        super().__init__(given=(),use_catalogue=use_catalogue,config=config or CURRENT)
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        path='apoly/theory277_live_search_current.py'
        self._pins=MappingProxyType({**self._pins,**pins(),path:file_sha(ROOT/path)})
        self.verify()
