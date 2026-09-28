"""Freeze the current research baseline and prospective questions."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

QUESTIONS = [
    ('H1', 'actual elliptic two isogeny non Tate crosswise cycle degree channel trace'),
    ('W1', 'non product admissible Thom cap ordinary boundary cubical subdivision'),
    ('A1', 'nonminimal Hom arity four five nonlinear lower component moduli'),
    ('M1', 'integer boundary energy Schur complement congruence gluing lattice'),
    ('F1', 'filtered Lie bracket weighted degeneration rank changing groupoid'),
    ('P1', 'finite polynomial candidate completeness tropical boundary multiplicity'),
    ('D1', 'invariant differential reflexive Kahler quotient cotorsion'),
    ('C1', 'path cone homotopy transfer Bernoulli recurrence comparison coherence'),
]

def build():
    config = json.loads((ROOT/'search-current.json').read_text())
    paths = ['AGENTS.md','SETUP.md','benchmark-halo-protocol.md',
             'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
             'mechanism-discovery-protocol.md','search-manual.md','search-current.json',
             'global-relation-complex-roadmap.md','theory313-successor-seed.md',
             'theory313-closure.json','theory313-policy-correction.json',
             'theory313-conditioned-halo-v2.json','theory313-policy-v2.json',
             'theory314-plan.md','apoly/theory314_baseline.py',*config['data'].values()]
    install('theory314-baseline.json',json_data({
        'schema':'Theory314Baseline-v1',
        'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
        'current_config':config,'first_work':40248,'last_work':40279,
        'inherited_hard_obligations':15,'automatic_promotions':0}))
    install('theory314-search-questions.json',json_data({
        'schema':'Theory314FrozenQuestions-v1','configuration':config['data'],
        'questions':[{'id':k,'text':v} for k,v in QUESTIONS],
        'per_arm_limit':2,'automatic_promotions':0}))
    # Target/interface names are requests, not pre-authorized constructors.
    install('theory314-prospective-question.json',json_data({
        'schema':'Theory314ProspectiveQuestion-v1',
        'question':'Can a supplied integral boundary datum construct a native coupled response and its exact integer minimum with residue-class correction?',
        'given':[{'id':'boundary','type':'IntegralBoundaryDatum',
                  'value':{'coefficient':'Z','receiver':'coupled-three-state-integral-pencil','boundary':7}}],
        'goal':{'output_type':'NativeIntegralBoundaryMinimum',
                'alternatives':[{'rule':'integral-boundary-minimum', 'inputs':[
                    {'rule':'coupled-boundary-family','inputs':[{'object':'boundary'}]}]}],
                'accepted_statuses':['constructed']},
        'bounds':{'max_steps':2,'max_nodes':24,'max_candidates':3,'checker_budget':2},
        'baseline_config':{'path':'theory313-current-config.json','sha256':file_sha(ROOT/'theory313-current-config.json')},
        'first_origin':'manual prospective question before new family implementation; not autonomous discovery',
        'unknowns':['integer boundary family','actual reconstruction lattice','exact nearest-lattice correction'],
        'automatic_promotions':0}))
    print('PASS Theory314 baseline and prospective questions frozen')

if __name__ == '__main__':
    build()
