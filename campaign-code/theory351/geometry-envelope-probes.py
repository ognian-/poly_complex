"""Check max geometry outputs through actual invoke/wrap/execute plumbing.

This creates a temporary probe manifest for the unchanged mathematical code.
It does not activate the campaign service or approve its final closure.  The
script keeps raw-input limits distinct from derived-result serialization.
Run with the repository's Python/SymPy environment and a fresh output path.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'apoly'))

import theory351_geometry as geometry
from autonomous_runtime import declarations, invoke
from theory261_search import ObjectRegistry, SearchEngine, digest
from theory316_services import literal


def json_size(value):
    return len(json.dumps(value, sort_keys=True, separators=(',', ':')).encode())


def audit():
    source_paths = ['apoly/theory351_geometry.py', 'apoly/theory350_geometry.py',
                    'apoly/theory349_geometry.py', 'apoly/autonomous_runtime.py',
                    'apoly/theory316_services.py', 'apoly/theory261_search.py',
                    'apoly/theory295_native.py', 'apoly/theory291_native.py',
                    'campaign-code/theory351/geometry-envelope-probes.py']
    pins = [{'path': path, 'sha256': sha256((ROOT/path).read_bytes()).hexdigest()}
            for path in source_paths]
    manifest = {'schema': 'Theory351TemporaryGeometryPlumbingAudit-v1',
                'automatic_promotions': 0, 'pins': pins,
                'scope': 'max-derived-output plumbing only; no campaign activation approval'}
    rows = []
    with TemporaryDirectory(prefix='theory351-geometry-envelope-') as directory:
        path = Path(directory)/'probe-manifest.json'
        raw = (json.dumps(manifest, sort_keys=True, indent=2)+'\n').encode()
        path.write_bytes(raw)
        expected = sha256(raw).hexdigest()

        def receiver(packet):
            return invoke(351, 'geometry', packet, str(path), expected)

        name = 'theory351-geometry-max-envelope-probe'
        rules, interfaces, raw_types = declarations(351, (
            (name, geometry.INPUT_SORT, geometry.OUTPUT_SORT, receiver),))
        for mode in geometry.MODES:
            for realization in geometry.REALIZATIONS:
                packet = geometry.fixture(mode, cover_degrees=[8,8],
                    third_cover_degree=8, realization=realization,
                    normalization_powers=[8,7], postcomposition_powers=[8,8],
                    ambiguity_multiple=8)
                literal(packet)
                supplied = [{'id': 'max-input', 'type': geometry.INPUT_SORT,
                             'value': packet}]
                engine = SearchEngine(ObjectRegistry(supplied, extra_raw_types=raw_types),
                                      extra_rules=rules, extra_interfaces=interfaces)
                goal = engine.bind(name, ['max-input'])
                plan = engine.plan(goal.to_dict(), max_steps=1, max_nodes=8,
                                   max_candidates=1)
                execution = engine.execute(plan, goal=goal.to_dict(),
                    reviewer='Theory351 max-envelope producer',
                    evidence='literal fixed positive max inputs; temporary pinned plumbing manifest',
                    checker_budget=1)
                result = execution['result']
                if execution['status'] != 'constructed' or execution['checker_calls'] != 1:
                    raise AssertionError('actual native max-input execution failed')
                if result['analysis']['result']['output_sort'] != geometry.OUTPUT_SORT:
                    raise AssertionError('declared native result sort mismatch')
                try:
                    literal(result)
                except ValueError as error:
                    raw_reingress = {'accepted': False, 'reason': str(error)}
                else:
                    raw_reingress = {'accepted': True}
                rows.append({'mode': mode, 'realization': realization,
                    'exact_input': packet, 'input_literal_accepted': True,
                    'actual_native_status': execution['status'],
                    'actual_native_checker_calls': execution['checker_calls'],
                    'actual_native_result_digest': digest(result),
                    'derived_result_serialized_bytes': json_size(result),
                    'finite_json_digest_verified': True,
                    'optional_raw_reingress_literal_test': raw_reingress})
                print(mode, realization, 'constructed', json_size(result), flush=True)
    return {'schema': 'Theory351GeometryEnvelopeAudit-v1', 'automatic_promotions': 0,
            'pins': pins, 'temporary_manifest': manifest,
            'actual_plumbing': ['autonomous_runtime.invoke', 'autonomous_runtime.declarations',
                               'theory295_native.wrap', 'theory261_search.SearchEngine.execute'],
            'cases': rows,
            'current_service_activation_reviewed': False,
            'mathematical_domain_narrowed': False,
            'derived_results_are_raw_input_packets': False,
            'resolution': 'The operational literal/registry budgets guard supplied packets. Actual invoke/wrap/execute admits finite larger derived results. A later raw re-ingress needs a separate reviewed compact contract and is not claimed.'}


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    destination = Path(args.output)
    if destination.exists():
        parser.error('append-only receipt destination already exists')
    destination.write_text(json.dumps(audit(), sort_keys=True, indent=2)+'\n')
