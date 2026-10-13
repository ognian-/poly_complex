"""Explicit new producer probes on existing discovery IDs, avoiding duplicate groups."""
from copy import deepcopy
from common_v1 import *
r=read(OUT/'final-inputs-proposal-v2.json')
QUESTIONS={
 't398-root-work2-strict-capacitance-obstruction':{
 1:'Transport the exact next all243-sector chamber minimizer through the cable current decomposition with the four ambient flux periods; recompute the flux-dependent graph-period shift under all84 constraints and85 observables.',
 52:'Compare the completed static cable energy/flux-shifted periods with the actual ordered Work2 metric and supplied geometric core map; compute scalar cable frequency mass separately from the240 static circulation directions.',
 55:'Evaluate cable length mass and frequency corrections at the exact new13-minus wall while retaining the original boxes, four ambient flux periods and all85 period-mark corrections.',
 56:'Compose the explicit six-label nine-state memory with a state/metric map from the cable or native seven-edge receiver; retain coarse Gram, both extra wraps, initialized hidden term and the flux-shifted period conditions.',
 61:'Construct an actual controlled thickening or declared changed nonlocal domain preserving all85 observables and84 constrained energies; compare its flux-shifted periods and scalar edge-propagation mass with the original closed core, keeping240 static circulations separate.'},
 't398-retained-projection-memory-crossline':{
 10:'Compose the actual finite2/2/3-memory realizations only through a supplied original H/angular coefficient-state map and ordered adjoint core, retaining each coarse Gram and initial hidden RHS.',
 52:'Compare an initialized nested Work2 memory realization to the original marked metric/chart through an actual domain map, separating finite vertex Schur memory from cable edge-propagation mass.',
 56:'Relate the distinct six-label minimal9-state realization to nested smallpartition2/2/3 realizations with explicit inter-partition state maps and Gram; retain extra wraps and the native clock obstruction.',
 60:'Build an integral chain/cup observer for the actual initialized nested memory construction; test K/L and the averaging lattice, treating indices4/3/8 as bounds for the stated orthogonal splitting only.',
 61:'Compare initialized finitevertex transfer kernels with the scalar cable frequency expansion under all85 observables and flux-shifted graph periods; retain240 static circulations as a separate current-energy input until a dynamic map is constructed.',
 63:'Transport the full initialized native Fold history and force/clock through nested observations, checking that exact finite LTI memory or zero-memory lumpability does not discard microscopic path entropy.',
 75:'Compose the exact minimal LTI2/2/3 systems across two declared nested original partitions; keep both initial-detail source terms, positive Grams and integral lattice maps, then compare the distinct six-label9 system without identifying LTI minimality with whole-history or nonlinear minimality.'}}
D=read('campaign-code/theory399/continuity-opening/discovery-consumers-v1.json')
existing={(x['discovery_id'],x['consumer_test_ordinal'])for x in D['consumer_pairs']}
add=[]
for did,byconsumer in QUESTIONS.items():
 for n,q in byconsumer.items():
  assert (did,n)in existing
  add.append(dict(discovery_id=did,consumer_test_ordinal=n,next_exact_question=q,current_root_record=dict(manifest=r['root_selected'],json_pointer='/records/'+str(n-1),full_record_preserved=True),new_discovery_id_added=False,completed_local_operands_are_inputs=True,automatic_promotions=0))
r['inherited_discovery_consumer_question_addenda']=add
r['source_specific_review']=pin(OUT/'source-audit/source-review-v4.json')
r['independent_root_comparison_review']=pin(OUT/'source-audit/discovery-comparison-review-v1.json')
for kind,draft,canonical in [('source','draft-root/cantor-source-results-v1.json','root/cantor-source-results-v1.json'),('discovery','draft-root/cantor-discovery-consumer-results-v5.json','root/cantor-discovery-consumer-results-v1.json')]:
 p=pin(OUT/draft);expected=deepcopy(p);expected['path']='campaign-code/theory399/'+canonical
 r['expected_root_'+kind+'_packet']=expected
 r['reviewed_'+kind+'_draft']=p
r['root_source_discovery_inputs_status']='Final reviewed bytes proposed for exact canonical adoption; final preflight requires canonical files and these digests.'
q=save('final-inputs-proposal-v3.json',r)
print(q)
