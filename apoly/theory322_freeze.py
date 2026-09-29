"""Pin inputs and genuinely pre-proof semantic questions."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
Q=[
 ('Q1','Which actual nondivisor cycle construction has a named geometric receiver and a computable projection?','Weil nondivisor sheaf algebraic cycle actual curve transform'),
 ('Q2','Can relative mapping cone data repair a gauge that loses boundary support without erasing periods?','relative mapping cone de Rham filtered boundary gauge periods'),
 ('Q3','What is the nonharmonic singular operator spectrum on actual closed domains?','RDIC nonharmonic Bessel singular adjoint trace spectrum'),
 ('Q4','Which spectral response changes when matching intervals have unequal lengths?','transmission unequal interval matching secular spectral gap'),
 ('Q5','Can regular representation specialize a finite flat algebra to a nilpotent trace spectrum?','finite flat regular representation nilpotent specialization trace spectrum'),
 ('Q6','Does weak convergence of trace spectral measures preserve kernel dimension or determinant?','trace spectral measure kernel discontinuity Mellin determinant degeneration'),
 ('Q7','Which indecomposable higher family can detect the ordinary Deligne blind spot?','higher Chow indecomposable regulator normal function family detector'),
 ('Q8','Can nearby cycle multiplicity be compared to tracial module length by an actual functor?','nearby cycles specialization multiplicity module regular representation functor')]

if __name__=='__main__':
 cfg=json.loads((ROOT/'search-current.json').read_text())
 paths=['AGENTS.md','SETUP.md','theory322-plan.md','search-current.json','search-manual.md',
  'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
  'theory321-successor-seed.md','theory321-main-integration.md','theory321-conditioned-halo.json']+list(cfg['data'].values())
 paths+=['theory321-'+x+'.md' for x in ('rdic','fold','hodge','atomic','metric','joint')]
 commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 install('theory322-baseline.json',json_data({'schema':'Theory322Baseline-v1','commit':commit,'data':cfg['data'],
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],'inherited_obligations':'15 broad benchmark gates plus named321 successor debts','automatic_promotions':0}))
 install('theory322-search-questions.json',json_data({'schema':'Theory322FrozenQuestions-v1','baseline_commit':commit,
  'questions':[dict(id=i,question=q,query=s) for i,q,s in Q],'origin':'root inherited frontier before concrete proof ASTs','automatic_promotions':0}))
 print('frozen',commit,len(paths),'pins',len(Q),'questions')

