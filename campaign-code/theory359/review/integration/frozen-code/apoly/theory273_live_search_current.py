"""Current T273 data, reviewed family/status reading, unchanged native engine."""
import ast
from pathlib import Path
from types import MappingProxyType

from theory257_adjudication import ROOT, file_sha
from theory272_live_search_current import AtlasObjectBoundSearch as Parent
from theory273_retrieval import (
    ReceiverPortfolio, checked_path, shared_global_pool,
    validate_request, validate_selected_sources,
)

CURRENT = {
    'atlas': 'atlas-deltas/theory273/atlas/manifest.json',
    'grammar': 'atlas-deltas/theory273/grammar-manifest.json',
    'coordinates': 'theory273-coordinate-delta.json',
    'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz',
}


def local_pins():
    pending = [Path(__file__).resolve()]
    seen = {}
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen[path] = file_sha(path)
        for node in ast.walk(ast.parse(path.read_bytes())):
            names = ([node.module] if isinstance(node, ast.ImportFrom) and node.module
                     else [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            for name in names:
                local = ROOT / 'apoly' / (name.split('.')[0] + '.py')
                if local.is_file():
                    pending.append(local)
    return {str(p.relative_to(ROOT)): h for p, h in seen.items()}


class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        super().__init__(given=given, use_catalogue=use_catalogue, config=config or CURRENT)
        self.reading = ReceiverPortfolio()
        self._pins = MappingProxyType({**self._pins, **self.reading.pins, **local_pins()})
        self.verify()

    def source_proposals(self, question, scope, limit=8, polarity=None):
        # Validate before global source-index materialization, including direct
        # API callers whose scope/polarity values may not even be hashable.
        if type(scope) is not str:
            raise ValueError('literal reviewed reading scope required')
        if polarity is not None and type(polarity) is not str:
            raise ValueError('literal reading polarity required')
        validate_request(question, scope, limit, polarity, self.reading.scopes)
        self.verify()
        pool, counts = shared_global_pool(self.source, question)
        result = self.reading.select(question, scope, pool, limit, polarity)

        # Do not inherit the inherited primary/additional-only receipt replacement.
        # Retain selected alias, claim-evidence and extra-passage references,
        # including references on the unknown audit channel. Scoped status
        # evidence is a separate returned channel with the same live boundary.
        selected_pins = validate_selected_sources(result)
        status_pins = {}
        for obligation in result['current_scoped_obligations']:
            for reference in obligation['evidence']:
                path, expected = reference['path'], reference['sha256']
                if file_sha(checked_path(path)) != expected:
                    raise ValueError('scoped status source changed: ' + path)
                if path in status_pins and status_pins[path] != expected:
                    raise ValueError('scoped status source digest conflict: ' + path)
                status_pins[path] = expected
        additions = dict(selected_pins)
        for path, expected in status_pins.items():
            if path in additions and additions[path] != expected:
                raise ValueError('selected/status source digest conflict: ' + path)
            additions[path] = expected
        for path, expected in additions.items():
            if path in self._pins and self._pins[path] != expected:
                raise ValueError('selected source conflicts with live pin: ' + path)
        merged = {**self._pins, **additions}
        # Validate the whole proposed boundary before mutating it. On any
        # rejected selection, already issued envelopes retain their old pins.
        for path, expected in merged.items():
            if file_sha(checked_path(path)) != expected:
                raise ValueError('reading issuance source changed: ' + path)
        self._pins = MappingProxyType(merged)
        result['selected_source_pins'] = selected_pins
        result['scoped_status_source_pins'] = status_pins
        result['issuance_reference_pins'] = additions
        result['selected_sources_checked_at_issuance'] = True
        result['global_pool_counts'] = counts
        result['reviewed_wrapper_pins'] = {
            **self._wrapper_pin,
            str(Path(__file__).resolve().relative_to(ROOT)): file_sha(Path(__file__).resolve()),
        }
        main_cap = max(1, limit - 2)
        result['channel_budget_policy'] = {
            'total_display_cap': limit, 'same_scope_cap': main_cap,
            'nominal_cross_receiver_capacity': min(1, max(0, limit - main_cap)),
            'nominal_unknown_capacity': min(1, max(0, limit - main_cap - 1)),
            'remaining_capacity_can_fill_later_channels': True,
            'matching_cross_receiver_or_unknown_sources_guaranteed': False,
        }
        result['aliases_are_native_bindings'] = False
        return result

