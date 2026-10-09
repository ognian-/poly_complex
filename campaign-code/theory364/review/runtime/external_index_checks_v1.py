"""Actual standalone new4 SourceCard serialization/index control before activation."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
from continuation_search_extension import ExternalSourceCards


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    path = 'theory364-external-sourcecards-v1.json'
    inventory = json.loads((ROOT / path).read_text())
    cards = inventory['cards']
    assert len(cards) == inventory['card_count'] == 9
    old = json.loads((ROOT / 'theory363-external-sourcecards-v2.json').read_text())['cards']
    assert cards[:len(old)] == old and len(old) == 7
    assert inventory['activation_review_pending'] is False and inventory['adjudicated_by'] == 'root'
    assert inventory['automatic_promotions'] == inventory['new_native_rules'] == 0
    assert all(type(row['text']) is str and row['text'].strip() for row in cards)
    assert len({row['id'] for row in cards}) == len(cards)
    actual = ExternalSourceCards(path)
    rows = []
    for paper in sorted({row['paper_id'] for row in cards}):
        result = actual.query(paper, 16)
        expected = [row for row in cards if row['paper_id'] == paper]
        assert result['portfolio'] == expected
        assert result['matching'] == 'explicit versioned source identifier'
        assert result['automatic_promotions'] == 0 and result['native_input_inferred'] is False
        assert result['mirrored_corpus_counts_changed'] is False
        assert result['inventory'] == {'path': path, 'sha256': pin(path)['sha256']}
        rows.append(dict(paper_id=paper, matched_card_ids=[row['id'] for row in expected], actual_result=result))
    receipt = dict(schema='Theory364IndependentActualExternalSourceIndex-v1', status='PASS',
                   created_utc=datetime.now(timezone.utc).isoformat(),
                   authority='Actual standalone guarded serialization/index test; no current4 backend, native constructor or source theorem import',
                   automatic_promotions=0, cards=9, inherited_cards_unchanged=7,
                   new_cards=2, addressed_paper_groups=len(rows), actual_index_results=rows,
                   current4_backend_constructed=False, mathematical_checker_calls=0,
                   source_query_calls=0,
                   pins=[pin(p) for p in (path, 'theory363-external-sourcecards-v2.json',
                                         'apoly/continuation_search_extension.py',
                                         'campaign-code/theory364/review/runtime/external_index_checks_v1.py')])
    with (OWN / 'external-index-receipt-v1.json').open('x') as stream:
        stream.write(json.dumps(receipt, sort_keys=True, indent=2)+'\n')
    print(json.dumps(dict(status='PASS', cards=9, address_groups=len(rows), current4_constructed=False)))


if __name__ == '__main__':
    main()
