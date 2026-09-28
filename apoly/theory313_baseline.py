"""Freeze predecessor data and prospective questions before development."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha
CURRENT = json.loads((ROOT / 'theory312-current-config.json').read_text())['data']

QUESTIONS = [
    ('H1', 'Fermat surface curve product domination crosswise graph non Tate correspondence'),
    ('W1', 'Thom cap admissible semialgebraic chains cubical face topological double complex'),
    ('R1', 'nonminimal Hom complex contraction affine obstruction lower component ambiguity'),
    ('M1', 'integral ports nested gluing extension coupled Schur spectral response'),
    ('X1', 'homological perturbation exact correction primitive transport chain homotopy'),
    ('C1', 'face comparison orientation cap product commuting subdivision integral coefficients'),
]

def build():
    paths = ['AGENTS.md', 'SETUP.md', 'benchmark-halo-protocol.md',
             'corpus-observatory.md', 'atlas-trajectory-synthesis-protocol.md',
             'mechanism-discovery-protocol.md', 'search-manual.md',
             'search-current.json', 'global-relation-complex-roadmap.md',
             'theory312-main-integration.md', 'theory312-successor-seed.md',
             'theory312-closure.json', 'theory312-conditioned-halo.json',
             'theory313-plan.md', 'apoly/theory313_baseline.py', *CURRENT.values()]
    install('theory313-baseline.json', json_data({
        'schema': 'Theory313Baseline-v1',
        'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'pins': [{'path': p, 'sha256': file_sha(ROOT / p)} for p in paths],
        'current_data': CURRENT, 'first_work': 40224,
        'inherited_hard_obligations': 15, 'automatic_promotions': 0}))
    install('theory313-search-questions.json', json_data({
        'schema': 'Theory313FrozenQuestions-v1', 'configuration': CURRENT,
        'questions': [{'id': k, 'text': v} for k, v in QUESTIONS],
        'per_arm_limit': 2, 'automatic_promotions': 0}))
    print('PASS Theory313 baseline and six prospective questions')

if __name__ == '__main__':
    build()
