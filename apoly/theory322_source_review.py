"""Root relevance adjudication of the 48 frozen passages, not historical proof recertification."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
USEFUL={
 'Q1':['P45190','T159-OPEN-10','T226-RESIDUAL-BENCHMARK-HODGE-GLOBAL-CYCLE-SPAN','T232-RESIDUAL-BENCHMARK-HODGE-GLOBAL-CYCLE-SPAN','T146-OPEN-01'],
 'Q2':['ctr-P728','t148-work-6313','ctr-h033','T229-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD','T238-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD','T224-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD'],
 'Q3':['P14914','T178-ROUTE-WORK-11813','t178-e-work-11813'],
 'Q4':['t321-coord-harmonic-gap','T191-ROUTE-WORK-15433'],
 'Q5':['t150-work-6863','t151-work-7009','t178-work-11933','t178-e-work-11933','P14664','t177-e-work-11594'],
 'Q6':['t132-work-4140','P44742','t213-client-spectral','t214-e-work-21665','t214-work-21665'],
 'Q7':['P2378','P44178','t137-work-4691','T124-OPEN-06','T239-RESIDUAL-HIGHER-CHOW-REGULATOR','T181-RESIDUAL-19'],
 'Q8':['t150-work-6863','t151-work-7009','t165-open-03-derivednearbycycles','T165-RES-RESULT-008','T163-RES-RESULT-023','T165-OPEN-003-DerivedNearbyCycles']
}
REASONS={
 'Q1':'Producer and global-span debts remain visible; an actual changed geometric receiver is required, not the requested sort or a Kummer repetition.',
 'Q2':'Relative de Rham and Cech models are relevant antecedents; gauge boundary data and same-object filtrations must be constructed.',
 'Q3':'Adjoint-boundary history is a partial lead; adjoint Gram vocabulary does not supply singular closed operator domains.',
 'Q4':'The actual equal-interval harmonic gap is the correct control; unequal-stiffness and metric-gap words describe different receivers.',
 'Q5':'Regular representations are historical inputs; the new finite-flat specialization and metric/trace square must be proved on the actual algebra.',
 'Q6':'Heat/Mellin and circle measure history supplies comparison guards; a planar-transfer question is not a determinant continuity result.',
 'Q7':'Old higher-normal-function and decomposability debts motivate an actual nodal/exceptional higher cycle; requested sorts are not source-certified regulators.',
 'Q8':'Nearby functor remains missing globally; a named regular representation can compare multiplicity only with explicit basis, trace and measure.'
}
def build():
 source=json.loads((ROOT/'theory322-source-probes.json').read_text());rows=[];pins={}
 for q in source['questions']:
  for arm in ('metadata','reviewed_roles'):
   for c in q['result'][arm]['portfolio']:
    p=c['source']['path'];pins.setdefault(p,file_sha(ROOT/p));assert pins[p]==c['source']['sha256']
    rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':c['source'],'visible_passage':c['text'],
      'verdict':'scoped antecedent or obligation' if c['id'] in USEFUL[q['id']] else 'partial guard or nonresponsive contact; no construction',
      'reason':REASONS[q['id']],'native_record_binding':False,'proof_authority_recertified':False,'automatic_promotions':0})
 assert len(rows)==48
 install('theory322-source-adjudication.json',json_data({'schema':'Theory322SourceAdjudication-v1','contacts':rows,'source_pins':pins,
   'counts':dict(Counter(r['verdict'] for r in rows)),'source_probe_pin':file_sha(ROOT/'theory322-source-probes.json'),
   'scope':'root reviewed every returned declaration passage for receiver relevance, not all underlying historical proofs',
   'mathematical_first_origin':'manual and blind-independent proofs, source-conditioned construction; no source-retrieval first-origin theorem','automatic_promotions':0}))
 print('PASS 48 source contacts, no record-to-port bindings')
if __name__=='__main__':build()

