"""Main-owned baseline freeze; no mathematical promotion."""
import json, subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

BASELINE = '02211a841a79365b8f6006e0e10470072aaa1857'
QUESTIONS = [
 ('Q1', 'actual scroll correspondence rational Chow idempotent target membership'),
 ('Q2', 'Hirzebruch fixed component section chamber polynomial producer'),
 ('Q3', 'marked transverse cap barycentric subdivision homotopy Fitting support'),
 ('Q4', 'Kummer actual cut meromorphic primitive finite part pole moving boundary'),
 ('Q5', 'radial contraction change basepoint overlap next homotopy coherence'),
 ('Q6', 'A1 metric nonmanufactured forcing Dirichlet inverse harmonic moment'),
 ('Q7', 'overlap gauge observability coercivity simultaneous linear witness'),
 ('Q8', 'ordinary polynomial coefficient fracture stationary injective derived limit'),
 ('Q9', 'homogeneous isolated cubic all degree PDE certificate Bernstein Sato'),
 ('Q10', 'full Fitting ideal scalar order specialization nonconservative observer')]

def build():
    head = subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip()
    assert head == BASELINE
    cfg = json.loads((ROOT/'search-current.json').read_text())
    paths = ['AGENTS.md','SETUP.md','theory330-plan.md','search-current.json',
             'search-manual.md','benchmark-halo-protocol.md','corpus-observatory.md',
             'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
             'theory329-successor-seed.md','theory329-main-integration.md',
             'theory329-conditioned-halo.json','theory329-closure.json']
    paths += list(cfg['data'].values())
    install('theory330-baseline.json', json_data({
        'schema':'Theory330Baseline-v1','commit':head,'data':cfg['data'],
        'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
        'standing_broad_gates_open':15,'automatic_promotions':0}))
    install('theory330-search-questions.json', json_data({
        'schema':'Theory330FrozenQuestions-v1','baseline_commit':head,
        'origin':'authorized successor and corrected wave42 review before new implementations',
        'questions':[{'id':i,'query':q} for i,q in QUESTIONS],
        'not_blind_literature_discovery':True,'automatic_promotions':0}))
    print('PASS baseline freeze', head)

if __name__ == '__main__': build()
