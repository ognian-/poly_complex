"""Fresh bounded memory-seal probes; synthetic metadata, no Source instance."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
from theory267_retrieval import DeterministicTextIndex
import importlib.util
spec = importlib.util.spec_from_file_location('fresh_hardened_source', HERE / 'theory367_source-hardened-v1.py')
source = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source)


def build():
    cid = 'hodge-cubic329-producer-growth'
    rows = [dict(id='t359-question-' + cid, text='hodge cubic producer cycle'),
            dict(id='t360-question-' + cid, text='hodge cubic producer cycle'),
            dict(id='unreviewed-lookalike-' + cid, text='hodge cubic producer cycle'),
            dict(id='zz-independent', text='hodge cubic producer cycle')]
    return source.FamilyPortfolio(DeterministicTextIndex(rows)), rows


def main():
    cases = []
    adapter, rows = build()
    output = adapter.query('hodge cubic producer cycle', 4)
    assert len(output['full_scored_metadata']) == 4
    assert len(output['discovery_portfolio']) == 3
    assert output['discovery_portfolio'][0]['source_record'] == rows[0]
    assert output['family_is_mathematical_equivalence'] is False if 'family_is_mathematical_equivalence' in output else all(r['family_is_mathematical_equivalence'] is False for r in output['full_scored_metadata'])
    cases.append(dict(name='complete pool and exact reviewed family only', status='PASS'))

    def detected(name, mutate, restore):
        adapter, _ = build()
        mutate()
        try:
            adapter.verify()
        except ValueError as error:
            outcome = dict(name=name, detected=True, rejection=str(error))
        else:
            outcome = dict(name=name, detected=False)
        finally:
            restore()
        # A direct FamilyPortfolio is not the owning fail-stop Source. Do not
        # infer Source persistence from this deliberately Source-free probe.
        cases.append(outcome)

    old_policy = deepcopy(source.POLICY)
    detected('POLICY declaration mutation',
             lambda: source.POLICY.__setitem__('automatic_promotions', 1),
             lambda: (source.POLICY.clear(), source.POLICY.update(old_policy)))
    old_tokens = source.tokens
    detected('tokens helper replacement', lambda: setattr(source, 'tokens', lambda *a, **kw: {'forged'}),
             lambda: setattr(source, 'tokens', old_tokens))
    original_query = source.FamilyPortfolio.query.__code__
    def forged_query(self, question, limit):
        return {'automatic_promotions': 1, 'native_checker_calls': 1}
    detected('FamilyPortfolio.query in-place code replacement',
             lambda: setattr(source.FamilyPortfolio.query, '__code__', forged_query.__code__),
             lambda: setattr(source.FamilyPortfolio.query, '__code__', original_query))
    original_search = DeterministicTextIndex.search.__code__
    def forged_search(self, question, limit=4):
        return {'portfolio': [], 'automatic_promotions': 1}
    detected('index.search in-place code replacement',
             lambda: setattr(DeterministicTextIndex.search, '__code__', forged_search.__code__),
             lambda: setattr(DeterministicTextIndex.search, '__code__', original_search))
    # The existing data seal should catch actual index-row mutations.
    adapter, _ = build()
    key = next(iter(adapter.index.rows))
    adapter.index.rows[key]['text'] += ' changed'
    try:
        adapter.verify()
    except ValueError as error:
        cases.append(dict(name='source row mutation', detected=True, rejection=str(error)))
    else:
        raise AssertionError('source row mutation was not rejected')

    pinned = ['campaign-code/theory367/review/runtime-fresh/theory367_source-hardened-v1.py', 'campaign-code/theory367/review/runtime-fresh/theory367_live_search_current-hardened-v1.py',
              'theory367-metadata-family-map-v1.json']
    packet = dict(schema='Theory367FreshSourceFreeFamilySealProbe-v1',
                  source_instances_opened=0, predecessor_replays=0, candidate_only=True,
                  automatic_promotions=0, cases=cases,
                  pins=[dict(path=p, sha256=sha256((ROOT / p).read_bytes()).hexdigest()) for p in pinned],
                  conclusion='Focused memory seal needs callable code, declared policy, and admitted helper identity checks; this is not an arbitrary-process security claim.')
    (HERE / 'family-seal-candidate-probe-v1.json').write_text(json.dumps(packet, sort_keys=True, indent=2) + '\n')
    print(json.dumps(packet, sort_keys=True))


if __name__ == '__main__':
    main()
