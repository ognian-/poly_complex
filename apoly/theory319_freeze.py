"""Freeze actual campaign inputs and questions; no theorem promotion."""
import json
import subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data

QUESTIONS=[
('Q1','Can a varying cochain differential be made parallel without changing its metric?','weighted cochain connection metric parallel singular spectrum'),
('Q2','Which zero-set and flat-weight changes separate reduced ranks, primitives and determinant class?','RDIC flat weight reduced cohomology determinant primitive'),
('Q3','Can nonproduct supported geometry retain nonempty triple faces and their boundary corrections?','Work2 supported Thom triple intersection ordinary boundary'),
('Q4','Does the terminating higher projection satisfy commutative suspended shuffle relations?','A infinity C infinity shuffle projection SDR'),
('Q5','Which actual filtered comparison survives the projective-bundle endpoint obstruction?','filtered projective bundle comparison curvature rational PL'),
('Q6','How does exact positive certificate repair behave at a coefficient rank jump?','metric Gram repair positivity rank jump syzygy'),
('Q7','What is the literal native cycle transport when c changes to i c?','octic isogeny channel Galois parameter class descent'),
('Q8','Can a fold preserve parallel overlap cohomology and graded law composition?','fold Cech overlap period trace graded associator'),
('Q9','Can a resolved correspondence pull a nondivisor Chern class to a named Hodge receiver?','Hodge cycle producer Chern correspondence isogeny Weil'),
('Q10','Which actual bundle deformation has a quadratic-only obstruction and a spectral primitive?','hyperholomorphic Yoneda Kuranishi harmonic obstruction'),
('Q11','When does changing a local realization leave the target Chern class unchanged?','fixed bundle Chern character Atiyah deformation semiregularity'),
('Q12','Which rational and projective hypotheses are missing in a quaternionic transport proposal?','Hodge rational quaternionic projective transport metric')]

if __name__=='__main__':
    cfg=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','theory319-plan.md','search-current.json','search-manual.md',
           'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
           'mechanism-discovery-protocol.md','theory318-successor-seed.md','theory318-main-integration.md',
           'theory318-conditioned-halo.json']+list(cfg['data'].values())
    paths+=['theory318-'+s+'.md' for s in ('rdic','geometry','transfer','ruler','hodge','metric','overlap','corner')]
    note=ROOT.parent.parent/'tmp/hyper-kahler-hodge.md'
    # The note is outside github, under the account's tmp directory.
    note=ROOT.parents[1]/'tmp/hyper-kahler-hodge.md'
    packet={'schema':'Theory319Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
            'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
            'note':{'path':str(note),'sha256':file_sha(note)},'data':cfg['data'],
            'inherited_obligations':'15 broad benchmark gates; Theory318 named receiver debts remain distinct',
            'automatic_promotions':0}
    install('theory319-baseline.json',json_data(packet))
    install('theory319-search-questions.json',json_data({'schema':'Theory319FrozenQuestions-v1',
            'baseline_commit':packet['commit'],'questions':[dict(id=i,question=q,query=s) for i,q,s in QUESTIONS],
            'origin':'root inherited frontier and user note before new proof ASTs','automatic_promotions':0}))
    print('frozen',packet['commit'],len(paths),'pins',len(QUESTIONS),'questions')
