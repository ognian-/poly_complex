"""Root relevance adjudication of the 71 frozen passages, not historical proof recertification."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
USEFUL={
 'Q1':{'T193-RESIDUAL-07'},
 'Q2':{'t318-coord-module-cohomology','coord-t318-module-cohomology','P45131'},
 'Q3':{'P45136','T318-ROUTE-Work2','t318-Work2'},
 'Q4':{'t168-work9863','t169-work10017','t178-cell-polynomial-SDR'},
 'Q5':{'P45105','P17770'},
 'Q6':{'T202-NEG-10','P30441'},
 'Q7':{'T238-RESIDUAL-SUCCESSOR-13'},
 'Q8':{'va-p1189','P1330','coord-t202-trace-separation','P19106'},
 'Q9':{'P5411','P2295','T239-RESIDUAL-HODGE-GLOBALIZATION','P33670'},
 'Q10':{'ATLAS-T130-native-adjudication-0054','t126-work3594'},
 'Q11':{'t130-h-bridge-07','t125-h-bridge-perfect-semiregularity','T125-OPEN-10','ATLAS-T130-ruleschema-0038'},
 'Q12':set()}
REASONS={
 'Q1':'Trace/domain debt is relevant; old adjoint spectra and Milnor-Jacobian names do not supply a parallel connection. New varying-weight obstruction is proved directly.',
 'Q2':'Current weighted cohomology is the actual predecessor. Pipe dreams and semistable names provide neither flat weight nor its L2 domain.',
 'Q3':'The current supported geometry is a necessary input. E2 Thom spectra are a different receiver from divisor-supported Thom cochains.',
 'Q4':'C-infinity history and polynomial SDR expose antecedents but no supplied new suspended-shuffle map. The explicit p2 sign check is native mathematics.',
 'Q5':'Actual filtered-curvature comparison identifies the endpoint debt. Cartan/root energy is a different receiver; rational filtration words do not make a geometric map.',
 'Q6':'Positive trace versus arbitrary Gram and trace Gram declarations expose useful guard ideas. Repair-node ranks and Fermat coordinates are not the changed coefficient map.',
 'Q7':'Native octic labelled-basis residual remains relevant. Old Smith, Weyl or equal-dimensional Galois records do not construct a changed elliptic isogeny.',
 'Q8':'Addressed Cech overlaps and retained periods are mechanism-level antecedents. A finite field trace or isolated associator port is not a period-retaining cochain map.',
 'Q9':'Geometric-producer and irreducible-input debt remains explicit. DB-to-HC0 and Hodge/Chern grouping do not supply an actual bundle or cycle.',
 'Q10':'Rejected Atiyah-to-Kuranishi implication and actual direct-sum history motivate checking commutators. Harmonic target names alone do not give a Dolbeault receiver.',
 'Q11':'Atiyah and semiregularity contracts require a named perfect object and chain data. Labels and an unbound matrix rule do not construct the missing E11.',
 'Q12':'Global span and rationality debt remains; metric Hodge and matrix-factorization coordinates do not supply an arbitrary algebraic-cycle producer.'}

def build():
 source=json.loads((ROOT/'theory319-source-probes.json').read_text());rows=[];pins={}
 for q in source['questions']:
  for arm in ('metadata','reviewed_roles'):
   for c in q['result'][arm]['portfolio']:
    p=c['source']['path'];pins.setdefault(p,file_sha(ROOT/p));assert pins[p]==c['source']['sha256']
    rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':c['source'],'visible_passage':c['text'],
      'verdict':'scoped antecedent or obligation' if c['id'] in USEFUL[q['id']] else 'partial guard or nonresponsive contact; no construction',
      'reason':REASONS[q['id']],'native_record_binding':False,'proof_authority_recertified':False,'automatic_promotions':0})
 assert len(rows)==71
 install('theory319-source-adjudication.json',json_data({'schema':'Theory319SourceAdjudication-v1','contacts':rows,'source_pins':pins,
   'counts':dict(Counter(r['verdict'] for r in rows)),'source_probe_pin':file_sha(ROOT/'theory319-source-probes.json'),
   'scope':'root reviewed every returned declaration passage for receiver relevance, not all underlying historical proofs',
   'mathematical_first_origin':'manual and blind-independent proofs, source-conditioned construction; no source-retrieval first-origin theorem','automatic_promotions':0}))
 print('PASS 71 source contacts, no record-to-port bindings')
if __name__=='__main__':build()
