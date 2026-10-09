"""Independent static audit opening; no backend construction or activation."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def write_new(path, value):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('x') as stream:
        stream.write(json.dumps(value, indent=2, sort_keys=True) + '\n')


def main():
    scope_path = 'campaign-code/theory364/execution-scope-v1.json'
    scope = json.loads((ROOT / scope_path).read_text())
    ledger = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix = b''.join(ledger.splitlines(keepends=True)[:scope['opening_event_count']])
    assert len(prefix) == scope['opening_prefix']['bytes']
    assert sha256(prefix).hexdigest() == scope['opening_prefix']['sha256']
    paths = [
        'AGENTS.md', 'research-continuity-protocol.md',
        'mechanism-discovery-protocol.md', 'search-manual.md',
        'search-current.json', 'theory364-baseline.json', scope_path,
        'theory363-search-revision-dependencies-v2.json',
        'apoly/verified_pin_snapshot.py', 'apoly/continuation_search_extension.py',
        'campaign-code/theory364/search-prep/backend-draft.py',
        'campaign-code/theory364/search-prep/cli-draft.py',
        'campaign-code/theory364/search-prep/freeze_extension.py',
        'campaign-code/theory364/root/watch_current.py',
        'campaign-code/theory364/discovery-prep/prospective-portfolio-v1.json',
        'campaign-code/theory364/discovery-prep/complete-contexts-v1.json.gz',
        'campaign-code/theory364/discovery-prep/sealed-v1/execution-coverage-v1.json',
    ]
    output = dict(
        schema='Theory364IndependentRuntimeContinuityOpening-v1',
        opened_utc=datetime.now(timezone.utc).isoformat(),
        repository_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        role='fresh independent runtime and conservation audit',
        authority='advisory only; root solely publishes, activates and adjudicates',
        automatic_promotions=0,
        active_backend=json.loads((ROOT / 'search-current.json').read_text())['backend'],
        pins=[pin(path) for path in paths],
        opening_ledger_prefix=dict(scope['opening_prefix'], event_count=scope['opening_event_count']),
        queries_run=0, mathematical_constructors_run=0,
        review_constraints=[
            'Author only campaign-code/theory364/review/runtime/** and review/continuity/**',
            'No activation, publication, ledger, backend or source evidence mutation',
            'No read-only external mirror mutation',
            'No replay of unchanged current3 proof or native construction',
            'Current3 original63 Source-query branches remain UNKNOWN; no retrospective result invention',
            'Root watched current4 original63 queries will be audited from their captured branches',
        ],
        questions=[
            'Does current4 bind full current3/current4 pins while preserving Parent362 strict authorization?',
            'Do current4 external cards, exact original contexts and binding/intent guards retain advisory authority?',
            'Do current4 CLI and documented recipes use actual current4 data after sole digest activation?',
            'Are all old96 facet IDs, all166 full variants,63 original questions,6 candidates,CP1-9,P1-9 and5 actions conserved?',
            'Are newly accepted current4 questions and facets covered by actual attempts and complete successor handoff?',
        ])
    write_new('campaign-code/theory364/review/runtime/opening-v1.json', output)
    write_new('campaign-code/theory364/review/continuity/opening-ledger-prefix-v1.json', output['opening_ledger_prefix'])
    print(json.dumps(dict(status='PASS', active_backend=output['active_backend'], opening_events=scope['opening_event_count'], pins=len(paths))))


if __name__ == '__main__':
    main()
