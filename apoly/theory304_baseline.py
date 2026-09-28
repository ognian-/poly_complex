"""Freeze reviewed predecessor, protocol inputs, and prospective search questions."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory304_source_probe import QUESTIONS, ARMS, BACKEND
from theory303_live_search_current import CURRENT


def build():
    expected = '1e4646c5e02f3f5e6da64ddc0c2181cb1a5788e3'
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    assert head == expected
    config = json.loads((ROOT/'search-current.json').read_text())
    assert config['backend'] == BACKEND and config['data'] == CURRENT
    paths = ['AGENTS.md', 'SETUP.md', 'benchmark-halo-protocol.md',
             'corpus-observatory.md', 'atlas-trajectory-synthesis-protocol.md',
             'mechanism-discovery-protocol.md', 'search-current.json', 'search-manual.md',
             'global-relation-complex-roadmap.md', 'theory303.md', 'theory303-successor-seed.md',
             'theory303-closure.json', 'theory303-obligation-transitions.json',
             'halo-deltas/theory303/manifest.json', 'benchmark-clients/manifest-v31.json',
             'four-campaigns-theory300-303-closure.json', 'theory304-plan.md',
             'theory304-blind-agent.md', 'theory304-blind-agent.json'] + list(CURRENT.values())
    install('theory304-baseline.json', json_data({'schema': 'Theory304Baseline-v1',
        'commit': head, 'first_work': 39979, 'current_data': CURRENT,
        'inherited_hard_obligations': 15, 'automatic_promotions': 0,
        'pins': [{'path': p, 'sha256': file_sha(ROOT/p)} for p in paths],
        'worktree_note': 'new campaign planning, blind packet and independent in-progress code only'}))
    install('theory304-search-questions.json', json_data({'schema': 'Theory304FrozenQuestions-v1',
        'baseline_commit': head, 'configuration': CURRENT, 'backend': BACKEND,
        'questions': [{'id': key, 'text': text} for key, text in QUESTIONS],
        'arms': list(ARMS), 'per_arm_limit': 3, 'automatic_promotions': 0,
        'first_origin_note': 'questions motivated by prior reviewed frontier and wave39 assessment; not blind-to-literature discoveries',
        'new_campaign_results_visible': False}))
    print('PASS baseline and eight prospective predecessor questions')


if __name__ == '__main__':
    build()
