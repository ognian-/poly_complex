"""T274 authoritative data; inherited reviewed reading and native semantics."""
from types import MappingProxyType
from theory257_adjudication import ROOT, file_sha
from theory273_live_search_current import AtlasObjectBoundSearch as Parent

CURRENT = {
    'atlas': 'atlas-deltas/theory274/atlas/manifest.json',
    'grammar': 'atlas-deltas/theory274/grammar-manifest.json',
    'coordinates': 'theory274-coordinate-delta.json',
    'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz',
}

class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        super().__init__(given=given, use_catalogue=use_catalogue, config=config or CURRENT)
        path = 'apoly/theory274_live_search_current.py'
        self._pins = MappingProxyType({**self._pins, path: file_sha(ROOT / path)})
        self.verify()
