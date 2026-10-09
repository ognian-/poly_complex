"""One-pass construction of the unchanged deterministic source-memory indexes.

This adapter does not cache judgments, alter ranking, or supply native inputs.
The persistent atlas and all source checks remain inherited. Only redundant
lexical-index construction and a whole-registry decompression intermediate are
removed. QuestionSearch.query and close are inherited without replacement.
"""
from copy import deepcopy
import fcntl
import gzip
import json
from pathlib import Path
import tempfile
from time import perf_counter

from theory257_adjudication import ROOT, file_sha
from theory253_global_index import GlobalMechanismIndex
from theory258_lowering import QuestionLowerer
from theory258_search import QuestionSearch
from theory267_retrieval import DeterministicTextIndex
from theory269_source_annotations import apply_clarifications


ANNOTATION_PATHS = (
    'theory266-coordinate-erratum.json',
    'theory267-coordinate-bindings.json',
    'theory269-source-clarifications.json',
)


def metadata_rows(index):
    """Yield precisely the historical configured-source metadata rows."""
    for rid, col, name, carrier, receiver, source, sha in index.atlas.connection.execute(
            'select id,collection,name,carrier,receiver,source,source_digest from records'):
        yield {'id': rid, 'collection': col,
               'text': ' '.join(str(s) for s in (name, carrier, receiver)
                                if s and s != 'unspecified'),
               'source': {'path': source, 'sha256': sha}}
    for row in index.grammar:
        handle = index.handle(row['id'])
        yield {'id': row['id'], 'collection': 'grammar',
               'text': ' '.join([row.get('name', ''), *row.get('input_sorts', []),
                                 row.get('output_sort', '')]),
               'source': {'path': handle.source, 'sha256': handle.source_sha256}}
    for row in index.coordinates:
        handle = index.handle(row['id'])
        yield {'id': row['id'], 'collection': 'coordinates',
               'text': ' '.join(str(row.get(key, '')) for key in
                                ('carrier', 'coordinate_type', 'observer', 'axes')),
               'source': {'path': handle.source, 'sha256': handle.source_sha256}}


def reviewed_rows(path):
    """Stream one JSONL record at a time; index rows retain identical fields."""
    with gzip.open(path, 'rb') as stream:
        for line in stream:
            row = json.loads(line)
            yield {'id': row['id'], 'collection': row['collection'],
                   'text': row['operative_claim'], 'source': row['source_ref'],
                   'relation_role': row['relation_role'],
                   'retained_debt': row['retained_debt'], 'authority': row['authority']}


def annotate(source, bindings, clarifications):
    """Keep the historical T267 annotations followed by T269 clarifications."""
    rid = 'coord-t235-transient-cycle'
    for index in (source.metadata, source.reviewed):
        if rid in index.rows:
            index.rows[rid]['source_interpretation_warning'] = {
                'decision': 'rejected-source-interpretation',
                'evidence': 'theory266-coordinate-erratum.json',
                'reason': 'source reports client census, not modulus/tail/cycle',
                'replacement_has_different_carrier': 'coord-t266-corrected-t235-census'}
    for row in bindings['bindings']:
        for index in (source.metadata, source.reviewed):
            if row['id'] in index.rows:
                index.rows[row['id']]['coordinate_binding_supplement'] = deepcopy(row)
    apply_clarifications(source, clarifications)


class DirectQuestionSearch(QuestionSearch):
    """Configured source receiver, with two direct deterministic index builds."""

    def __init__(self, config):
        start = perf_counter()
        config = deepcopy(config)
        meta = config['coordinates']
        data = json.loads((ROOT / meta).read_text())
        cache = Path(tempfile.gettempdir()) / 'poly-complex-atlas-cache' / (
            'theory260-' + file_sha(ROOT / config['atlas'])[:16])
        cache.mkdir(parents=True, exist_ok=True)
        with (cache / 'constructor.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.global_index = GlobalMechanismIndex(
                ROOT, atlas_manifest=config['atlas'], grammar_manifest=config['grammar'],
                coordinate_meta=meta, reviewed_library='theory257-techniques-v2.json',
                cache_dir=cache)
        try:
            self.lowerer = QuestionLowerer()
            self.metadata = DeterministicTextIndex(metadata_rows(self.global_index))
            self.registry_path = config['registry']
            self.registry_sha = file_sha(ROOT / self.registry_path)
            self.reviewed = DeterministicTextIndex(
                reviewed_rows(ROOT / self.registry_path), concepts=True)
            self.pins = {path: file_sha(ROOT / path)
                         for path in (*config.values(), data['jsonl'])}
            self.pins.update(self.lowerer.pins)
            if self.pins[self.registry_path] != self.registry_sha:
                raise ValueError('registry changed during source-index construction')
            self.configured_source_pins = dict(self.pins)
            annotation_pins = {path: file_sha(ROOT / path) for path in ANNOTATION_PATHS}
            bindings = json.loads((ROOT / ANNOTATION_PATHS[1]).read_text())
            clarifications = json.loads((ROOT / ANNOTATION_PATHS[2]).read_text())
            annotate(self, bindings, clarifications)
            for path, expected in annotation_pins.items():
                if file_sha(ROOT / path) != expected:
                    raise ValueError('annotation changed during source-index construction: ' + path)
            self.pins.update(annotation_pins)
            self.pins['apoly/theory296_source.py'] = file_sha(ROOT / 'apoly/theory296_source.py')
            self.initialization_seconds = perf_counter() - start
        except BaseException:
            self.global_index.atlas.connection.close()
            raise


__all__ = ['DirectQuestionSearch', 'metadata_rows', 'reviewed_rows', 'annotate']
