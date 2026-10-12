#!/usr/bin/env python3
"""Cheap checks of actual retrieval guards; no native selector or payload."""
import contextlib
import copy
from datetime import datetime, timezone
import io
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
from reviewed_frontier_search import ReviewedFrontier
from theory368_search import validate_backend_data_pairing
import current_atlas_search

def main():
    config = json.loads((ROOT / 'theory383-search-current-v1.json').read_text())
    controls = []
    def reject(name, action, fragment):
        try:
            action()
        except ValueError as error:
            assert fragment in str(error), str(error)
            controls.append(dict(name=name, status='guard-rejected', reason=str(error), passed=True))
        else:
            raise AssertionError('guard accepted: ' + name)
    changed = copy.deepcopy(config['data'])
    changed['grammar'] = 'atlas-deltas/theory383/grammar-manifest.json'
    reject('current-backend-data-pairing', lambda: validate_backend_data_pairing(config['backend'],changed), 'exact literal current368 data')
    changed_config = copy.deepcopy(config)
    changed_config['reviewed_frontier']['native_execution'] = True
    reject('written-retrieval-cannot-claim-native-execution',lambda: ReviewedFrontier(changed_config), 'authority boundary')
    owner = ReviewedFrontier(config)
    try:
        reject('empty-query',lambda: owner.query(''), 'nonempty question')
        reject('question-character-bound',lambda: owner.query('x'*4097), 'at most4096')
        reject('zero-display-bound',lambda: owner.query('CycleClassMap',0), 'integer1..16')
        reject('boolean-display-is-not-integer-budget',lambda: owner.query('CycleClassMap',True), 'integer1..16')
        info = owner.info()
        info['manifest']['sha256'] = '0'*64
        owner.verify()
        assert owner.info()['manifest'] == config['reviewed_frontier']['manifest']
        controls.append(dict(name='returned-metadata-is-detached',status='checked',passed=True))
    finally:
        owner.close()
    reject('closed-owner-rejects-query',lambda: owner.query('CycleClassMap'), 'closed or permanently rejected')
    err = io.StringIO()
    out = io.StringIO()
    argv = ['--config','theory383-search-current-v1.json','query','CycleClassMap',
            '--reviewed-only','--receiver-scope','classical-hodge','--limit','1']
    with contextlib.redirect_stderr(err), contextlib.redirect_stdout(out):
        code = current_atlas_search.main(argv)
    assert code == 2 and not out.getvalue()
    receipt = json.loads(err.getvalue())
    assert 'no implicit receiver portfolio binding' in receipt['reason']
    controls.append(dict(name='reviewed-result-cannot-bind-requested-receiver',status='guard-rejected',
                         passed=True, argv=argv, exit_code=code, receipt=receipt))
    result = dict(schema='Theory384BlindGuardSentinels-v1',
        executed_at_utc=datetime.now(timezone.utc).isoformat(), controls=controls,
        checked=len(controls), all_passed=all(c['passed'] for c in controls),
        scope='Actual current operator and reviewed-owner guard checks. No mathematical producer, native interface selection or payload execution.',
        native_Source_instances=0, mathematical_service_executions=0, automatic_promotions=0)
    (OUT / 'guard-sentinels-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(checked=result['checked'],all_passed=result['all_passed'])))

if __name__ == '__main__':
    main()
