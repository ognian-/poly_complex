"""Theory362 current data and advisory source extension of verified Theory361."""
from copy import deepcopy
from types import MappingProxyType

from theory361_live_search_current import AtlasObjectBoundSearch as Parent
from continuation_search_extension import (
    ExternalSourceCards, extension_pins, question_context, verify_extension)

EXTENSION_PATH='theory362-search-revision-dependencies.json'
EXTENSION_SHA='e829b7769483c84a154044812f5125eafd982445c29917768338d5085b545c51'
BACKEND_PATH='apoly/theory362_live_search_current.py'
CONTEXT_PATH='theory362-question-context-v1.json'
EXTERNAL_PATH='theory362-external-sourcecards-v1.json'
CURRENT=dict(atlas='atlas-deltas/theory362/atlas/manifest.json',
             grammar='atlas-deltas/theory362/grammar-manifest.json',
             coordinates='theory362-coordinate-delta.json',
             registry='adjudication/theory267/operational-records-v1.jsonl.gz')


def verify_revision():
    verify_extension(EXTENSION_PATH, EXTENSION_SHA, BACKEND_PATH)


class Source:
    def __init__(self, parent, verify):
        self.parent = parent
        self.verify = verify
        self.external = ExternalSourceCards(EXTERNAL_PATH)

    def __getattr__(self, name):
        return getattr(self.parent, name)

    def query(self, question, *, limit=4, **intent):
        self.verify()
        result = deepcopy(self.parent.query(question, limit=limit, **intent))
        result['retained_question_context'] = question_context(CONTEXT_PATH, question)
        result['current_root_adjudication'] = 'theory362-commitment-adjudication-v1.json'
        result['current_source_context_manifest'] = 'theory362-source-context-manifest-v1.json'
        result['reviewed_external_source_candidates'] = self.external.query(question, limit)
        result['continuation_authority_boundary'] = dict(
            main_integration='theory362-main-integration.md',
            publication='theory362-publication.json',
            inherited_native_rules_unchanged=True, new_native_rules=0,
            written_recipes_are_native_ports=False, automatic_promotions=0)
        self.verify()
        return result


class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        verify_revision()
        self._current362_source = None
        super().__init__(given=given, use_catalogue=use_catalogue,
                         config=deepcopy(config or CURRENT))
        combined = dict(self._pins)
        for path, expected in extension_pins(EXTENSION_PATH, BACKEND_PATH).items():
            if path in combined and combined[path] != expected:
                raise ValueError('conflicting inherited backend source pin: ' + path)
            combined[path] = expected
        self._pins = MappingProxyType(combined)
        self.verify()

    def verify(self):
        super().verify()
        verify_revision()

    @property
    def source(self):
        if self._current362_source is None:
            self.verify()
            self._current362_source = Source(Parent.source.fget(self), self.verify)
        return self._current362_source
