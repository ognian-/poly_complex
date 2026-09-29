"""Pin inputs and genuinely pre-proof semantic questions."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
Q=[
 ('Q1','Can new actual bundle or zero-set data produce a class outside the calibrated span?','Hodge nondivisor actual bundle section Chow cycle producer'),
 ('Q2','Can the nonregular joint fibre acquire a canonical flat specialization with excess data?','flat limit excess intersection regular section saturation Chow'),
 ('Q3','Which actual trace-image relations define invariant closed domains?','RDIC trace image relation maximal minimal boundary domain'),
 ('Q4','Can a closed transmission domain supply a self-adjoint spectral comparison?','singular logarithmic derivative adjoint Hilbert complex spectrum'),
 ('Q5','Can the eight-period correction cube be realized relative to a genuine geometric boundary and filtration?','Work2 relative filtered Thom cube periods de Rham'),
 ('Q6','Which higher homotopies compare different relative filtered choices?','relative filtered curvature homotopy coherence obstruction'),
 ('Q7','Which geometric branch certificates survive a change of metric or coordinates?','ruler unfolding branch metric pullback conditioning'),
 ('Q8','Can a trace retain an isolated algebraic collision fibre without losing multiplicity?','RDIC von Neumann trace atom nilpotent multiplicity specialization'),
 ('Q9','Does genuinely new higher or family data detect what ordinary Deligne transport loses?','higher Chow normal function relative regulator Kummer boundary'),
 ('Q10','Which Chow channel transports extend beyond the native marked isogeny?','pointed Poincare torsion Chow isogeny complete projector')]

if __name__=='__main__':
 cfg=json.loads((ROOT/'search-current.json').read_text())
 paths=['AGENTS.md','SETUP.md','theory321-plan.md','search-current.json','search-manual.md',
  'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
  'theory320-successor-seed.md','theory320-main-integration.md','theory320-conditioned-halo-v2.json','theory320-publication-clarifications.md','theory320-rdic-clarification.md']+list(cfg['data'].values())
 paths+=['theory320-'+x+'.md' for x in ('rdic','fold','hodge','transfer','metric','joint')]
 commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 install('theory321-baseline.json',json_data({'schema':'Theory321Baseline-v1','commit':commit,'data':cfg['data'],
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],'inherited_obligations':'15 broad benchmark gates plus named320 successor debts','automatic_promotions':0}))
 install('theory321-search-questions.json',json_data({'schema':'Theory321FrozenQuestions-v1','baseline_commit':commit,
  'questions':[dict(id=i,question=q,query=s) for i,q,s in Q],'origin':'root inherited frontier before concrete proof ASTs','automatic_promotions':0}))
 print('frozen',commit,len(paths),'pins',len(Q),'questions')
