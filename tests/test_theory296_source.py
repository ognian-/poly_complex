from copy import deepcopy
import gzip
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import theory260_search as old
import theory258_search as query_module
from theory267_retrieval import DeterministicTextIndex
from theory269_source_annotations import apply_clarifications
import theory296_source as direct


class TinyConnection:
    def __init__(self, rows):
        self.rows = rows
        self.closed = False

    def execute(self, sql):
        if sql != 'select id,collection,name,carrier,receiver,source,source_digest from records':
            raise AssertionError(sql)
        return iter(self.rows)

    def close(self):
        self.closed = True


class DirectSourceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.config = {'atlas': 'atlas.json', 'grammar': 'grammar.json',
                       'coordinates': 'coords.json', 'registry': 'registry.jsonl.gz'}
        self.bindings = {'bindings': [
            {'id': 'bound', 'authority': 'fixture supplied map', 'values': [1, 2]},
            {'id': 'clarified', 'values': ['old binding overwritten by clarification']} ]}
        self.clarifications = {
            'schema': 'Theory269SourceInterpretationSupplement-v1', 'automatic_promotions': 0,
            'clarifications': [{'id': 'clarified', 'kind': 'scope-clarification',
                                'reason': 'fixture actual scope',
                                'coordinate_binding_supplement': {'receiver': 'fixture'}}]}
        fixtures = {
            'atlas.json': {}, 'grammar.json': {}, 'coords.json': {'jsonl': 'coords.jsonl'},
            'coords.jsonl': {}, 'lowerer.md': {},
            direct.ANNOTATION_PATHS[0]: {'rejected': 'old coordinate'},
            direct.ANNOTATION_PATHS[1]: self.bindings,
            direct.ANNOTATION_PATHS[2]: self.clarifications,
            'apoly/theory296_source.py': {'fixture': 'implementation pin'}}
        for name, value in fixtures.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(value))
        self.roles = [{'id': rid, 'collection': 'coordinates',
                       'operative_claim': 'rational chain coefficient comparison ' + rid,
                       'source_ref': {'path': 'coords.jsonl', 'sha256': 'fixture-coordinate'},
                       'relation_role': 'guarded-receiver', 'retained_debt': ['not native input'],
                       'authority': 'fixture only'}
                      for rid in ('coord-t235-transient-cycle', 'bound', 'clarified', 'unmatched')]
        (self.root / self.config['registry']).write_bytes(gzip.compress(
            b''.join(json.dumps(row).encode() + b'\n' for row in self.roles), mtime=0))
        root = self.root
        self.created_indexes = []

        def global_index(root_argument, **kwargs):
            self.assertEqual(root_argument, root)
            self.assertEqual(kwargs['atlas_manifest'], self.config['atlas'])
            self.assertEqual(kwargs['reviewed_library'], 'theory257-techniques-v2.json')
            expected_cache = root / 'cache' / 'poly-complex-atlas-cache' / (
                'theory260-' + direct.file_sha(root / 'atlas.json')[:16])
            self.assertEqual(kwargs['cache_dir'], expected_cache)
            grammar = [{'id': 'grammar-1', 'name': 'rational chain',
                        'input_sorts': ['Coefficient'], 'output_sort': 'Comparison'}]
            coordinates = [{'id': rid, 'carrier': 'rational chain',
                            'coordinate_type': 'coefficient', 'observer': 'comparison',
                            'axes': ['rank', 2]}
                           for rid in ('coord-t235-transient-cycle', 'bound', 'clarified')]
            index = SimpleNamespace(
                atlas=SimpleNamespace(connection=TinyConnection([
                    ('atlas-1', 'nodes', 'rational chain', 'unspecified', 'coefficient',
                     'atlas.json', 'fixture-atlas'),
                    ('atlas-empty', 'nodes', None, '', 'unspecified', 'atlas.json', 'fixture-atlas')])),
                grammar=grammar, coordinates=coordinates,
                handle=lambda rid: SimpleNamespace(source=('grammar.json' if rid.startswith('grammar')
                                                           else 'coords.jsonl'),
                                                    source_sha256='fixture-handle'),
                coverage=lambda: {'all_records_discoverable': 6, 'automatic_promotions': 0})
            self.created_indexes.append(index)
            return index

        class TinyLowerer:
            def __init__(self):
                self.pins = {'lowerer.md': direct.file_sha(root / 'lowerer.md')}

            def propose(self, question, limit):
                return {'question': question, 'limit': limit, 'automatic_promotions': 0}

        self.patchers = [patch.object(module, 'ROOT', root)
                         for module in (direct, old, query_module)]
        self.patchers += [patch.object(module, 'GlobalMechanismIndex', global_index)
                          for module in (direct, old)]
        self.patchers += [patch.object(module, 'QuestionLowerer', TinyLowerer)
                          for module in (direct, old)]
        self.patchers.append(patch.object(tempfile, 'gettempdir', return_value=str(root / 'cache')))
        for patcher in self.patchers:
            patcher.start()
            self.addCleanup(patcher.stop)

    def historical_receiver(self):
        receiver = old.ConfiguredQuestionSearch(self.config)
        for attr in ('metadata', 'reviewed'):
            previous = getattr(receiver, attr)
            setattr(receiver, attr, DeterministicTextIndex(previous.rows.values(), concepts=previous.concepts))
        for index in (receiver.metadata, receiver.reviewed):
            rid = 'coord-t235-transient-cycle'
            if rid in index.rows:
                index.rows[rid]['source_interpretation_warning'] = {
                    'decision': 'rejected-source-interpretation',
                    'evidence': 'theory266-coordinate-erratum.json',
                    'reason': 'source reports client census, not modulus/tail/cycle',
                    'replacement_has_different_carrier': 'coord-t266-corrected-t235-census'}
        for row in self.bindings['bindings']:
            for index in (receiver.metadata, receiver.reviewed):
                if row['id'] in index.rows:
                    index.rows[row['id']]['coordinate_binding_supplement'] = deepcopy(row)
        apply_clarifications(receiver, self.clarifications)
        return receiver

    def test_exact_rows_indexes_queries_and_annotations_match_historical_build(self):
        historical = self.historical_receiver()
        candidate = direct.DirectQuestionSearch(self.config)
        self.addCleanup(historical.close)
        self.addCleanup(candidate.close)
        self.assertIs(direct.DirectQuestionSearch.query, query_module.QuestionSearch.query)
        self.assertIs(direct.DirectQuestionSearch.close, query_module.QuestionSearch.close)
        self.assertEqual(candidate.configured_source_pins, historical.pins)
        for attr in ('metadata', 'reviewed'):
            before, after = getattr(historical, attr), getattr(candidate, attr)
            for field in ('rows', 'features', 'postings', 'concepts'):
                self.assertEqual(getattr(before, field), getattr(after, field))
            self.assertEqual(after.rows['clarified']['coordinate_binding_supplement'], {'receiver': 'fixture'})
        for question in ('rational chain coefficient comparison', 'unknown unrelated',
                         'chain comparison', 'bound rational chain'):
            for limit in (1, 4, 16):
                before, after = historical.query(question, limit), candidate.query(question, limit)
                for field in before.keys() - {'elapsed_seconds', 'source_versions'}:
                    self.assertEqual(before[field], after[field])
                self.assertEqual(after['source_versions'], candidate.pins)
        for limit in (True, 0, 17, '4'):
            with self.assertRaises(ValueError):
                candidate.query('rational chain', limit)

    def test_only_two_direct_index_constructions(self):
        with patch.object(direct, 'DeterministicTextIndex', wraps=DeterministicTextIndex) as build:
            receiver = direct.DirectQuestionSearch(self.config)
        self.addCleanup(receiver.close)
        self.assertEqual(build.call_count, 2)
        for call in build.call_args_list:
            self.assertNotIsInstance(call.args[0], (list, tuple))
        self.assertEqual(build.call_args_list[1].kwargs, {'concepts': True})

    def test_registry_reader_streams_and_retains_exact_rows(self):
        raw_lines = [json.dumps(row).encode() + b'\n' for row in self.roles]

        class IterationOnly:
            def __init__(self):
                self.visited = 0
                self.closed = False

            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.closed = True

            def __iter__(self):
                for line in raw_lines:
                    self.visited += 1
                    yield line

            def read(self, *args):
                raise AssertionError('whole-registry read forbidden')

        stream = IterationOnly()
        with patch.object(direct.gzip, 'open', return_value=stream):
            rows = direct.reviewed_rows('fixture.gz')
            self.assertEqual(stream.visited, 0)
            first = next(rows)
            self.assertEqual(stream.visited, 1)
            remainder = list(rows)
        self.assertTrue(stream.closed)
        expected = [{'id': row['id'], 'collection': row['collection'],
                     'text': row['operative_claim'], 'source': row['source_ref'],
                     'relation_role': row['relation_role'], 'retained_debt': row['retained_debt'],
                     'authority': row['authority']} for row in self.roles]
        self.assertEqual([first] + remainder, expected)

    def test_duplicate_malformed_and_invalid_annotation_rejections(self):
        for raw in (b'not JSON\n', b'\n'):
            with patch.object(direct.gzip, 'open', return_value=io.BytesIO(raw)):
                with self.assertRaises(json.JSONDecodeError):
                    list(direct.reviewed_rows('fixture.gz'))
        duplicate = json.dumps(self.roles[0]).encode() + b'\n'
        with patch.object(direct.gzip, 'open', return_value=io.BytesIO(duplicate * 2)):
            with self.assertRaises(ValueError):
                DeterministicTextIndex(direct.reviewed_rows('fixture.gz'), concepts=True)
        bad = deepcopy(self.clarifications)
        bad['automatic_promotions'] = 1
        (self.root / direct.ANNOTATION_PATHS[2]).write_text(json.dumps(bad))
        with self.assertRaises(ValueError):
            direct.DirectQuestionSearch(self.config)
        self.assertTrue(self.created_indexes[-1].atlas.connection.closed)

    def test_inherited_query_rechecks_every_configured_annotation_and_adapter_pin(self):
        receiver = direct.DirectQuestionSearch(self.config)
        self.addCleanup(receiver.close)
        for path in receiver.pins:
            original = (self.root / path).read_bytes()
            (self.root / path).write_bytes(original + b' ')
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    receiver.query('rational chain')
            (self.root / path).write_bytes(original)
        self.assertEqual(receiver.query('rational chain')['automatic_promotions'], 0)

    def test_changed_registry_during_construction_closes_connection(self):
        hash_file = direct.file_sha
        registry_reads = 0

        def changed_hash(path):
            nonlocal registry_reads
            if Path(path) == self.root / self.config['registry']:
                registry_reads += 1
                if registry_reads > 1:
                    return 'f' * 64
            return hash_file(path)

        with patch.object(direct, 'file_sha', side_effect=changed_hash):
            with self.assertRaisesRegex(ValueError, 'registry changed during'):
                direct.DirectQuestionSearch(self.config)
        self.assertTrue(self.created_indexes[-1].atlas.connection.closed)


if __name__ == '__main__':
    unittest.main()
