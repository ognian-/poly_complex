"""Theory319 data with one-pass native initialization and inherited live guards."""
from copy import deepcopy
import json
from types import MappingProxyType

from theory318_live_search_current import AtlasObjectBoundSearch as Parent
from theory273_live_search_current import local_pins as reviewed_method_pins
from theory273_retrieval import ReceiverPortfolio
from theory258_lowering import QuestionLowerer
from theory269_live_search import catalogue
from theory319_interfaces import engine
from theory296_source import DirectQuestionSearch
from theory257_adjudication import ROOT, file_sha


CURRENT = {'atlas': 'atlas-deltas/theory319/atlas/manifest-v2.json',
           'grammar': 'atlas-deltas/theory319/grammar-manifest.json',
           'coordinates': 'theory319-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}


class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        self.config = deepcopy(config or CURRENT)
        self._eager = None
        self._closed = False
        self.native = engine((catalogue() if use_catalogue else []) + deepcopy(list(given)))
        self.reading = ReceiverPortfolio()
        pins = {**reviewed_method_pins(), **self.native._pins,
                **QuestionLowerer().pins, **self.reading.pins}
        for path in self.config.values():
            pins[path] = file_sha(ROOT / path)
        coord = json.loads((ROOT / self.config['coordinates']).read_text())
        pins[coord['jsonl']] = file_sha(ROOT / coord['jsonl'])
        for path in ('theory266-coordinate-erratum.json', 'theory267-coordinate-bindings.json',
                     'theory269-source-clarifications.json'):
            pins[path] = file_sha(ROOT / path)
        path = 'theory269-native-objects.json'
        while path:
            pins[path] = file_sha(ROOT / path)
            data = json.loads((ROOT / path).read_text())
            for row in data['objects']:
                evidence = row['binding_evidence']
                pins[evidence['path']] = evidence['sha256']
            path = data.get('parent_catalogue')
        for n in range(274, 320):
            path = 'apoly/theory%d_live_search_current.py' % n
            pins[path] = file_sha(ROOT / path)
        path = 'apoly/theory271_live_search_current.py'
        self._wrapper_pin = {path: file_sha(ROOT / path)}
        self._pins = MappingProxyType({**pins, **self._wrapper_pin})
        self._issued = {}
        self.verify()

    @property
    def source(self):
        self.verify()
        if self._eager is None:
            source = DirectQuestionSearch(self.config)
            try:
                for path, expected in source.pins.items():
                    if self._pins.get(path) != expected:
                        raise ValueError('unbound direct source dependency: ' + path)
                self.verify()
            except BaseException:
                source.close()
                raise
            self._eager = source
        return self._eager
