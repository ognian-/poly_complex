"""T275 mathematical data; unchanged reviewed native and reading surfaces."""
from types import MappingProxyType
from theory257_adjudication import ROOT, file_sha
from theory274_live_search_current import AtlasObjectBoundSearch as Parent

CURRENT = {
    'atlas': 'atlas-deltas/theory275/atlas/manifest.json',
    'grammar': 'atlas-deltas/theory275/grammar-manifest.json',
    'coordinates': 'theory275-coordinate-delta.json',
    'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz',
}

class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        super().__init__(given=given, use_catalogue=use_catalogue, config=config or CURRENT)
        path='apoly/theory275_live_search_current.py'
        self._pins=MappingProxyType({**self._pins,path:file_sha(ROOT/path)})
        self.verify()
