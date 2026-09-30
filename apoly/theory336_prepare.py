"""Freeze the actual Theory335 closure baseline and prospective questions."""
import json, subprocess
from theory257_adjudication import ROOT, file_sha, install, json_data

def run():
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert head=='3ce7f0e559c0edfaf59bebc8e2f060825c047b4e'
    cfg=json.loads((ROOT/'search-current.json').read_text())
    paths=list(cfg['data'].values())+['theory335-closure.json','theory335-successor-seed.md',
      'AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md']
    install('theory336-baseline.json',json_data(dict(schema='Theory336Baseline-v1',commit=head,
      data=cfg['data'],pins=[dict(path=p,sha256=file_sha(ROOT/p)) for p in paths],automatic_promotions=0)))
    qs=[
      ('Q1','Native torus cup comparison period normalization actual geometric chain homotopy'),
      ('Q2','Triple composition associator higher native filler selected comparison gauge'),
      ('Q3','Compact support approximation two different lift producers kernel support summand'),
      ('Q4','Shared finite compact factor weighted support envelope natural pullback'),
      ('Q5','Actual Abel coordinates selfadjoint Dirichlet spectral current negative Sobolev'),
      ('Q6','Covariant fractional spectral domain chart transport delta jet Mellin boundary')]
    install('theory336-questions.json',json_data(dict(schema='Theory336Questions-v1',
      questions=[dict(id=i,text=t) for i,t in qs],automatic_promotions=0)))
    print('PASS Theory336 baseline and prospective questions')

if __name__=='__main__':run()
