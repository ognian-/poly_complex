"""Freeze Theory325 inputs and prospective questions, before constructions."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

QUESTIONS = [
 ('Q1', 'What effective local analytic input controls the regular part of the projected K3 regulator?', 'Kummer regulator effective remainder logarithmic degeneration normal function period'),
 ('Q2', 'Can the two nearby singular fibres be compared with the central fibre without substituting a one-fibre receiver?', 'two fibre collision I2 I4 local category gluing monodromy primitive bulk'),
 ('Q3', 'Which products and higher gauge comparisons are native to the algebraic relative pair?', 'relative cup product Cech de Rham cone Alexander Whitney filtered homotopy'),
 ('Q4', 'Can geometric finite covers supply positive Hilbert module transports with the trace and measure fixed?', 'finite cover cyclic multiplication unitary evaluation trace measure metric'),
 ('Q5', 'Can logarithmic convergence remain controlled when a genuine geometric family loses its spectral gap?', 'logarithmic uniform integrability spectral density zero kernel determinant circle'),
 ('Q6', 'Which actual-domain cluster data certify spectral response through internal crossings?', 'spectral cluster residual projection perturbation gap trace response heat'),
 ('Q7', 'Which historical obstruction changes after retaining the relative weight pair or two-fibre overlap?', 'relative weight acyclic pair gluing overlap obstruction native filler'),
 ('Q8', 'Can typed sketches combine new geometric producers without suppressing native or coefficient debt?', 'typed construction sketch trace relative comparison missing producer guarded feedback'),
]

if __name__ == '__main__':
    cfg = json.loads((ROOT/'search-current.json').read_text())
    paths = ['AGENTS.md', 'SETUP.md', 'theory325-plan.md', 'search-current.json', 'search-manual.md',
             'benchmark-halo-protocol.md', 'corpus-observatory.md', 'atlas-trajectory-synthesis-protocol.md',
             'mechanism-discovery-protocol.md', 'theory324-successor-seed.md', 'theory324-main-integration.md',
             'theory324-conditioned-halo.json', 'theory324-closure.json',
             'apoly/theory323_cache.py', 'apoly/theory323_source.py'] + list(cfg['data'].values())
    paths += ['theory324-'+s+'.md' for s in ('hodge', 'fold', 'specialization', 'rdic')]
    commit = subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip()
    install('theory325-baseline.json', json_data({'schema':'Theory325Baseline-v1', 'commit':commit,
      'data':cfg['data'], 'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'inherited_obligations':'15 broad gates plus the five Theory324 successor lanes', 'automatic_promotions':0}))
    install('theory325-search-questions.json', json_data({'schema':'Theory325FrozenQuestions-v1',
      'baseline_commit':commit, 'origin':'inherited frontier before concrete outputs',
      'questions':[dict(id=i,question=q,query=s) for i,q,s in QUESTIONS], 'automatic_promotions':0}))
    print('frozen', commit, len(paths), 'pins', len(QUESTIONS), 'questions')
