"""Root's declaration-level receiver relevance review of all frozen contacts."""
import json
from collections import Counter
from theory257_adjudication import ROOT, install, json_data, file_sha

RELEVANT={
 'Q1':['t151-work-6967','T135-OPEN-06','T261-RESIDUAL-normal-function-separator','T233-RESIDUAL-SUCCESSOR-02','P18283'],
 'Q2':['P45229'],
 'Q3':['P36','t148-work-6313','ctr-P728','t-AW-coalgebra','tA04'],
 'Q4':['t214-e-work-21665','t214-work-21665'],
 'Q5':['coord-t200-circle-limit','T200-ROUTE-CANDIDATE-03'],
 'Q6':['t145-work-5841','ctr-P706','t112-h-phase-infinite-analytic','P27161'],
 'Q7':['rh-op-RegistryFillerCokernel','P1053','P1441'],
 'Q8':['t146-work-5984','t245-cell-sketch','t218-cell-feedback'],
}
REASONS={
 'Q1':'Relevant regulator and normal-function debt; an effective-witness record address is not an actual remainder bound.',
 'Q2':'Only the named I2/I4 gate is same-family. B3, pair swaps, determinant orientations and C2 gluing cannot supply this elliptic geometry without a comparison.',
 'Q3':'AW, relative and Cech antecedents justify examining products, not a multiplicative structure or filtered map on the present pair.',
 'Q4':'The earlier circle trace receiver is retained as antecedent; interval covers, metric tokens and a finite pointed tube algebra do not construct the new etale metric.',
 'Q5':'Circle log determinant and its uniform-integrability separator are relevant prior mathematics. A circle spectral triple is a different operator; near-kernel terminology alone gives no estimate.',
 'Q6':'Heat and domain/response records are scoped antecedents. An isotropy-character coordinate is not an isolated-cluster certificate.',
 'Q7':'Native-filler criteria expose the missing-construction distinction; old fan-gluing proposals are not proofs for weight pairs or two elliptic fibres.',
 'Q8':'Typed sketches and actual feedback support the operating protocol; odd-trace or isotropy residuals do not compose without named objects.',
}
if __name__=='__main__':
    source=json.loads((ROOT/'theory325-source-probes.json').read_text()); rows=[]; pins={}
    for q in source['questions']:
        for arm in ('metadata','reviewed_roles'):
            for c in q['result'][arm]['portfolio']:
                p=c['source']['path']; pins.setdefault(p,file_sha(ROOT/p))
                assert pins[p]==c['source']['sha256']
                rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],
                  'source':c['source'],'visible_passage':c['text'],
                  'verdict':'scoped antecedent or obligation' if c['id'] in RELEVANT[q['id']] else 'partial thematic or nonresponsive contact',
                  'reason':REASONS[q['id']],'native_record_binding':False,
                  'underlying_proof_recertified':False,'automatic_promotions':0})
    assert len(rows)==48
    install('theory325-source-adjudication.json',json_data({'schema':'Theory325SourceAdjudication-v1',
      'contacts':rows,'counts':dict(Counter(r['verdict'] for r in rows)), 'source_pins':pins,
      'source_probe_pin':file_sha(ROOT/'theory325-source-probes.json'),
      'scope':'root inspected every declaration passage, not every historical proof',
      'first_origin':'manual and blind-independent mechanisms plus later source-conditioned constructions',
      'automatic_promotions':0}))
