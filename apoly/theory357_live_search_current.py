"""Current atlas plus explicitly guarded federated literature candidates."""
from theory356_live_search_current import AtlasObjectBoundSearch as Parent
from theory357_literature import federate
from theory357_adjudication import query as manual_bindings
from copy import deepcopy
import json
from types import MappingProxyType
from theory273_live_search_current import local_pins as reviewed_method_pins
from theory273_retrieval import ReceiverPortfolio
from theory258_lowering import QuestionLowerer
from theory269_live_search import catalogue
from theory357_policy import engine
from theory257_adjudication import ROOT, file_sha

# Root-published current deltas; phase-one historical configs remain explicit.
CURRENT = {'atlas': 'atlas-deltas/theory357/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory357/grammar-manifest.json',
           'coordinates': 'theory357-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}


class FederatedSource:
    def __init__(self, parent):
        self.parent = parent

    def __getattr__(self, name):
        return getattr(self.parent, name)

    def query(self, question, *, limit=4):
        result = self.parent.query(question, limit=limit)
        result['literature_candidates'] = federate(question, limit=limit)
        result['current_manual_receiver_bindings'] = manual_bindings(question, limit=limit)
        result['reviewed_proposal_service'] = {
            'module': 'theory357_mechanisms', 'class': 'ReviewedMechanismService',
            'input': 'explicit frozen typed investigation state',
            'capability': 'strict/abductive reviewed proposal/probe/feedback',
            'native_input_inferred_from_question': False, 'automatic_promotions': 0}
        return result


class AtlasObjectBoundSearch(Parent):
    def __init__(self, *, given=(), use_catalogue=True, config=None):
        self.config = deepcopy(config or CURRENT)
        self._eager = None
        self._closed = False
        native_engine = engine
        if self.config['atlas'] == 'atlas-deltas/theory357/atlas/manifest.json':
            from theory357_interfaces import engine as native_engine
        self.native = native_engine((catalogue() if use_catalogue else []) + deepcopy(list(given)))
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
        for n in range(274, 358):
            path = f'apoly/theory{n}_live_search_current.py'
            pins[path] = file_sha(ROOT / path)
        for path in ('apoly/theory357_literature.py', 'apoly/theory357_adjudication.py',
                     'apoly/theory357_mechanisms.py', 'campaign-code/theory357/mechanisms/reviewed-contracts.json'):
            pins[path] = file_sha(ROOT / path)
        registry = ROOT / 'adjudication/theory357/manifest.json'
        if registry.exists():
            pins['adjudication/theory357/manifest.json'] = file_sha(registry)
            packet = json.loads(registry.read_text())
            for ref in [packet['records']] + packet['pins']:
                pins[ref['path']] = ref['sha256']
        path = 'apoly/theory271_live_search_current.py'
        self._wrapper_pin = {path: file_sha(ROOT / path)}
        self._pins = MappingProxyType({**pins, **self._wrapper_pin})
        self._issued = {}
        self.verify()

    @property
    def source(self):
        parent = super().source
        if getattr(self, '_federated_source', None) is None:
            self._federated_source = FederatedSource(parent)
        return self._federated_source
