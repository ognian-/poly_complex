"""Root's separate literal implementation for the new paid producer review."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha


def reduce_word(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return stack


def inv(word):
    return [-x for x in word[::-1]]


def trace(source, moves):
    rows = [list(w) for w in source]; states = [[w[:] for w in rows]]
    for move in moves:
        assert type(move) is int and 0 <= move < 14
        if move < 2:
            rows[move] = inv(rows[move])
        elif move < 6:
            i = (move-2)//2; j = 1-i
            rows[i] = reduce_word(rows[i]+(rows[j] if move % 2 == 0 else inv(rows[j])))
        else:
            i = (move-6)//4; a = (1,-1,2,-2)[(move-6)%4]
            rows[i] = reduce_word([a]+rows[i]+[-a])
        states.append([w[:] for w in rows])
    lengths = [sum(map(len,s)) for s in states]
    return states, (len(moves), max(lengths), sum(lengths))


def build():
    data = json.loads((ROOT/'theory284-ac.json').read_text())
    proposed = observed = calls = 0
    for case in data['cases']:
        for row in case['candidate_registry'].values():
            states, vector = trace(case['source'], row['native_path'])
            assert states[-1] == [[1],[2]]
            proposed += 1; calls += len(row['native_path'])
        for comparison in case['comparisons']:
            for arm in comparison['arms'].values():
                outcomes = [r['outcome'] for r in arm['acquisitions'] if 'outcome' in r]
                outcomes += [r['outcome'] for r in arm['attempts']]
                cost = 0
                for out in outcomes:
                    states, vector = trace(case['source'], out['attempted_native_moves'])
                    assert states == out['literal_states']
                    assert vector == (len(out['attempted_native_moves']),out['observed_peak'],out['observed_work'])
                    assert out['native_calls_total'] == 2*vector[0]
                    cost += out['native_calls_total']; observed += 1; calls += vector[0]
                assert cost == arm['native_calls_total'] <= 4096
    def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}
    install('theory284-ac-review.json', json_data({'schema':'Theory284RootACReview-v1',
        'reviewer':'root, not author of AC producer', 'automatic_promotions':0,
        'review':pin('theory284-ac-review.md'),
        'pins':[pin(p) for p in ('theory284-ac.md','theory284-ac-proof.md','theory284-ac.json','apoly/theory284_ac.py','apoly/theory284_ac_review.py')],
        'distinct_full_paths':proposed,'observed_executions':observed,'additional_reviewer_steps':calls,
        'all_literal_targets_and_paid_costs_match':True,'written_composition_argument':'accepted within printed guards',
        'success_gain':False,'general_AC_claim':False}))
    print({'paths':proposed,'observed':observed,'reviewer_steps':calls})


if __name__ == '__main__': build()
