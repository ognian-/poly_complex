"""Current Theory361 data and literal services with guarded advisory retrieval."""
from copy import deepcopy
import json
from types import MappingProxyType
from theory257_adjudication import ROOT
from theory360_live_search_current_v2 import AtlasObjectBoundSearch as Parent
from theory359_live_search_current_v2 import clarify
from theory358_live_search_current import AtlasObjectBoundSearch as SourceAncestor
from theory361_adjudication import query as bindings
from theory361_interfaces import engine
from theory361_services import verify as verify_services, pins as service_pins
from theory269_live_search import catalogue
from theory361_source import DirectQuestionSearch

CURRENT=dict(atlas='atlas-deltas/theory361-current/atlas/manifest.json',
             grammar='atlas-deltas/theory361-compact/grammar-manifest.json',
             coordinates='theory361-compact-coordinate-delta.json',
             registry='adjudication/theory267/operational-records-v1.jsonl.gz')


def question_context(question):
    inventory=json.loads((ROOT/'theory361-question-context-v3.json').read_text())
    return dict(authority='root-reviewed full-question/source-identity context; advisory, no inferred input',
                automatic_promotions=0, query_variant='exact original registered question context',
                rows=[r for r in inventory['rows'] if r['question'] == question])


class Source:
    def __init__(self, parent, verify): self.parent=parent; self.verify=verify
    def __getattr__(self, name): return getattr(self.parent, name)
    def query(self, question, *, limit=4, **intent):
        self.verify()
        found=bindings(question, limit=limit, **intent)
        if found['status'] in {'conflicting-declared-intent', 'declared-intent-not-visible'}:
            raise ValueError(found['status'])
        result=clarify(deepcopy(self.parent.query(question, limit=limit)))
        result['current_manual_receiver_bindings']=found
        result['retained_question_context']=question_context(question)
        result['current_root_adjudication']='theory361-commitment-adjudication-v3.json'
        result['root_admission_evidence_refinement']=dict(
            path='theory360-admission-evidence-refinement.json',
            authority='inherited root-reviewed Theory360 evidence refinement; historical scoped claims only',
            automatic_promotions=0)
        result['reviewed_portable_native_contracts']=dict(
            manifest='theory361-mechanism-contracts.json', automatic_promotions=0,
            automatic_receiver_adapter=False, proposal_service_extension=False)
        result['source_context_refinement']=dict(
            path='theory361-source-context-refinement.json', automatic_promotions=0)
        result['compact_guard_refinement']=dict(
            path='theory361-compact-guard-refinement.json',
            authority='current root receiver guard qualification; no inferred marked maps',
            automatic_promotions=0)
        result['source_excerpt_pin_refinement']=dict(
            path='theory361-source-excerpt-pin-refinement.json', automatic_promotions=0)
        result['candidate_evidence_refinement']=dict(
            path='theory361-candidate-evidence-refinement.json', automatic_promotions=0)
        self.verify()
        return result


class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        verify_services()
        self._current361_source=None
        super().__init__(given=(), use_catalogue=False, config=deepcopy(config or CURRENT))
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        combined=dict(self._pins)
        for path, expected in service_pins().items():
            if path in combined and combined[path] != expected:
                raise ValueError('conflicting inherited backend source pin: '+path)
            combined[path]=expected
        self._pins=MappingProxyType(combined)
        self.verify()

    def verify(self):
        super().verify()
        verify_services()

    @property
    def source(self):
        if self._current361_source is None:
            self.verify()
            if self._eager is None:
                source=DirectQuestionSearch(self.config)
                try:
                    for path, expected in source.pins.items():
                        if self._pins.get(path) != expected:
                            raise ValueError('source dependency missing or changed: '+path)
                    self.verify()
                except BaseException:
                    source.close()
                    raise
                self._eager=source
            # The complete registry handles intent; inherited358 source federation
            # preserves old cards without entering frozen359/360 intent wrappers.
            self._current361_source=Source(SourceAncestor.source.fget(self), self.verify)
        return self._current361_source
