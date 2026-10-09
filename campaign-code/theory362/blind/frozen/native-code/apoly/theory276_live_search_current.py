"""T276 reviewed mathematical data; no automatic native rule promotion."""
from types import MappingProxyType
from theory257_adjudication import ROOT, file_sha
from theory275_live_search_current import AtlasObjectBoundSearch as Parent

CURRENT = {
    'atlas': 'atlas-deltas/theory276/atlas/manifest.json',
    'grammar': 'atlas-deltas/theory276/grammar-manifest.json',
    'coordinates': 'theory276-coordinate-delta.json',
    'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz',
}

class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        super().__init__(given=given, use_catalogue=use_catalogue, config=config or CURRENT)
        path='apoly/theory276_live_search_current.py'
        self._pins=MappingProxyType({**self._pins,path:file_sha(ROOT/path)})
        self.verify()
