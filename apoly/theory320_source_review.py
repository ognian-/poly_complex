"""Root relevance adjudication of the 60 frozen passages, not historical proof recertification."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
USEFUL={
  "Q1": [
    "P45159",
    "T239-RESIDUAL-SUCCESSOR-14",
    "T180-ROUTE-WORK-12306"
  ],
  "Q2": [
    "T228-RESIDUAL-CLASSICAL-CHOW"
  ],
  "Q3": [
    "T221-RESIDUAL-BENCHMARK-2",
    "P16349"
  ],
  "Q4": [
    "T263-RESIDUAL-metric-fold",
    "P1330",
    "coord-t234-cube-response",
    "T124-WORK-3498"
  ],
  "Q5": [
    "P45153",
    "T319-ROUTE-Hodge",
    "t319-Hodge",
    "P43663"
  ],
  "Q6": [
    "P17770",
    "t187-filtered-curvature",
    "vc-h-p1165"
  ],
  "Q7": [
    "T318-ROUTE-ruler",
    "t318-ruler",
    "tx-mass-leading-response",
    "T132-WORK-4078"
  ],
  "Q8": [
    "P6201",
    "T163-RES-RESULT-023",
    "RRWO-020"
  ],
  "Q9": [
    "P45123",
    "t199-group-von-neumann-rank",
    "T223-RESIDUAL-BENCHMARK-3",
    "T217-RESIDUAL-08"
  ],
  "Q10": [
    "P2119",
    "P2122",
    "P2068",
    "T124-OPEN-16",
    "P10561",
    "T180-ROUTE-WORK-12340"
  ]
}
REASONS={
  "Q1": "Inherited conditional Chern producer and specialization obligations are relevant; the named new section equations are constructed manually, not supplied by a source address.",
  "Q2": "Same-object Chow production debt is relevant; primitive-valued or flat-face vocabulary does not imply analytic L2 obstruction to algebraic transport. New same-family separator proved directly.",
  "Q3": "Closed Hilbert domain debt and cone differential history are antecedents, not supplied boundary traces or a native transmission map.",
  "Q4": "Period folds, triple correction history and a corrected projection-rank control inform the guard; actual addressed maps and metrics must be rebuilt, not inferred from ranks.",
  "Q5": "The exact319 four-channel receiver is the direct predecessor. Historical projector debt motivates an actual Chow proof; no cohomological symmetry is automatically a Chow identity.",
  "Q6": "Filtered curvature and relative classes are mechanism-level contacts; old profile names do not supply relative geometric primitives. The new existence proof uses the named projective bundle.",
  "Q7": "Actual318 ruler and discriminant history are relevant; new delta changes constraints, not merely the Gram. All roots require actual reconstructed configurations.",
  "Q8": "Multiplicity fold declarations and normalized-measure loss are relevant guards. A seam multiplicity from another receiver is a control, not an adapter to this algebraic local ring.",
  "Q9": "Actual module cohomology and analytic trace/limit debts are relevant. Stone-von-Neumann and annular completion vocabulary do not identify Dolbeault and module cohomology.",
  "Q10": "All apparent cycle-production routes retain actual correspondence premises or explicitly reject higher-Chow production. No returned address supplies an unrestricted Hodge producer."
}

def build():
 source=json.loads((ROOT/'theory320-source-probes.json').read_text());rows=[];pins={}
 for q in source['questions']:
  for arm in ('metadata','reviewed_roles'):
   for c in q['result'][arm]['portfolio']:
    p=c['source']['path'];pins.setdefault(p,file_sha(ROOT/p));assert pins[p]==c['source']['sha256']
    rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':c['source'],'visible_passage':c['text'],
      'verdict':'scoped antecedent or obligation' if c['id'] in USEFUL[q['id']] else 'partial guard or nonresponsive contact; no construction',
      'reason':REASONS[q['id']],'native_record_binding':False,'proof_authority_recertified':False,'automatic_promotions':0})
 assert len(rows)==60
 install('theory320-source-adjudication.json',json_data({'schema':'Theory320SourceAdjudication-v1','contacts':rows,'source_pins':pins,
   'counts':dict(Counter(r['verdict'] for r in rows)),'source_probe_pin':file_sha(ROOT/'theory320-source-probes.json'),
   'scope':'root reviewed every returned declaration passage for receiver relevance, not all underlying historical proofs',
   'mathematical_first_origin':'manual and blind-independent proofs, source-conditioned construction; no source-retrieval first-origin theorem','automatic_promotions':0}))
 print('PASS 60 source contacts, no record-to-port bindings')
if __name__=='__main__':build()
