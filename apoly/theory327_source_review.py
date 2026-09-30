"""Main-owned declaration relevance triage; not automatic source promotion."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
RELEVANT={
 'Q1':{'P45251','RRWO-003','rwo-formal-h09'},
 'Q2':{'P45265','P45254'},
 'Q3':{'P45255','T242-RESIDUAL-03','T120-OPEN-FILTRATION-FLATNESS','T129-OPEN-07'},
 'Q4':{'RKRR-067','krr-frontier-witness-homotopy','t143-h-phase-Tate-comparison'},
 'Q5':{'t151-result-25','t150-result-18','P45237','T145-OPEN-05'},
 'Q6':{'RCDR-12','P377'},
 'Q7':{'t133-work-4244','dff-derived-completion','T230-RESIDUAL-CONTINUOUS-TOWER','RKRR-059','RPD-W2499'},
 'Q8':{'dcc-det-core','coord-t200-circle-limit','T200-ROUTE-CANDIDATE-03','T192-ROUTE-WORK-15669'},
 'Q9':{'tok-meta-h00103','ncd-p1093','T326-ROUTE-wave41','RTOK-0065'},
 'Q10':{'P5675','P5669','P5684','T195-NEGATIVE-03'}}
REASONS={
 'Q1':'Complete-moment antecedent and endpoint/filler distinction useful; new native segment producer still requires exact geometry.',
 'Q2':'The parent algebraic-lift debt is direct. Genus-seven intersections are different from this surface isogeny; names do not compare genera.',
 'Q3':'Forcing antecedent and open Gauss-Manin/horizontality obligations useful; no actual regularized membrane or bound retrieved.',
 'Q4':'Higher coherence/Tate antecedents useful; blowup Chow and elliptic Betti dimensions do not construct this relative bar comparison.',
 'Q5':'Actual-domain response antecedent and missing mixed derivative obligations useful; different Hessians are not identical operators.',
 'Q6':'Gap/inverse mechanism contacts only; a planar network or painted collar does not prove this internal gap or cubic correction.',
 'Q7':'Derived-limit and continuous-exchange obligations useful; finite truncations do not by themselves select the native inverse-limit object.',
 'Q8':'Deck/determinant and log-integrability antecedents useful; new noncyclic receiver still needs actual commuting differentials and tail control.',
 'Q9':'Actual parent boundary and stack inertia relevant; quadratic Cech nonsplitting is not nonsplitting of the weighted tangent bundle.',
 'Q10':'Green-response contracts are candidate mechanisms. Jones positive norm is a different tracial carrier; no circle/Kummer Green map follows.'}
def build():
 rows=[];pins={}
 for q in json.loads((ROOT/'theory327-source-probes.json').read_text())['questions']:
  for arm in ('metadata','reviewed_roles'):
   for c in q['result'][arm]['portfolio']:
    s=c['source'];assert file_sha(ROOT/s['path'])==s['sha256'];pins[s['path']]=s['sha256']
    rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':s,'visible_passage':c['text'],
     'verdict':'scoped antecedent, separator or open obligation' if c['id'] in RELEVANT[q['id']] else 'partial thematic or nonresponsive declaration',
     'reason':REASONS[q['id']],'underlying_proof_recertified':False,'native_record_binding':False,'automatic_promotions':0})
 assert len(rows)==60
 install('theory327-source-adjudication.json',json_data({'schema':'Theory327SourceAdjudication-v1','contacts':rows,
  'counts':dict(Counter(r['verdict'] for r in rows)),'source_pins':pins,
  'scope':'60 displayed declaration contacts reviewed for relevance; not60 independent historical mathematical proof audits',
  'additional_document_checks':['theory195-theta-curve-genus.md','theory197-theta-genus-seven.md','theory229-nonsplit_Cech-reconstruction.md','theory215-positive-energy-witness.md'],
  'automatic_promotions':0}))
 print('PASS60 source declaration contacts',Counter(r['verdict'] for r in rows))
if __name__=='__main__':build()
