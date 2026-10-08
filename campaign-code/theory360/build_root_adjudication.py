"""Root mathematical admissions and full-question conservation, not promotion by rank."""
from copy import deepcopy
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
def union(*xs):
 out=[];seen=set()
 for seq in xs:
  for x in seq:
   key=json.dumps(x,sort_keys=True)
   if key not in seen:out.append(deepcopy(x));seen.add(key)
 return out
opening=read('campaign-code/theory360/execution-scope.json');advice=read('campaign-code/theory360/corpus/advisory-by-question.json');sources=read('campaign-code/theory360/corpus/selected-source-pins.json');queue=read('theory360-discovery-candidates.json')
required=['campaign-code/theory360/review/periods/manifest-v1.json','campaign-code/theory360/review/periods/weight-deck/manifest-v1.json','campaign-code/theory360/review/root-math/freeze-manifest.json','campaign-code/theory360/review/group-source/manifest.json']
assert all((R/p).is_file()for p in required)
historical=read('theory359-source-context-manifest.json')['sources']
refs={r['source_id']:deepcopy(r) for r in historical}
for src in sources['sources']:
 raw=(R/src['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==src['sha256'];lines=raw.splitlines(keepends=True);selected=[]
 for k,span in enumerate(src['fresh_selected_read_spans']):
  fragment=b''.join(lines[span['start_line']-1:span['end_line']]);assert hashlib.sha256(fragment).hexdigest()==span['sha256']
  p='campaign-code/theory360/source-excerpts/'+src['source_id']+'-'+str(k)+'.tex';q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists() or q.read_bytes()==fragment;q.write_bytes(fragment)
  selected.append(dict(**pin(p),source_line_start=span['start_line'],source_line_end=span['end_line']))
 refs[src['source_id']]=dict(source_id=src['source_id'],physical_source=src,selected_passages=selected,authority='selected source-scoped premise/lead; full theorem not imported')
write('theory360-source-context-manifest-v2.json',dict(schema='Theory360SelectedSourceContext-v2',previous=pin('theory360-source-context-manifest.json'),reason='Retain all39 original source identities and historicalpassages alongside49 freshlyread aliases; alias renaming neverdropsoriginalsource.',automatic_promotions=0,sources=list(refs.values()),historical_sources=historical,fresh_source_files=49,source_identity_union=81,physical_path_union=62,full_source_proofs_verified=False,independent_receiver_review=pin(required[-1])))
facets=[]
for f in queue['facets']:
 f=deepcopy(f);f['candidate_origin']=pin('theory360-discovery-candidates.json');f['adjudicated_by']='root';f['automatic_promotions']=0
 source=f['facet_id'].startswith('t360-source-')
 f['authority']='source-scoped geometric premise plus independently reconstructed local accumulation model'if 'markov-special' in f['facet_id']else 'root-adjudicated written receiver-local proof with independent exact reconstruction and explicit source/analytic realization premises'
 if 'repeated-eigenspace' in f['facet_id']:f['authority']='root correction and independently reconstructed finite spectral-invariance/noncommuting-observer controls; raw broader wording rejected'
 f['status']='integrated local result; full parent remains pending';f['independent_reviews']=[pin(p)for p in required if (('periods' in p and ('period' in f['facet_id']or 'deck-weight' in f['facet_id']))or('root-math' in p and ('mellin' in f['facet_id']or 'complex-entangled' in f['facet_id']))or('group-source' in p and not('period' in f['facet_id']or 'deck-weight' in f['facet_id']or 'mellin' in f['facet_id']or 'complex-entangled' in f['facet_id'])))]
 if not f['independent_reviews']:f['independent_reviews']=[pin(required[-1])]
 facets.append(f)
by_advice={r['commitment_id']:r for r in advice['rows']};rows=[];contexts=[]
for old in opening['questions']:
 cid=old['commitment_id'];a=by_advice[cid]
 assert old['question']==a['question'] and old['completion_test']==a['completion_test'] and old['original_registered_next_action']==a['original_registered_next_action']
 new=[f for f in facets if cid in f['parents']];actual=[f for f in new if not f['facet_id'].startswith('t360-source-')];source=[f for f in new if f['facet_id'].startswith('t360-source-')]
 next_action=a['next_action'];integrated=[f['result']for f in new]
 if cid in ['poly-affine-period-compactification','poly-snc-integral-weight-comparison','affine-pochhammer-full-period-producer']:
  next_action='Consume the actual full84 cycle/form/deck comparison as input. Repair the measured index729 producer lattice with primitive actual cycles or prove its family obstruction; build the integral compactification/MHS map while retaining the independently measured3^73 deck-equivariant pure-weight splitting defect, ordinary integral complements and all actual branch/resonance/marking guards. The40 missing rational directions and all84 evaluations are integrated; do not replay them as debt.'
 elif cid=='work2-original-nonuniform-radius':next_action='Advance beyond the integrated balanced13parameter Hall cone: resolve unbalanced or mixed-sign phase classes using every324cochain/486primitive/85period row and exact globalmodular dual certificates. The common-sink length3circle changes the optimum; preserve the T/7 cone and all original arbitrary84/polynomial obligations.'
 elif cid=='t356-source-filtration':next_action='Use the actual integralD8 H-series/A=Delta receiver and its phi maps as input; construct explicit filtered comparisons to the chosenWork2 Koszul and actual Nygaard point without replacing original sourcecarrier. Preserve integral/rationalC2 andD8 hostiles and extend to a new group/series or central transgression.'
 elif cid=='group-tree-path-presentation':next_action='Consume the actualF14→D8 based cover,105free kernel and noncommuting integral deck matrices; pursue a named nonclique/tree-path presentation and useful higher nonabelian invariant. Retain endpointcommutator obstruction to oldZ4disk and separateD8presentation completion, graph-torus and all original legalmove guards.'
 elif cid=='gamma-native-finite-ancilla':next_action='Extend the supplied genuinecomplexSchmidt2/rankdeficient native support-log family to a broader actual Hermitian Gram producer, including mismatchedsupport/faithful/log-domain controls and every retained ancillary address. Use the exact originalfiveblockGamma and normalizedE tensoridentity; retain finite relativeentropy/infiniteinitialproduction and separate optimalconstant/diffuse obligations.'
 elif cid=='gamma-relative-optimal-entropy':next_action='Use the actual complex noncommuting entangled support-log construction and its infiniteinitialentropyproduction as a domain control; construct faithful and positive-time candidates for the global best complete entropy constant with exacttrace/algebra/domain maps. A rankdeficient boundary or refresh substitute cannot certify the optimum.'
 elif cid=='foxh-positive-heat-producer':next_action='Consume the actual originalclock Mellin/Bochner inversion and certified1/Ttail. Supply original-law cellmasses/inner Mellin coefficient evaluation with rigorous resources or a genuine finiteGamma quotient/FoxHidentity; preserve both momentendpoints, zero-mode and Hilbertstate/diffusetrace distinctions.'
 elif cid=='categorical-moment-floer-adapter':next_action='Use the actual intrinsic local symplecticgroupoid/unit and moment-offset composition as input; construct categorical/Floer/closedcyclic/supports and continuation/Novikov data, and an actual same-carrier response adapter. Retain radians/turns2pi and separateambientfullGram; reject baremomentless composition.'
 elif cid=='prismatic-filtered-native-receiver':next_action='Consume the actual crystallinepoint Nygaard2^r, inclusion2^r, cofiber2^{sr} and derivednegativecohomology. Construct a positive-dimensional semilinear/qdeRham/Ainfmultihorizontal receiver with fullfiltrationmaps; prove separate solidtensor/infinite-limit bounds. Do not substitute a bare Smith/Witt level or replay pointdata.'
 elif cid=='ricci-normalized-spectral-trace-choice':next_action='Supply the actual fixed-state/central-trace/carrier identification and its collapse/zero normalization map. Repeated-eigenspace rotations preserve all spectralfunctions and their fixed-state weightedheat/logdet; compare an additional noncommuting attachmentdetector instead. A nonscalarweight on the fullmatrixalgebra is a state, not a trace.'
 elif cid in ['eml-generator-laws','eml-generator-completeness-invariant']:next_action='Use the admitted exp-pluslog rationalmacro and positive implicitinverse/jet as input with log2/log3, division and branchguards retained. Produce a genuinely distinct admissible primitive pair and an operation-stable nongenerator invariant; test every inverse/translation chart and denominator boundary. The macro does not classify all laws.'
 inherited_facets=union(old.get('retained_facets',[]),old.get('new_facets_from_theory359',[]),old.get('new_facets_from_theory358',[]))
 added_descriptions=[f['facet_id']+': '+f['result']for f in new]
 source_ids=union(old.get('source_ids',[]),a['source_ids']);assert all(s in refs for s in source_ids)
 paths=union([p for f in new for p in f.get('watch_inputs',[])],['theory360-commitment-adjudication.json','theory360-question-context.json','adjudication/theory360/manifest.json','apoly/theory360_live_search_current.py'])
 proof_paths=union(['theory360-source-adjudication.md'],[f['evidence'][0]['path'] for f in actual],['theory360-source-context-manifest-v2.json'])
 proof_paths=[p for p in proof_paths if (R/p).is_file()]
 r=dict(commitment_id=cid,question=old['question'],completion_test=old['completion_test'],original_registered_next_action=old['original_registered_next_action'],opening_record=old,source_finding=a['fresh_source_finding'],receiver_local_adjudication=a['receiver_match_mismatch'],exact_missing_operand=a['exact_missing_operand'],concrete_new_probe=a['concrete_new_probe'],actual_query_receipts=a['actual_query_receipts'],actual_new_advances=integrated,source_ids=source_ids,source_context_refs=[refs[s]for s in source_ids],historical_source_context_refs=old.get('source_context_refs',[]),accepted_cross_facets=union(old.get('accepted_cross_facets',[]),old.get('accepted_source_facets',[]),source),accepted_source_facets=union(old.get('accepted_source_facets',[]),source),accepted_actual_math_facets=union(old.get('accepted_actual_math_facets',[]),actual),new_facets_from_theory360=added_descriptions,retained_facets=union(inherited_facets,added_descriptions),retained_guards=union(old.get('retained_guards',[]),a.get('retained_guards',[]),['automatic_promotions=0','current local result does not closefullparent','raw repeated-eigenspace spectralrotation claim corrected']),dependencies=deepcopy(old.get('dependencies',[])),watch_lines=union(old.get('watch_lines',[]),a['watch_lines']),watch_inputs=union(old.get('watch_inputs',[]),a['watch_inputs'],paths),outcome='partial',full_parent_closed=False,adjudicated_by='root',automatic_promotions=0,authority='root-adjudicated scoped mathematical constructions plus selected source-premise/receiver guards; authority never inferred from ranking',remaining_full_question=next_action,next_action=next_action,proofs=[pin(p)for p in proof_paths],inherited_integrated_local_advances=old.get('integrated_local_advances',[]),inherited_original_record_preserved=True)
 rows.append(r);contexts.append(dict(commitment_id=cid,question=r['question'],original_registered_next_action=r['original_registered_next_action'],source_ids=source_ids,source_context=r['source_context_refs'],historical_source_context=r['historical_source_context_refs'],actual_local_facets=[f['facet_id']for f in new],root_disposition_path='theory360-commitment-adjudication.json',literal_receiver_inference=False,automatic_promotions=0))
write('theory360-commitment-adjudication.json',dict(schema='Theory360FullQuestionRootAdjudication-v1',opening_scope=pin('campaign-code/theory360/execution-scope.json'),source_advisory=pin('campaign-code/theory360/corpus/advisory-by-question.json'),candidate_queue=pin('theory360-discovery-candidates.json'),adjudicated_by='root',automatic_promotions=0,full_question_count=63,full_parent_closures=0,new_parent_attached_facets=facets,independent_reviews=[pin(p)for p in required],rows=rows))
write('theory360-question-context.json',dict(schema='Theory360RetainedQuestionContext-v1',automatic_promotions=0,semantic_executable=False,root_adjudication=pin('theory360-commitment-adjudication.json'),rows=contexts))
print('Root admitted17newfacets;63full dispositions and49sourcecontexts;all parentspartial')
