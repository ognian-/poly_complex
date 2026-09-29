"""Freeze Theory318 inputs and pre-construction semantic questions."""
import json
import subprocess
from pathlib import Path
from theory257_adjudication import ROOT, file_sha, install, json_data

QUESTIONS = [
 ('Q1','Can native geometric deformation incidence produce module-valued cohomology with a genuine nonintegral obstruction?','RDIC coboundary deformation projection trace'),
 ('Q2','When does reduced cohomology vanishing fail to supply a native primitive or uniform filling estimate?','closed range reduced cohomology weight primitive'),
 ('Q3','Can local chart complexes glue without identifying spatial derivatives with fibrewise module maps?','chart intertwiner differential complex coefficient'),
 ('Q4','Can an approximate metric certificate be repaired exactly with a retained positive margin on the ruler receiver?','ruler positivity exact correction syzygy'),
 ('Q5','Can higher-order compatibility distinguish an infinitesimal ruler flex from an actual configuration path?','ruler rigidity second order deformation'),
 ('Q6','What supported comparison retains Thom periods on a nonproduct geometric chain?','Work2 Thom supported relative Cech period'),
 ('Q7','How do native octic cycle classes transform when channel-defining branches are permuted?','native octic Galois branch channel descent'),
 ('Q8','Which filtered geometric comparison survives the strict-real obstruction and singular unary transport?','filtered projective bundle rational comparison higher SDR'),
 ('Q9','What quotient-lattice data makes multi-boundary integral elimination independent of order?','integral boundary congruence Schur quotient lattice'),
 ('Q10','Which overlap and associator residuals survive trace-corner composition or local primitive gluing?','balanced corner associator Cech period primitive')]

if __name__ == '__main__':
    config=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','theory318-plan.md','theory317-successor-seed.md',
      'theory317-main-integration.md','search-current.json','search-manual.md',
      'benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md']+list(config['data'].values())
    paths += ['theory317-'+s+'.md' for s in ('hodge','geometry','transfer','metric','charts','spectral','corner','quotient')]
    source=ROOT.parent/'poly-assist/sources/arxiv/2609.22077v1/source/paperThomson__2_.tex'
    packet={'schema':'Theory318Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'source':{'path':str(source),'sha256':file_sha(source),'version':'2609.22077v1','mirror_read_only':True},
      'questions':[{'id':i,'question':q,'query':s} for i,q,s in QUESTIONS],
      'broad_obligations':'15 inherited broad gates; see pinned Theory317 conditioned halo',
      'automatic_promotions':0}
    packet['pins'].append({'path':'theory317-conditioned-halo.json','sha256':file_sha(ROOT/'theory317-conditioned-halo.json')})
    install('theory318-baseline.json',json_data(packet))
    install('theory318-search-questions.json',json_data({'schema':'Theory318FrozenQuestions-v1','baseline_commit':packet['commit'],'questions':packet['questions'],'first_origin':'user request, inherited frontier and root manual questions; no proof AST yet','automatic_promotions':0}))
    print('Frozen',packet['commit'],len(paths),'pins',len(QUESTIONS),'questions')
