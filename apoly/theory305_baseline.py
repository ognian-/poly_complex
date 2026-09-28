"""Pin Theory305 scope and prospective questions, without a fictitious blind run."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory304_live_search_current import CURRENT

QUESTIONS = [
    ['integral-discriminant', 'integral discriminant quadratic form isotropic order two overlattice curve lattice saturation'],
    ['noisy-spectral', 'rational sample error interval inverse pole residue separation positive response metric'],
    ['native-localization', 'native completed noncommutative localization inverse coefficient Ore filtration curvature'],
    ['metric-refinement', 'chain quotient kernel homology refinement pulled back metric Schur residual spectral'],
    ['ordered-Massey', 'Heisenberg group cochains ordered cup product Massey defining system sign comparison'],
    ['relative-family', 'relative Prym Chow family canonical discrepancy blowup singular cycle multiplicity']]


def build():
    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    assert commit == '8feaa4480de8d777be641dea8927a838a231c082'
    paths = ['AGENTS.md', 'SETUP.md', 'benchmark-halo-protocol.md', 'corpus-observatory.md',
             'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
             'search-manual.md', 'search-current.json', 'global-relation-complex-roadmap.md',
             'theory304.md', 'theory304-successor-seed.md', 'theory304-closure.json',
             'theory304-obligation-transitions.json', 'theory304-conditioned-halo.json',
             'theory305-plan.md', 'apoly/theory305_baseline.py'] + list(CURRENT.values())
    pin = lambda p: {'path': p, 'sha256': file_sha(ROOT/p)}
    install('theory305-baseline.json', json_data({
        'schema': 'Theory305Baseline-v1', 'commit': commit, 'current_data': CURRENT,
        'first_work': 40019, 'inherited_hard_obligations': 15,
        'pins': list(map(pin, paths)), 'automatic_promotions': 0,
        'fresh_blind_status': 'pending: workers returned usage-limit errors; no blind receipt claimed',
        'corpus_gate': 'closed until fresh blind packet freezes'}))
    install('theory305-search-questions.json', json_data({
        'schema': 'Theory305FrozenQuestions-v1', 'baseline_commit': commit,
        'configuration': CURRENT, 'backend': 'theory304_live_search_current',
        'questions': [{'id': key, 'text': value} for key, value in QUESTIONS],
        'arms': ['metadata', 'reviewed_roles'], 'per_arm_limit': 3,
        'maximum_source_contacts': 36, 'new_campaign_results_visible': False,
        'first_origin': 'reviewed predecessor successor; not an independent blind benchmark',
        'automatic_promotions': 0}))
    print('Pinned Theory305 baseline and six prospective questions; blind gate pending')


if __name__ == '__main__':
    build()
