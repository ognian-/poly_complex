"""Receiver-local continuity joins for the five root research tests.

Historical topic associations are retained; all current comparisons are new.
Propagation has no independent research or source-execution credit.
"""
from pathlib import Path
import ast,json,gzip,hashlib
D=Path(__file__).parent
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def put(p,x):
 body=json.dumps(x,indent=2)+'\n'
 if p.exists():assert p.read_text()==body,p
 else:p.write_text(body)
rp=D/'proposed-records-v1.json';rr=read(rp)['records'];records={r['ordinal']:r for r in rr};routes={r['ordinal']:ref(rp,f'/records/{i}')for i,r in enumerate(rr)}
tree=ast.parse(Path('campaign-code/theory413/root/marking/prepare_consumers_v1.py').read_text())
groups=[ast.literal_eval(n.value.args[0])for n in tree.body if isinstance(n,ast.Expr)and isinstance(n.value,ast.Call)and isinstance(n.value.func,ast.Name)and n.value.func.id=='group']
old=ast.parse(Path('campaign-code/theory417/root/marking/prepare_consumers_v1.py').read_text());extra={};source_groups={}
for n in old.body:
 if isinstance(n,ast.Assign)and isinstance(n.targets[0],ast.Name)and n.targets[0].id in ['extra','source_groups']:
  (extra if n.targets[0].id=='extra'else source_groups).update(ast.literal_eval(n.value))
 if isinstance(n,ast.Expr)and isinstance(n.value,ast.Call)and isinstance(n.value.func,ast.Attribute)and isinstance(n.value.func.value,ast.Name)and n.value.func.attr=='update'and n.value.func.value.id in ['extra','source_groups']:
  (extra if n.value.func.value.id=='extra'else source_groups).update(ast.literal_eval(n.value.args[0]))
P=[(r['producer_ordinal'],r['probe'],r['residual']) for r in read(D/'consumer-mechanism-comparisons-v1.json')['families']]
response={}
for group,p in zip(groups,P):
 for sid in group:assert sid not in response;response[sid]=p
response.update({k:P[v]for k,v in extra.items()})
newmap={'t417-full174-to-original312-Chow-witnesses':1,'t417-residual-period-conic-exact-domain':8,'t417-actual-two-I2-fibers':4,'t417-Q8-twisted-zero-transgression-H2':2,'t417-two-conic-NS144-cover-equations':7,
 'hodge-transfer-abelian-jacobian-kummer-picard-descent':0,'hodge-transfer-explicit-marked-octic-cycle':8,'hodge-transfer-other-hypersurface-nonci':8,'hodge-transfer-products-resolved-finite-maps':8,
 't418-NS144-Kummer-central-Picard-Prym':7,'t418-NS144-boundary-chart-geometric-Haar':7,'t418-NS144-explicit-tau-quotient-descent':5,
 't418-exact-octic-isogeny-to-original24':3,'t418-full-Q8-preimage-H2-to-geometric-comparison':2,'t418-geometric-cover-retained-mean-detail':7,
 't418-nonCI-octic-surface-marked-inverse':8,'t418-signed-octic-factor-cancellation':8}
response.update({k:P[v]for k,v in newmap.items()});source_groups.update({'DFV2112.14818v2':8,'CPS2104.05576v1':8,'2609.09509v2-stable-kernel-twist':3})
response.update({
 't419-integral-heisenberg-successor':P[2], 't419-integral-q8-successor':P[2],
 't419-root-full120-induced-coefficients':P[2], 't419-root-integral-gluing-Haar-isogeny':P[10],
 't419-root-ns-compact-haar-branch-detail':P[10], 't419-root-ns-compact-prym-marking':P[7],
 't419-root-ns-four-prym-tower':P[7], 't419-root-ns-negative-one-long-chart':P[6],
 't419-root-octic-equation-basis-marking':P[3], 't419-root-remaining-pencil-relative-field':P[4]})
response.update({'t420-integral-heisenberg-successor':P[2], 't420-integral-q8-successor':P[2], 't420-root-cartier-etale-kernel-representatives':P[5], 't420-root-marked-ns-radical-tower':P[7], 't420-root-octic-four-phase-inverse':P[3], 't420-root-retained-relative-pencil-factors':P[4]})
source_groups.update({'2609.17703v1-prym-polarization':0,'2401.04477v3':2,'2609.23871v1':14,
 'fonollosa-2609.33491-Kummer-valuation-marking':7})
response.update({'t421-integral-heisenberg-successor':P[2], 't421-integral-q8-successor':P[2], 't421-ns-order-three-quotients-six-odd-forms-and-period-comparison':P[7], 't421-q8-order-eight-orientation-beyond-C4-restrictions':P[2], 't421-root-marked-octic-recipe-family-integral-transfer':P[3], 't421-root-ns25-to-top24-period-comparison':P[7], 't421-root-retained-degree96-conic-producer':P[4]})
source_groups.update({'openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026':7,'milne-monic-modular-integrality':4})
O={
 'finite':(77,records[77]['statement'],records[77]['remaining_operand']),
 'boundary':(79,'Horizontalclosures of theactualmovingdegree896 surfaces are flat over theexplicitnormalizedsmoothcurve and retain specializedscheme multiplicities. Actualbasepunctures classify singularnativefibers versusparameterinfinity. This supplies smoothbranch cycletransport, not total/stricttransform Chow corrections onbadnativefibers.',records[79]['remaining_operand']),
 'period':(77,'The knownorigin orderedmatrix transports byflatrelativecycleclasses alongtheactualselectedbranch. Explicitdenominator2^19D andweighteddegree112maxcoords bound thisequationrecipe; neither gives theoriginal24integralPhammatrix or certifiedgeneralperiodprecision.',records[77]['remaining_operand']),
 'signed':(79,'The familyrecipe retains signedline/projectoractions and multiplicities under horizontalclosure. Clearedcoefficients give anintegralsignedcycle with anexplicitdegreebound; thisdoesnotdeclare theclearinginteger tobe theintegralsaturationindex or eraseChow/factorizationchoices.',records[79]['remaining_operand'])}



counts={}
for role,sub,ordinals in [('root-marking','marking',[83,88,89]),('root-octic','octic',[77,79])]:
 opening=D/'opening'/f'{role}-portfolio-v1.json';data=read(opening);rows=[]
 expected={x['discovery_id']for x in data['complete_current_discovery_consumers']}
 if role=='root-marking':assert set(response)==expected,(expected-set(response),set(response)-expected)
 # Historical octic classifications are explicit frozen associations, not a fresh keyword search.
 prev=read(f'campaign-code/theory421/root/{sub}/discovery-consumer-probes-v1.json')['rows']
 prevmap={(r['discovery_id'],r['consumer_test_ordinal']):r for r in prev}
 for q in data['complete_current_discovery_consumers']:
  n=q['consumer_test_ordinal'];sid=q['discovery_id']
  if role=='root-marking':producer,probe,debt=response[sid]
  else:
   oldrow=prevmap.get((sid,n))
   if sid in ['t403-integral-signed-cycle-ambient-Fold-rewrite','t403-retained-signed-cycle-constructor','t418-signed-octic-factor-cancellation']:kind='signed'
   elif sid in ['t403-integral-actual-compact-period-cup-square','t407-original134-compatible-family-transport','t413-blind-digital-atomicity-continuous-law-guard','t414-blind-connected-recorder-actual-receiver-transport','t415-cable-equivalent-star-metric-original-state-comparison','t418-exact-octic-isogeny-to-original24']:kind='period'
   elif oldrow and 'old local multiplicity-eight' in oldrow['new_receiver_local_probe']:kind='boundary'
   else:kind='finite'
   producer,probe,debt=O[kind]
  rows.append(dict(discovery_id=sid,consumer_test_ordinal=n,exact_original_consumer=q['complete_current_question'],current_actual_receiver_pass=routes[n],changed_producer=routes[producer],new_receiver_local_probe=probe,remaining_original_receiver_input=debt,full_original_discovery_closed=False,independent_execution_credit=0,automatic_promotions=0))
 (D/sub).mkdir(exist_ok=True);put(D/sub/'discovery-consumer-probes-v1.json',dict(schema='Theory422RootDiscoveryConsumers-v1',rows=rows,automatic_promotions=0))
 sp=data['complete_inputs']['source_consumer_probes']['path'];sources=[]
 for i,s in enumerate(read(sp)['rows']):
  n=s['consumer_test_ordinal']
  if n not in ordinals:continue
  if role=='root-marking':producer,probe,debt=P[source_groups[s['source_id']]]
  elif s['source_id']in['MS1908.03221v2','DFV2112.14818v2']:producer,probe,debt=O['finite'];probe+=' Currentboundsapplyonlytothisconstructedmarkedbranch; generalinversecriteriaremain.'
  elif s['source_id']=='CPS2104.05576v1':producer,probe,debt=O['signed'];probe+=' The annihilator-ideal guard is retained.'
  elif s['source_id'] in ['2609.09509v2-stable-kernel-twist','2609.30730v1-form-level-period-reduction']:producer,probe,debt=O['period']
  else:producer,probe,debt=O['boundary'];probe+=' Source-specific original hypotheses remain in the pinned consumer below.'
  sources.append(dict(consumer_test_ordinal=n,source_id=s['source_id'],exact_original_source_consumer=ref(sp,f'/rows/{i}'),current_actual_receiver_pass=routes[n],changed_producer=routes[producer],new_receiver_local_probe=probe,remaining_marked_source_receiver_input=debt,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
 (D/sub).mkdir(exist_ok=True);put(D/sub/'source-consumer-probes-v1.json',dict(schema='Theory422RootSourceConsumers-v1',rows=sources,automatic_promotions=0))
 bp=data['literal_binding_obligations']['exact_binding_manifest']['path'];bindings=read(bp)['rows'];watch=[]
 facet={'t403-discussion-geometric-cochain-comparison':83,'t404-discussion-k3-eight-section-conic-realization':88,'t404-discussion-k3-original-marking-finite-matrix':89,'t403-discussion-fold-signed-representatives':79,'t403-discussion-octic-v1-effective-cycles':77}
 for i in data['literal_binding_obligations']['mandatory_literal_binding_indices']:
  b=bindings[i];n=facet[b['facet_id']]
  watch.append(dict(**{k:b[k]for k in ['commitment_id','facet_id','binding_index','current_array_index','all_context_indices']},exact_literal_binding=ref(bp,f'/rows/{i}'),consumer_test_ordinal=n,current_producer_records=[routes[n]],new_receiver_local_probe=records[n]['statement'],remaining_original_receiver_input=records[n]['remaining_operand'],full_original_binding_closed=False,independent_execution_credit=0,automatic_promotions=0))
 discussions=[];dp=data['complete_inputs']['mandatory_discussion_consumer_results']['path']
 for i,q in enumerate(read(dp)['rows']):
  n=q['consumer_test_ordinal']
  if n in ordinals:discussions.append(dict(exact_inherited_discussion=ref(dp,f'/rows/{i}'),consumer_test_ordinal=n,current_actual_receiver_pass=routes[n],new_receiver_local_probe=records[n]['statement'],remaining_original_receiver_input=records[n]['remaining_operand'],persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
 (D/sub).mkdir(exist_ok=True);put(D/sub/'discussion-consumer-results-v1.json',dict(schema='Theory422RootDiscussionConsumers-v1',rows=discussions,automatic_promotions=0))
 c=dict(tests=len(ordinals),source_consumers=len(sources),discovery_consumers=len(rows),discovery_groups=len(expected),watched_producer_bindings=len(watch),discussion_consumers=len(discussions));counts[role]=c
 (D/sub).mkdir(exist_ok=True);put(D/sub/'consumer-handoff-v1.json',dict(schema='Theory422RootConsumerHandoff-v1',owned_literal_bindings=[],watched_producer_passes=watch,counts=c,opening_role=pin(opening),automatic_promotions=0,original_questions_preserved=True,qualification='Advisory receiver-local comparisons share mathematical families. Propagation has zero independent execution credit; all original predicates stay pending.'))
print(json.dumps(counts,indent=2))
