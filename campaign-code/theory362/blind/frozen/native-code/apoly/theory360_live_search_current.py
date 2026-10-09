"""Current actual360 ports and append-only atlas, guarded source federation."""
from copy import deepcopy
from types import MappingProxyType
import json
from theory359_live_search_current_v2 import AtlasObjectBoundSearch as Parent,clarify
from theory358_live_search_current import AtlasObjectBoundSearch as SourceAncestor
from theory360_adjudication import query as bindings
from theory360_interfaces import engine
from theory269_live_search import catalogue
from theory257_adjudication import ROOT,file_sha
CURRENT=dict(atlas='atlas-deltas/theory360/atlas/manifest.json',grammar='atlas-deltas/theory360/grammar-manifest.json',coordinates='theory360-coordinate-delta.json',registry='adjudication/theory267/operational-records-v1.jsonl.gz')
def question_context(question):
 inventory=json.loads((ROOT/'theory360-question-context-v3.json').read_text())
 return dict(authority='root-reviewed fullquestion/sourceidentity context; advisory, no inferred input',automatic_promotions=0,query_variant='exact original registered question context',rows=[r for r in inventory['rows'] if r['question']==question])
class Source:
 def __init__(self,parent,verify):self.parent=parent;self.verify=verify
 def __getattr__(self,name):return getattr(self.parent,name)
 def query(self,question,*,limit=4,**intent):
  found=bindings(question,limit=limit,**intent)
  if found['status']in{'conflicting-declared-intent','declared-intent-not-visible'}:raise ValueError(found['status'])
  self.verify();result=clarify(deepcopy(self.parent.query(question,limit=limit)))
  result['current_manual_receiver_bindings']=found
  result['retained_question_context']=question_context(question)
  result['root_admission_evidence_refinement']=dict(path='theory360-admission-evidence-refinement.json',sha256=file_sha(ROOT/'theory360-admission-evidence-refinement.json'),authority='root-reviewed provisional-prose evidence resolution; no mathematical result changed',automatic_promotions=0)
  result['reviewed_portable_native_contracts']=dict(manifest='theory360-mechanism-contracts.json',automatic_promotions=0,automatic_receiver_adapter=False,proposal_service_extension=False)
  self.verify();return result
class AtlasObjectBoundSearch(Parent):
 def __init__(self,*,given=(),use_catalogue=True,config=None):
  self._current360_source=None
  super().__init__(given=(),use_catalogue=False,config=deepcopy(config or CURRENT))
  self.native=engine((catalogue()if use_catalogue else [])+deepcopy(list(given)))
  pins={**self._pins,**self.native._pins}
  for p in ['apoly/theory360_live_search_current.py','apoly/theory360_adjudication.py','adjudication/theory360/manifest.json','theory360-question-context-v3.json','theory360-mechanism-contracts.json','theory360-admission-evidence-refinement.json','theory360-coordinate-conventions.json']:pins[p]=file_sha(ROOT/p)
  self._pins=MappingProxyType(pins);self._current360_source=None;self.verify()
 @property
 def source(self):
  if self._current360_source is None:
   # The359 wrappers hard-reject declarations outside their frozenregistry.
   # The358 federation remains inherited; our full69registry owns exactintent
   # before it. No weakening or retrospective oldregistry mutation occurs.
   self._current360_source=Source(SourceAncestor.source.fget(self),self.verify)
  return self._current360_source
