"""Pin inputs and genuinely pre-proof semantic questions."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
Q=[
 ('Q1','Can a fully specified projective bundle-and-section family retain its Chow class across a singular fibre?','hyperkahler Chern normal bundle section Chow specialization multiplicity'),
 ('Q2','Does failure of an L2 deformation primitive prevent algebraic cycle transport in the same named family?','RDIC L2 primitive Chow flat family degeneration'),
 ('Q3','Which closed domains glue the stratified total complex across a regular or rank-changing interface?','RDIC minimal maximal transmission domain chain differential'),
 ('Q4','Can a fold retain the metric of the full overlap correction cube?','fold period metric triple Cech Thom correction cube'),
 ('Q5','Is the native four-channel Chow residual zero by an actual symmetry or correspondence?','Hodge Poincare Chow isogeny channel projector residual'),
 ('Q6','What extra data makes the filtered endpoint homotopy relative or coherent?','relative filtered curvature homotopy C infinity support'),
 ('Q7','How do constraint perturbations change the sharp quartic obstruction and exact repair?','ruler metric perturbation quartic discriminant rank repair'),
 ('Q8','Can multiplicity transport be retained when ramified roots are folded?','factorization Work2 ramification cycle multiplicity trace fold'),
 ('Q9','Which rationality and coefficient guards are needed between bundle cohomology and von Neumann cohomology?','Dolbeault rational Hodge von Neumann trace comparison'),
 ('Q10','Can a historical receiver supply a missing geometric producer rather than another vanishing observer?','Hodge actual cycle producer semiregularity Chow correspondence')]
if __name__=='__main__':
 cfg=json.loads((ROOT/'search-current.json').read_text())
 paths=['AGENTS.md','SETUP.md','theory320-plan.md','search-current.json','search-manual.md',
  'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
  'theory319-successor-seed.md','theory319-main-integration.md','theory319-conditioned-halo.json','theory319-grammar-clarifications.json']+list(cfg['data'].values())
 paths+=['theory319-'+x+'.md' for x in ('rdic','fold','geometry','hodge','transfer','metric','hyperkahler','producer')]
 commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 install('theory320-baseline.json',json_data({'schema':'Theory320Baseline-v1','commit':commit,'data':cfg['data'],
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],'inherited_obligations':'15 broad benchmark gates plus named319 successor debts','automatic_promotions':0}))
 install('theory320-search-questions.json',json_data({'schema':'Theory320FrozenQuestions-v1','baseline_commit':commit,
  'questions':[dict(id=i,question=q,query=s) for i,q,s in Q],'origin':'root inherited frontier before concrete proof ASTs','automatic_promotions':0}))
 print('frozen',commit,len(paths),'pins',len(Q),'questions')
