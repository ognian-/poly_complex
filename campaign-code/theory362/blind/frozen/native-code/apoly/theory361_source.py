"""Explicit owned-cache location for the current source receiver.

Canonical data, lexical metadata, annotations, query and close retain their
historical implementation. Only the derived cache constructor receives an
explicit writable location; no verifier, checker or ranking is bypassed.
"""
from copy import deepcopy
from pathlib import Path
from time import perf_counter
import json
from theory257_adjudication import ROOT, file_sha
from theory323_source import (DirectQuestionSearch as Parent, metadata_rows,
                             reviewed_rows, annotate, ANNOTATION_PATHS)
from theory323_source_index import ManagedGlobalMechanismIndex
from theory258_lowering import QuestionLowerer
from theory267_retrieval import DeterministicTextIndex

CACHE_ROOT = Path('/tmp/poly-complex/theory361-atlas')


class DirectQuestionSearch(Parent):
    def __init__(self, config, *, cache_dir=CACHE_ROOT):
        start = perf_counter()
        config = deepcopy(config)
        configured_pins = {path: file_sha(ROOT / path) for path in config.values()}
        meta = config['coordinates']
        data = json.loads((ROOT / meta).read_text())
        configured_pins[data['jsonl']] = file_sha(ROOT / data['jsonl'])
        self.global_index = ManagedGlobalMechanismIndex(
            ROOT, atlas_manifest=config['atlas'], grammar_manifest=config['grammar'],
            coordinate_meta=meta, reviewed_library='theory257-techniques-v2.json',
            cache_dir=Path(cache_dir))
        try:
            self.lowerer = QuestionLowerer()
            self.metadata = DeterministicTextIndex(metadata_rows(self.global_index))
            self.registry_path = config['registry']
            self.registry_sha = configured_pins[self.registry_path]
            self.reviewed = DeterministicTextIndex(
                reviewed_rows(ROOT / self.registry_path), concepts=True)
            self.pins = dict(configured_pins)
            self.pins.update(self.lowerer.pins)
            self.configured_source_pins = dict(self.pins)
            annotation_pins = {path: file_sha(ROOT / path) for path in ANNOTATION_PATHS}
            bindings = json.loads((ROOT / ANNOTATION_PATHS[1]).read_text())
            clarifications = json.loads((ROOT / ANNOTATION_PATHS[2]).read_text())
            annotate(self, bindings, clarifications)
            for path, expected in annotation_pins.items():
                if file_sha(ROOT / path) != expected:
                    raise ValueError('annotation changed during source-index construction: ' + path)
            self.pins.update(annotation_pins)
            for path, expected in self.pins.items():
                if file_sha(ROOT / path) != expected:
                    raise ValueError('source changed during source-index construction: ' + path)
            for path in ('apoly/theory323_source.py', 'apoly/theory323_source_index.py',
                         'apoly/theory323_cache.py', 'apoly/theory361_source.py'):
                self.pins[path] = file_sha(ROOT / path)
            self.initialization_seconds = perf_counter() - start
        except BaseException:
            self.global_index.atlas.connection.close()
            raise
