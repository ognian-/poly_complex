"""Append-only current-context metadata revision; actual six ports unchanged."""
from copy import deepcopy
from pathlib import Path
from hashlib import sha256
from types import MappingProxyType
import json
from autonomous_runtime import verify_manifest
from theory360_live_search_current import AtlasObjectBoundSearch as Parent
from theory257_adjudication import ROOT,file_sha
EXTENSION_PATH='theory360-search-revision-dependencies.json'
EXTENSION_SHA='aade12a92d470502c7cad4d7e809def9673db567fa2d4abff16993ccc555125e'
CURRENT=dict(atlas='atlas-deltas/theory360-current/atlas/manifest.json',grammar='atlas-deltas/theory360/grammar-manifest.json',coordinates='theory360-coordinate-delta.json',registry='adjudication/theory267/operational-records-v1.jsonl.gz')
def verify_revision():
 verify_manifest(EXTENSION_PATH,EXTENSION_SHA)
 m=json.loads((ROOT/EXTENSION_PATH).read_text());s=(ROOT/'apoly/theory360_live_search_current_v2.py').read_text();active="EXTENSION_SHA='"+EXTENSION_SHA+"'"
 if s.count(active)!=1 or m['reviewed_unactivated_backend']['path']!='apoly/theory360_live_search_current_v2.py':raise ValueError('sole reviewed current-context activation required')
 if sha256(s.replace(active,"EXTENSION_SHA='PENDING'",1).encode()).hexdigest()!=m['reviewed_unactivated_backend']['sha256']:raise ValueError('changed context backend beyond activation')
class AtlasObjectBoundSearch(Parent):
 def __init__(self,*,given=(),use_catalogue=True,config=None):
  verify_revision();super().__init__(given=given,use_catalogue=use_catalogue,config=deepcopy(config or CURRENT))
  pins=dict(self._pins)
  for r in json.loads((ROOT/EXTENSION_PATH).read_text())['pins']:pins[r['path']]=r['sha256']
  for p in [EXTENSION_PATH,'apoly/theory360_live_search_current_v2.py']:pins[p]=file_sha(ROOT/p)
  self._pins=MappingProxyType(pins);self.verify()
 def verify(self):super().verify();verify_revision()
