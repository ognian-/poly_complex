"""Small hostile checks for closure at the managed source/chart boundary."""
from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from theory323_source import ANNOTATION_PATHS, DirectQuestionSearch
from theory323_source_index import ManagedChartDriver, ManagedGlobalMechanismIndex


class ManagedSourceConstructorSafetyTests(unittest.TestCase):
    def test_failed_grammar_initialization_closes_atlas_lease(self):
        atlas = MagicMock()
        with patch('theory323_source_index.ManagedPersistentFederatedAtlas', return_value=atlas), \
                patch('theory323_source_index.sha_file', return_value='fixed-digest'), \
                patch('theory323_source_index.grammar_chain', side_effect=ValueError('invalid grammar')):
            with self.assertRaisesRegex(ValueError, 'invalid grammar'):
                ManagedGlobalMechanismIndex(Path('/unused/repository'),
                    atlas_manifest='atlas.json', grammar_manifest='grammar.json',
                    coordinate_meta='coordinates.json', reviewed_library='library.json')
        atlas.connection.close.assert_called_once_with()

    def test_failed_coordinate_initialization_closes_atlas_lease(self):
        atlas = MagicMock()
        with patch('theory323_source_index.ManagedPersistentFederatedAtlas', return_value=atlas), \
                patch('theory323_source_index.sha_file', return_value='fixed-digest'), \
                patch('theory323_source_index.grammar_chain', return_value=([], {})), \
                patch('theory323_source_index.coordinate_chain', side_effect=KeyboardInterrupt('aborted coordinates')):
            with self.assertRaisesRegex(KeyboardInterrupt, 'aborted coordinates'):
                ManagedGlobalMechanismIndex(Path('/unused/repository'),
                    atlas_manifest='atlas.json', grammar_manifest='grammar.json',
                    coordinate_meta='coordinates.json', reviewed_library='library.json')
        atlas.connection.close.assert_called_once_with()

    def test_grammar_change_during_indexing_rejected_and_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('grammar.json', 'coordinates.json', 'library.json'):
                (root / name).write_text(json.dumps({'contracts': []}))
            atlas = MagicMock()
            atlas.counts = {}

            def changed_grammar(*args):
                (root / 'grammar.json').write_text('{"changed": true}')
                return [], {}

            with patch('theory323_source_index.ManagedPersistentFederatedAtlas', return_value=atlas), \
                    patch('theory323_source_index.grammar_chain', side_effect=changed_grammar), \
                    patch('theory323_source_index.coordinate_chain', return_value=([], {})), \
                    patch('theory323_source_index.validate_library', return_value={}):
                with self.assertRaisesRegex(ValueError, 'auxiliary source changed.*grammar.json'):
                    ManagedGlobalMechanismIndex(root,
                        atlas_manifest='atlas.json', grammar_manifest='grammar.json',
                        coordinate_meta='coordinates.json', reviewed_library='library.json')
            atlas.connection.close.assert_called_once_with()

    def test_config_change_during_source_construction_rejected_and_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = {'atlas': 'atlas.json', 'grammar': 'grammar.json',
                      'coordinates': 'coordinates.json', 'registry': 'reviewed.gz'}
            for name in (*config.values(), *ANNOTATION_PATHS, 'coordinates.jsonl'):
                (root / name).write_text(json.dumps({'jsonl': 'coordinates.jsonl'}))
            index = MagicMock()
            lowerer = MagicMock()
            lowerer.pins = {}

            def changed_configuration(*args, **kwargs):
                (root / 'grammar.json').write_text('{"changed": true}')
                return index

            with patch('theory323_source.ROOT', root), \
                    patch('theory323_source.ManagedGlobalMechanismIndex', side_effect=changed_configuration), \
                    patch('theory323_source.QuestionLowerer', return_value=lowerer), \
                    patch('theory323_source.metadata_rows', return_value=()), \
                    patch('theory323_source.reviewed_rows', return_value=()), \
                    patch('theory323_source.annotate'):
                with self.assertRaisesRegex(ValueError, 'source changed.*grammar.json'):
                    DirectQuestionSearch(config)
            index.atlas.connection.close.assert_called_once_with()

    def test_failed_chart_initialization_closes_atlas_lease(self):
        atlas = MagicMock()
        with patch('theory323_source_index.ManagedPersistentFederatedAtlas', return_value=atlas), \
                patch('theory323_source_index.AdaptiveAtlasSearchDriver.__init__',
                      side_effect=ValueError('invalid chart')):
            with self.assertRaisesRegex(ValueError, 'invalid chart'):
                ManagedChartDriver(Path('/unused/repository'), 'atlas.json')
        atlas.connection.close.assert_called_once_with()


if __name__ == '__main__':
    unittest.main()
