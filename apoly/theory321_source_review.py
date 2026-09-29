"""Root relevance adjudication of the 60 frozen passages, not historical proof recertification."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
USEFUL={
  "Q1": [
    "t250-tech-section-factorized-cycle-producer-v1",
    "P45166",
    "P10561",
    "T180-ROUTE-WORK-12340",
    "t180-e-work-12340"
  ],
  "Q2": [
    "P5656",
    "t147-work-6215",
    "t151-work-6974",
    "P15471",
    "T180-ROUTE-WORK-12302",
    "t180-e-work-12302"
  ],
  "Q3": [
    "t320-coord-residue-threshold",
    "P45169"
  ],
  "Q4": [
    "T200-ROUTE-WORK-18053",
    "P22142",
    "P22143"
  ],
  "Q5": [
    "ctr-P728",
    "T229-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD",
    "T238-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD",
    "T224-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD"
  ],
  "Q6": [
    "P45164",
    "P45173",
    "P17770",
    "P16975",
    "T185-ROUTE-WORK-13609"
  ],
  "Q7": [
    "P45165",
    "RH-R10",
    "t180-e-work-12421",
    "T153-OPEN-ROUTE-05"
  ],
  "Q8": [
    "t318-coord-module-chain",
    "T318-ROUTE-rdic",
    "T217-RESIDUAL-08",
    "T223-RESIDUAL-BENCHMARK-3"
  ],
  "Q9": [
    "P44178",
    "P42538",
    "P6462",
    "P18267",
    "T189-ROUTE-WORK-14745",
    "t189-e-work-14745"
  ],
  "Q10": [
    "P45172",
    "P45153",
    "t129-work-3854",
    "P43655"
  ]
}
REASONS={
  "Q1": "Actual regular-section and conditional producer records remain useful; declaration addresses do not supply a new nondivisor bundle or cycle. A stated rejection is a guard, not a producer.",
  "Q2": "Excess/Tor and regular-intersection history motivate the missing t4 fibre; the saturation and normal-crossing proof must be constructed on the actual elliptic sections.",
  "Q3": "The exact prior residue threshold is relevant to actual trace images; discrete rank and cyclotomic fixed-ring trace are different receivers.",
  "Q4": "Hilbert-spectrum guards are relevant; AdjointGram and logarithmic vocabulary do not give self-adjoint transmission domains.",
  "Q5": "Relative-fold and standing filtered-period debts are relevant; another additive comparison cube does not supply the geometric deRham integration.",
  "Q6": "Actual320 relative homotopy and historical higher-homotopy equations expose the need to distinguish filtration loss from total complex-parameter filtration.",
  "Q7": "Actual ruler and pullback-metric/conditioning debts guide coordinate transport; no search record proves uniform inverse at the fold.",
  "Q8": "Actual tracial module and infinite-limit debts distinguish finite atomic augmentation from a diffuse limit; Stone-von-Neumann and annular sorts are not this collision algebra.",
  "Q9": "Higher-cycle and Kummer construction sorts reveal genuine alternative input types, not a higher-regulator value or a novel generic producer. Historical266 is checked separately.",
  "Q10": "Actual Chow/pointed-isogeny contracts are the immediate inputs. Smith-type presentation torsion remains a hostile guard against claims about ambient Chow saturation."
}
def build():
 source=json.loads((ROOT/'theory321-source-probes.json').read_text());rows=[];pins={}
 for q in source['questions']:
  for arm in ('metadata','reviewed_roles'):
   for c in q['result'][arm]['portfolio']:
    p=c['source']['path'];pins.setdefault(p,file_sha(ROOT/p));assert pins[p]==c['source']['sha256']
    rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':c['source'],'visible_passage':c['text'],
      'verdict':'scoped antecedent or obligation' if c['id'] in USEFUL[q['id']] else 'partial guard or nonresponsive contact; no construction',
      'reason':REASONS[q['id']],'native_record_binding':False,'proof_authority_recertified':False,'automatic_promotions':0})
 assert len(rows)==60
 install('theory321-source-adjudication.json',json_data({'schema':'Theory321SourceAdjudication-v1','contacts':rows,'source_pins':pins,
   'counts':dict(Counter(r['verdict'] for r in rows)),'source_probe_pin':file_sha(ROOT/'theory321-source-probes.json'),
   'scope':'root reviewed every returned declaration passage for receiver relevance, not all underlying historical proofs',
   'mathematical_first_origin':'manual and blind-independent proofs, source-conditioned construction; no source-retrieval first-origin theorem','automatic_promotions':0}))
 print('PASS 60 source contacts, no record-to-port bindings')
if __name__=='__main__':build()
