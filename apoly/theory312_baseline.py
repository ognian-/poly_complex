"""Pin prospective questions before Theory312 discovery/publication."""
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory311_live_search_current import CURRENT

QUESTIONS = [
    ('W1', 'cup product Poincare dual intersection geometric cycle boundary witness'),
    ('R1', 'interchange crossed module relative law strict coherent product transfer'),
    ('F1', 'contraction kernel ideal higher multiplication Massey obstruction'),
    ('G1', 'elliptic graph divisor mixed correspondence deck surface character survival'),
    ('C1', 'cubical simplicial staircase simultaneous movement integral admissibility'),
    ('M1', 'nested integral gluing discriminant extension exponent staged projection'),
]

def build():
    paths = ['AGENTS.md', 'SETUP.md', 'benchmark-halo-protocol.md',
             'corpus-observatory.md', 'atlas-trajectory-synthesis-protocol.md',
             'mechanism-discovery-protocol.md', 'search-manual.md',
             'search-current.json', 'global-relation-complex-roadmap.md',
             'theory311-main-integration.md', 'theory311-successor-seed.md',
             'theory311-closure.json', 'theory311-conditioned-halo.json',
             'theory312-plan.md', 'apoly/theory312_baseline.py', *CURRENT.values()]
    install('theory312-baseline.json', json_data({
        'schema': 'Theory312Baseline-v1',
        'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT,
                                         text=True).strip(),
        'pins': [{'path': p, 'sha256': file_sha(ROOT / p)} for p in paths],
        'current_data': CURRENT, 'first_work': 40204,
        'inherited_hard_obligations': 15, 'automatic_promotions': 0}))
    install('theory312-search-questions.json', json_data({
        'schema': 'Theory312FrozenQuestions-v1', 'configuration': CURRENT,
        'questions': [{'id': k, 'text': v} for k, v in QUESTIONS],
        'per_arm_limit': 2, 'automatic_promotions': 0}))
    print('PASS Theory312 baseline and six prospective questions')

if __name__ == '__main__':
    build()
