"""Post-review guards around the prospectively frozen T271 search backend.

The frozen ranker, original experiment and native engine are unchanged.
This facade validates before expensive retrieval and pins every selected
source, including unknown audit records, before issuing a reading proposal.
"""
from pathlib import Path
from types import MappingProxyType

from theory257_adjudication import ROOT, file_sha
from theory271_live_search import AtlasObjectBoundSearch as Frozen
from theory271_live_search import CURRENT


class AtlasObjectBoundSearch(Frozen):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        super().__init__(given=given, use_catalogue=use_catalogue, config=config)
        wrapper = str(Path(__file__).resolve().relative_to(ROOT))
        self._wrapper_pin = {wrapper: file_sha(ROOT / wrapper)}
        self._pins = MappingProxyType({**self._pins, **self._wrapper_pin})
        self.verify()

    def source_proposals(self, question, scope, limit=8, polarity=None):
        # Reject invalid direct-API requests before either global index is
        # materialized/searched. The CLI has its own independent cap checks.
        if type(question) is not str or not question.strip():
            raise ValueError('nonempty reading question required')
        if type(limit) is not int or not 1 <= limit <= 16:
            raise ValueError('literal bounded review limit required')
        if polarity not in (None, 'supplied-witness', 'condition', 'separator', 'missing-witness'):
            raise ValueError('unknown reading polarity')
        result = super().source_proposals(question, scope, limit, polarity)

        selected_pins = {}
        for card in result['portfolio']:
            if not isinstance(card.get('source'), dict):
                raise ValueError('selected reading card requires a source reference')
            for reference in (card['source'], card.get('additional_source')):
                if reference is None:
                    continue
                path, expected = reference.get('path'), reference.get('sha256')
                if type(path) is not str or not path or type(expected) is not str:
                    raise ValueError('selected source requires path and SHA-256 strings')
                local = Path(path)
                actual_path = (ROOT / local).resolve()
                if local.is_absolute() or not actual_path.is_relative_to(ROOT.resolve()) or not actual_path.is_file():
                    raise ValueError('selected source must be an existing repository file')
                if file_sha(actual_path) != expected:
                    raise ValueError('selected source digest changed: ' + path)
                if path in self._pins and self._pins[path] != expected:
                    raise ValueError('selected source conflicts with live pin: ' + path)
                if path in selected_pins and selected_pins[path] != expected:
                    raise ValueError('selected source digest conflict: ' + path)
                selected_pins[path] = expected

        # Extend only after all selected references pass, avoiding a partial
        # pin update on rejection. Existing issued native envelopes must be
        # reproposed after a newly selected source expands this pin boundary.
        self._pins = MappingProxyType({**self._pins, **selected_pins})
        self.verify()
        result['selected_source_pins'] = selected_pins
        result['selected_sources_checked_at_issuance'] = True
        result['reviewed_wrapper_pins'] = dict(self._wrapper_pin)
        result['cross_receiver_and_unknown_slots_reserved'] = limit >= 3
        main_cap = max(1, limit - 2)
        result['channel_budget_policy'] = {
            'total_display_cap': limit,
            'same_scope_cap': main_cap,
            'nominal_cross_receiver_capacity': min(1, max(0, limit - main_cap)),
            'nominal_unknown_capacity': min(1, max(0, limit - main_cap - 1)),
            'remaining_capacity_can_fill_later_channels': True,
            'matching_cross_receiver_or_unknown_sources_guaranteed': False,
        }
        return result
