"""Freeze prospective questions and blind packets before conditioned discovery."""
import json,subprocess,sys
from theory257_adjudication import ROOT,install,json_data,file_sha
BASELINE='57bdceed7c490a302806eb0b39db406251657984'
QUESTIONS=[
 ('Q1','Can an actual nonlinear scroll producer enlarge the hyperplane-square span on one smooth cubic?', 'cubic scroll polynomial ideal nonlinear surface primitive class producer span'),
 ('Q2','Which complete class comparison is valid for the new actual producer subspace?', 'full class comparison Hodge primitive Gram kernel cokernel certified target'),
 ('Q3','Can the proper three-plane section relation become an actual oriented trace chain?', 'Work2 proper pencil degeneration fundamental chain boundary multiplicity section'),
 ('Q4','Can marked cap-plus-push be realized on native chains with refinement coherence?', 'marked isogeny graph fibre cap cocycle chain pushforward triangulation homotopy'),
 ('Q5','What fixes the normalized actual Kummer Abel-strip regulator and its moving-boundary primitive?', 'Kummer Abel membrane regulator normal function Gauss Manin Picard Fuchs period Tate gauge'),
 ('Q6','What native higher correction repairs the identity-prefix promotion of a J-relative action?', 'native Cech bar anchored coproduct contraction higher homotopy log action'),
 ('Q7','Which actual singular-integration higher map corrects its product defect?', 'de Rham integration singular cup iterated integral A infinity product homotopy'),
 ('Q8','Can an actual Green construction handle forcing inside the modified Kummer metric patch?', 'Kummer metric A1 patch forcing Poincare Green elliptic geometric mean'),
 ('Q9','What comparison cone retains the coefficient defect hidden by the Koszul observer?', 'restricted product completion cone skyscraper trace inverse limit Koszul defect'),
 ('Q10','Can residual-directed synthesis guide native span growth and chain construction without source casts?', 'construction sketch native cycle producer missing input span residual fold complete comparison')]
def baseline():
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip();assert head==BASELINE
 cfg=json.loads((ROOT/'search-current.json').read_text())
 paths=['AGENTS.md','SETUP.md','theory329-plan.md','search-current.json','search-manual.md',
  'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
  'mechanism-discovery-protocol.md','theory328-successor-seed.md','theory328-successor-advisory.md',
  'theory328-main-integration.md','theory328-conditioned-halo.json','theory328-closure.json',
  'apoly/theory323_cache.py','apoly/theory323_source.py']+list(cfg['data'].values())
 install('theory329-baseline.json',json_data({'schema':'Theory329Baseline-v1','commit':head,'data':cfg['data'],
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
  'inherited_obligations':'fifteen broad gates; six producer-bearing continuation priorities','automatic_promotions':0}))
 install('theory329-search-questions.json',json_data({'schema':'Theory329FrozenQuestions-v1','baseline_commit':head,
  'origin':'authorized recorded successor, before new implementation; not blind literature discovery',
  'questions':[{'id':i,'question':q,'query':s} for i,q,s in QUESTIONS],'automatic_promotions':0}))
 print('PASS prospective baseline/questions',head,len(QUESTIONS))
def blind():
 paths=['theory329-blind-hodge-kahler.md','theory329-blind-hodge-kahler.json',
        'theory329-blind-lie-condensed.md','theory329-blind-lie-condensed.json','theory329-orthogonal-seed.md']
 assert all((ROOT/p).is_file() for p in paths)
 install('theory329-blind-halo.json',json_data({'schema':'Theory329BlindHalo-v1','baseline':BASELINE,
  'packets':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
  'clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
  'fresh_paired_role_count':2,'orthogonal_role_count':1,'standing_obligations':15,'blind_hard_discharges':0,
  'ordering':'baseline-only independent packets precede conditioned mathematics and corpus',
  'visibility':'Theory328 baseline; new scope and expected results hidden','automatic_promotions':0}))
 print('PASS combined blind freeze')
if __name__=='__main__':
 if sys.argv[1:]==['--baseline']:baseline()
 elif sys.argv[1:]==['--blind']:blind()
 else:raise SystemExit('--baseline or --blind')
