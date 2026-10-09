"""Bounded code probes; these do not activate a backend or adjudicate mathematics."""
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))

from continuation_search_extension import ExternalSourceCards
from theory362_live_search_current import verify_revision


def pin(path):
    return {'path': str(path.relative_to(ROOT)), 'sha256': sha256(path.read_bytes()).hexdigest()}


def main():
    checks = []
    try:
        verify_revision()
    except ValueError as error:
        assert str(error) == 'unreviewed dependency boundary'
        checks.append({'name': 'PENDING activation refuses runtime', 'status': 'PASS', 'rejection': str(error)})
    else:
        raise AssertionError('unactivated backend was accepted')
    draft = BASE / 'external-sourcecards-draft-v1.json'
    try:
        ExternalSourceCards(str(draft.relative_to(ROOT)))
    except ValueError as error:
        checks.append({'name': 'pending external-card review refuses indexing', 'status': 'PASS', 'rejection': str(error)})
    else:
        raise AssertionError('unreviewed source inventory was accepted')
    fixture = json.loads(draft.read_text())
    fixture.update(activation_review_pending=False,
                   fixture_only=True, mathematical_receiver_admission=False)
    fixture_path = BASE / 'sourcecard-query-fixture-v1.json'
    fixture_path.write_text(json.dumps(fixture, indent=2, sort_keys=True) + '\n')
    index = ExternalSourceCards(str(fixture_path.relative_to(ROOT)))
    questions = [
        ('explicit versioned source address', '0806.1507v2', True),
        ('conic Prym source recipe', 'conic bundle Prym rational projector', True),
        ('literal unrelated query abstains', 'zzzzunique unrelatedmalformedoperand', False),
    ]
    for name, question, positive in questions:
        result = index.query(question, 4)
        assert bool(result['portfolio']) is positive
        assert result['automatic_promotions'] == 0
        assert result['native_input_inferred'] is False
        assert result['mirrored_corpus_counts_changed'] is False
        assert all(r['executable'] is False for r in result['portfolio'])
        checks.append({'name': name, 'question': question, 'status': 'PASS',
                       'portfolio_ids': [r['id'] for r in result['portfolio']]})
    passages = json.loads((ROOT / 'campaign-code/theory362/conic-source/selected-passages-v1.json').read_text())
    for span in passages['passages']:
        raw = (ROOT / span['physical_primary']).read_bytes().splitlines(keepends=True)
        part = b''.join(raw[span['line_first']-1:span['line_last']])
        assert part == (ROOT / span['path']).read_bytes()
        assert sha256(part).hexdigest() == span['sha256']
        checks.append({'name': 'exact versioned primary lines: ' + span['id'], 'status': 'PASS',
                       'line_first': span['line_first'], 'line_last': span['line_last']})
    receipt = {
        'schema': 'Theory362SearchExtensionPreactivationProbe-v1',
        'checks': checks, 'status': 'PASS', 'check_count': len(checks),
        'code_pins': [pin(ROOT / p) for p in (
            'apoly/continuation_search_extension.py', 'apoly/theory362_live_search_current.py',
            'apoly/theory362_search.py', 'campaign-code/theory362/search-prep/freeze_extension.py')],
        'source_inventory_draft': pin(draft), 'fixture': pin(fixture_path),
        'activated_backend': False, 'atlas_mutated': False, 'new_native_rules': 0,
        'native_execution': False, 'mathematical_receiver_admission': False,
        'automatic_promotions': 0,
    }
    out = BASE / 'preactivation-probe-v1.json'
    out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'status': 'PASS', 'checks': len(checks), 'receipt': str(out.relative_to(ROOT))}))


if __name__ == '__main__':
    main()
