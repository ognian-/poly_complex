"""Append-only all62 source-watch reassessment after changed native producers."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def pin(path):
    p=ROOT/path
    return {'path':path,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
old=json.loads((D/'advisory-by-question.json').read_text())
assert len(old['rows'])==62
phase={'original-poly-affine-cube-cover','t356-affine-native-chain','poly-affine-metric-distortion','poly-log-metric-cell-adapter','object-variety-law-adapter','compiler-general-higher-fillers'}
tori={'poly-affine-period-compactification','poly-snc-integral-weight-comparison','poly-work2-polynomial-extension','metric-attachment-response','work2-original-nonuniform-radius'}
force={'376-rdic-smooth-core','gamma-diffuse-torus-subordination','recorder-native-chain-forcing-observer','recorder-simultaneous-routing','376-fold-full-tail-history','t356-true-recorder','376-compiler-swept-prism','dispatch-recorder-native-compiler-adapter','376-poly-whole-box-map','376-object-retained-transition','376-eml-affine-jet'}
moment={'categorical-moment-floer-adapter','object-jacobian-metric-gamma-rdic','poly-affine-period-compactification','compiler-global-retained-choice','compiler-definable-algebraization'}
rows=[]
for row in old['rows']:
    cid=row['commitment_id'];watches=[]
    if cid in phase:watches.append({'producer':'actual deckmarked pointwisephase comparison and native integral singular zigzag','remaining':'implementation of pointwise inverse/cellular geometric coefficients and metric transport on named original receiver remain distinct'})
    if cid in tori:watches.append({'producer':'30 actual SNC tori; primitive marked rank24; actual24x30 periodmatrix; integral splitindex59049','remaining':'remaining60 actual lowerweight cycles/full84 periods and integralMHS extensions; broad parent stayspending'})
    if cid in force:watches.append({'producer':'new supplied finite lefttable with146branches730pulses; exactside6 meanzero force/energy; nonzero actual transport/localheat commutator','remaining':'universalTM, fullobserver, originalC4/native cellular adapter, Gamma/localheat distinction and originalRDIC response'})
    if cid in moment:watches.append({'producer':'actualboundary periodtorus is a momentLagrangian for a suppliedlocal logarithmicKähler chart; actual classicalaction graph','remaining':'ambientFermat form disagrees; globalKähler/Floer/brane/coefficients/support/response adapter notsupplied'})
    rows.append({'commitment_id':cid,'original_question':row['original_question'],
      'fresh_skim_receipt':row['prospective_query_receipt'],
      'required_actual_input_preserved':row['receiver_actual_input_required'],
      'exact_probe_preserved':row['receiver_probe_or_cheapest_falsifier'],
      'reviewed_card_ids':[r.get('mechanism_id') for r in row['retrieved_cards_for_guard_review']],
      'new_native_watch_reopenings':watches,
      'no_new_viable_source_guard_change_claimed':not bool(watches),
      'original_parent_closed_by_reader':False,'automatic_promotions':0})
leads=[
 {'existing_parents':['376-rdic-smooth-core','gamma-diffuse-torus-subordination','recorder-native-chain-forcing-observer'],
  'question':'Can actualtransport andlocalheat be combined onthecommon smoothcore withoutordering debt?',
  'result':'At the new actualscale center, periodic testfunction equal locallyto(X-6cx)^2 gives [W6 dotgrad,Delta6]f=17520log18!=0.',
  'proof':'[T,Delta]f=-(DeltaW) dotgradf -2 sum_(i,j)(partial_i W_j)(partial_ij f); gradf=0,HessXX=2,partial_XW_X=6Llog(1/18).',
  'evidence':'campaign-code/theory358/forcing/transport-heat-freeze.json',
  'bounded_action':'Retain transport/localheat ordering in actual energy/domain adapter; separately test Gamma functionalcalculus on the suppliedprofile.',
  'unchanged_boundary':'No computed Gamma-generator commutator, no originalRDIC responsecast, no unforced/fullobserver/universalTM claim.'},
 {'existing_parents':['categorical-moment-floer-adapter','object-jacobian-metric-gamma-rdic','poly-affine-period-compactification'],
  'question':'Can the actualnew periodtorus supply a Hamiltonian carrier for the moment-source correspondence?',
  'result':'On its actual puncturedpolydisc Xchart, the chosen logarithmicKähler form has momentmap log|q|; the boundarytorus is a momentLagrangian and its T3 action graph is classicallyLagrangian.',
  'evidence':'campaign-code/theory358/frontier-sources/local-moment-carrier-proof.md',
  'hostile':'For standardambient FermatKähler form, q1=eps,q2=eps exp(i*pi/6),q3=eps gives nonzero crosspair eps^6/|h|^4.',
  'bounded_action':'Supply this actuallocal actiongraph to existingFloer/response question, retaining chosenmetric, brane/grade/Novikov/support andglobalpatching guards.',
  'unchanged_boundary':'No globalambient form identification and no constructed categorical/Floer adapter.'},
 {'existing_parents':['poly-affine-period-compactification','poly-snc-integral-weight-comparison','hodge-kuga-satake-tensor','compiler-cm-primitive-field-extension'],
  'question':'Can boundaryFermat elliptic1-cycles give actualweight5 periods and a characteristiczero CM compiler input?',
  'result':'New30torus producer fixes thetopweight family; the remaining boundaryelliptic curves and their genus1/CM Fermat recipes are precise lowerweight watched inputs.',
  'authority':'unexecuted crosslineage lead from inherited SNC strata and selected Pham/Gamma mechanism',
  'bounded_action':'Construct one actualpuncture-repaired Fermat cubic elliptic1-cycle times two normalcircles; check nativecolumn and Gamma period before any CM tensor correspondence.',
  'unchanged_boundary':'No rank2 ellipticcycle adapter or rational CMsurface switch map supplied; F4Hermitian cycles remain a distinctcharacteristic.'},
 {'existing_parents':['retained-splitting-parallel-transfer','poly-snc-integral-weight-comparison','poly-work2-polynomial-extension'],
  'question':'Can newprimitive integralperiod lattices preserve wholechoice fibres rather than hide norm/eigen denominators?',
  'result':'Marked toruslattice saturatedindex1; fullnorm+differencesubchoice hasindex3^10=59049.',
  'evidence':'campaign-code/theory358/periods/integral-splitting-control.json',
  'bounded_action':'Transport markedwholechoice fibre through actualintegral comparison; test mod3 before accepting complementaryprojector/eigen descriptions.',
  'unchanged_boundary':'No integraldeck eigensplitting, no completeMHS filtration/extensions, no broadernormalization parent closure.'}
]
packet={'schema':'Theory358All62FreshSurpriseReassessment-v1','all_original_questions':62,
  'fresh_reassessment_kind':'manual all62 currentreceipt/card/receiver skim after actual changedphase/tori/force producers; no replayornewquery claimed',
  'new_source_promotions':0,'original_rows_preserved':True,'rows':rows,'cross_lineage_leads':leads,
  'input_pin':pin('campaign-code/theory358/frontier-sources/advisory-by-question.json'),
  'root_only_authoritative_integration':True,'automatic_promotions':0}
p=D/'all62-surprise-reassessment.json';p.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
paths=['campaign-code/theory358/frontier-sources/all62-surprise-reassessment.json',
  'campaign-code/theory358/frontier-sources/local-moment-carrier-proof.md',
  'campaign-code/theory358/frontier-sources/freeze_surprises.py',
  'campaign-code/theory358/forcing/transport-heat-freeze.json',
  'campaign-code/theory358/periods/periods-supplement-freeze.json',
  'campaign-code/theory358/periods/periods-freeze.json']
(D/'surprise-supplement-freeze.json').write_text(json.dumps({'schema':'Theory358SurpriseAppendOnlyFreeze-v1',
   'pins':[pin(x) for x in paths],'complete_original62_reassessed':True,
   'new_proved_local_results':2,'unexecuted_crosslineage_leads':1,
   'integral_choice_control_preserved':True,'automatic_promotions':0},indent=2,sort_keys=True)+'\n')
print('All62 skim, two bounded localresults, one elliptic/CM reopen and integralchoice control frozen')
