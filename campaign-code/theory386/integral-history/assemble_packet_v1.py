from pathlib import Path
from datetime import datetime,timezone
from collections import defaultdict
import json,gzip,hashlib,ast
D=Path(__file__).resolve().parent;ROOT=D.parents[2];OLD=ROOT/'campaign-code/theory385/integral-history'
def load(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def dump(name,z):
 b=json.dumps(z,sort_keys=True,indent=2).encode();p=D/name;p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(p)
_pins={}
def pin(p):
 p=Path(p);key=(str(p),p.stat().st_mtime_ns)
 if key not in _pins:
  b=p.read_bytes();_pins[key]=dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return _pins[key]
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
a=load(ROOT/'campaign-code/theory386/continuity-prep/generated/assignment-integral-history-v1.json');inv=load(ROOT/a['inventory']['path']);ctx=load(ROOT/a['context_inventory']['path']);sourceinv=load(ROOT/a['literal_source_action_inventory']['path']);testdoc=ROOT/'campaign-code/theory385/root/successor-test-portfolio-v1.json';tests=[r for r in load(testdoc)['tests']if r.get('primary_lane')=='integral-history'];assert len(tests)==17
rootcov=ROOT/a['documents']['latest_complete_coverage']['path'];rc=load(rootcov)['rows'];bykey={(r['commitment_id'],r['facet_id']):(i,r)for i,r in enumerate(rc)}
parent={r['commitment_id']:r for r in a['full_primary_parent_records']};parentnotes=dict(x.split('|',1)for x in(D/'parent_applications_v1.txt').read_text().splitlines());assert set(parentnotes)==set(parent)
proof=pin(D/'primary-proofs-v1.md');search=pin(D/'prospective-search-v1.json');families={
'A':('Actual weighted Work2 wall and complete metric minima',['work2-metric-v1.json.gz','work2-adjacent-triangles-v1.json.gz'],3,1.5),
'B':('Complete integral weight11 kernel and Moore image',['weight11-integral-kernel-v1.json.gz','weight11-all-boundaries-v1.json.gz','weight11-image-certificate-v1.json.gz'],6,6),
'C':('Nonzero seventh operation with integral character-graded descent',['sevenary-sparse-v1.json.gz','sevenary-integral-descent-v1.json.gz','sevenary-independent-low-arity-v1.json'],3,0),
'D':('Full addressed signed power composition and Fox lift',['signed-composition-v1.json.gz'],2,2),
'E':('Order18 invariant minimizers remove old loss2',['larger-stabilizer-v1.json'],1.5,0),
'F':('Derived integral exterior segment distinguishes Tor maps',['exterior-derived-v1.json'],2,2),
'G':('Infinite initialized Bernoulli product law and coarse-law collision',['initialized-product-law-v1.json','additional-source-probes-v1.json'],2,2),
'H':('Three local simultaneous routes and actual ruled-S branch jet map',['physical-ruled-bridge-v1.json'],3,3),
'I':('Actual signed Q2 building-star coefficient module',['building-cone-v1.json'],2,2),
'J':('Nonproduct Heisenberg bundle retains history and integral orientation class',['group-source-adapters-v1.json'],2,0),
'K':('Full spacetime prism and weighted ALE/force identity',['physical-ruled-bridge-v1.json','additional-source-probes-v1.json'],1.5,1.5),
'L':('Twelve signed circuits with actual native low-degree maps',['group-source-adapters-v1.json'],1,1),
'M':('Six legal clique Tietze traces with retained augmentation obstruction',['group-source-adapters-v1.json'],1,1),
'N':('Changed affine cocycles distinguish freeness and integral period extension',['group-source-adapters-v1.json'],1,1),
'O':('Changed176-node pure log/power tag DAG with retained-history inverse',['changed-pure-log-tag-v1.json.gz'],2,2),
'P':('Degree9 reduced Artin-Schreier cover, genus3 and coefficient guard',['group-source-adapters-v1.json'],1,1),
'Q':('Corrected HSI exponent congruence and cubic macrochain obstruction',['hsi-macrochain-v1.json'],2,2),
'R':('Additional exact literal source receiver probes',['additional-source-probes-v1.json'],2,2)}
for sec,(title,files,total,protected)in families.items():
 for name in files:assert(D/name).exists(),name
notes={}
for line in(D/'facet_applications_v1.txt').read_text().splitlines():
 i,s,n=line.split('|',2);notes[int(i)]=(s,n)
assert set(notes)==set(range(260));oldf=load(OLD/'all260-facet-passes-v1.json.gz')['rows'];assert {r['facet_id']for r in oldf}==set(a['owned_facet_ids'])
fr=[]
for i,r in enumerate(oldf):
 sec,note=notes[i];fr.append(dict(facet_id=r['facet_id'],literal_prospective_request=r['literal_prospective_request'],literal_original_operand=r['original_operand'],original_operand=r['original_operand'],receiver_comparison_group=r['receiver_comparison_group'],shared_mathematical_family='t386-integral-'+sec,mathematical_family='t386-integral-'+sec,proof_section=sec,receiver_local_argument=note,new_construction=families[sec][0],residual=note,original_completion_preserved=True,full_facet_closed=False,automatic_promotions=0,evidence=[proof]+[pin(D/n)for n in families[sec][1]],post_producer_pass=True,independent_experiment_per_binding=False))
fp=dump('all260-facet-passes-v1.json.gz',dict(rows=fr,independent_math_families=len(families),automatic_promotions=0));fidx={r['facet_id']:i for i,r in enumerate(fr)}
oldb=load(OLD/'all753-binding-passes-v1.json.gz')['rows'];oldbk={(r['commitment_id'],r['facet_id']):r for r in oldb};br=[];contexts=set();byparent=defaultdict(list)
for ix in a['owned_incidence_indices']:
 x=inv['incidences'][ix];key=x['commitment_id'],x['facet_id'];o=oldbk[key];f=fr[fidx[key[1]]];j,current=bykey[key];contexts.update(x['context_indices']);pn=parentnotes.get(key[0])
 # Some cross-parent incidences belong to secondary parents; their literal question
 # and original root qualifications are retained and compared through their own operand.
 if pn is None:pn='This secondary-parent application retains its literal operand and all current root qualifications below; the cited local construction supplies only the named facet map, not its parent completion.'
 row=dict(inventory_index=ix,commitment_id=key[0],facet_id=key[1],original_binding_ref=ref(ROOT/a['inventory']['path'],f'/incidences/{ix}'),current385_receiver_ref=ref(rootcov,f'/rows/{j}'),all_context_indices=x['context_indices'],all_context_refs=[ctx['contexts'][k]for k in x['context_indices']],literal_current_request=o['literal_current_request'],literal_current_operand=o['literal_current_operand'],prior_root_residual=current['current_residual'],retained_root_qualifications=current['authoritative_application_qualification'],retained_review_refs=current['review_qualifications'],shared_mathematical_family=f['shared_mathematical_family'],facet_pass=dict(manifest=fp,json_pointer=f'/rows/{fidx[key[1]]}',full_record_preserved=True),new_fact=f['new_construction'],receiver_local_application=f['receiver_local_argument'],parent_application=pn,remaining_operand=dict(new_local_residual=f['residual'],literal_original=o['literal_current_operand'],current_root_residual=current['current_residual'],parent_guard=pn),post_producer_pass=True,independent_proof_per_binding=False,broader_parent_closed=False,automatic_promotions=0,evidence=f['evidence']);br.append(row);byparent[key[0]].append(len(br)-1)
assert len(br)==753 and len({(r['commitment_id'],r['facet_id'])for r in br})==753
bp=dump('all753-binding-passes-v1.json.gz',dict(rows=br,automatic_promotions=0,independent_experiments_inferred=False))
cr=[]
for i in sorted(contexts):
 c=ctx['contexts'][i];key=c['commitment_id'],c['facet_id'];matching=[k for k in byparent[key[0]]if br[k]['facet_id']==key[1]];assert matching
 cr.append(dict(context_index=i,literal_context=c,current_application_refs=[dict(manifest=bp,json_pointer=f'/rows/{j}',full_record_preserved=True)for j in matching],old_guard_preserved=True,rewritten_as_current_success=False,automatic_promotions=0))
cp=dump('all-context-passes-v1.json.gz',dict(rows=cr,automatic_promotions=0))
pr=[]
for r in a['full_primary_parent_records']:
 inds=byparent[r['commitment_id']];assert inds;pr.append(dict(**r,actual_parent_comparison=parentnotes[r['commitment_id']],binding_pass_indices=inds,binding_manifest=bp,actual_changed_families=sorted({br[i]['shared_mathematical_family']for i in inds}),whole_parent_closed=False,automatic_promotions=0,literal_completion_retained=True))
dump('all30-parent-passes-v1.json.gz',dict(rows=pr))
completed=[]
for ix in a['completed_local_input_indices']:
 r=inv['incidences'][ix];f=r['facet_id']
 if 'semilinear' in f:sec='D';use='Actual semilinear power map is necessary input for the new exact composition; preserve character change and changed puncture source.'
 elif 'pi1-map-obstruction' in f:sec='D';use='Completed unpunctured-source obstruction remains a type guard: new X3 cellular maps do not add the prohibited continuous unpunctured map.'
 elif 'minimum-invariant' in f:sec='E';use='Completed old minimum-choice fibre is compared with the new order18 family; the old input is not reclassified as a universal loss theorem.'
 elif 'Markov' in f:sec='G';use='Completed all-face Markov rigidity rejects converting the normalized initialized law into a universal positive period-preserving channel.'
 elif 'orbit-state' in f:sec='K';use='Completed orbit state retains its own seams; the new smooth local prism still needs a period-preserving face readout before state transport.'
 else:sec='G';use='Completed free radial reset is a distinct analytic carrier; initialized product-bit law and independent CIR extension do not identify it with original81.'
 completed.append(dict(inventory_index=ix,commitment_id=r['commitment_id'],facet_id=f,full_input_ref=ref(ROOT/a['inventory']['path'],f'/incidences/{ix}'),new_receiver_sections=[sec],use=use,status_changed=False,necessary_input_or_exact_guard_comparison=True))
dump('all19-completed-input-uses-v1.json.gz',dict(rows=completed))
# Exact source actions remain partial with their literal original next action.
sourcemap={8:'F',12:'I',13:'R',15:'H',16:'R',17:'G',18:'K',19:'A',20:'R',21:'P',22:'R',23:'C',24:'Q',25:'L',26:'M',27:'Q',30:'D',32:'B',33:'H',34:'R',43:'N',44:'O'}
oldsrc=load(OLD/'all22-source-action-probes-v1.json.gz')['rows'];reads={r['ordinal']:r for r in load(D/'source-exact-reads-v1.json.gz')};sr=[]
for r in oldsrc:
 ix=r['ordinal'];s=sourcemap[ix];extra='The actual source23 proposal substrate is the70 new raw/dispatcher calls, including malformed/Boolean/float/extra/range hostiles. These are grouped actions, not independent learned examples; root owns policy ranking and holdouts.'if ix==23 else ''
 sr.append(dict(ordinal=ix,commitment_id=r['commitment_id'],literal_action_ref=ref(ROOT/a['literal_source_action_inventory']['path'],f'/source_actions/{ix}'),literal_next_action=r['literal_next_action'],new_probe=families[s][0],receiver_proof_section=s,source_hypothesis_test=extra or 'Apply the exact source assumptions and receiver comparison in proof section'+s+'; the original literal action above remains authoritative and broader than this bounded changed probe.',exact_primary_spans=[{k:v for k,v in p.items()if k!='text'}for p in reads[ix]['spans']],evidence=[proof]+[pin(D/n)for n in families[s][1]],root_only_admission=True,source_theorem_imported=False,broader_action_closed=False,automatic_promotions=0))
assert sorted(x['ordinal']for x in sr)==sorted(a['owned_source_action_indices']);dump('all22-source-action-probes-v1.json.gz',dict(rows=sr))
# One candidate per primary test. Subsource probes remain explicit adjuncts, not quota records.
secs=['A','C','D','E','B','F','G','H','I','J','K','L','M','N','O','P','Q'];records=[];success=[];feedback=[]
for t,s in zip(tests,secs):
 record=dict(id='t386-'+t['id'],title=families[s][0],consumes_test=t['id'],authority='written-and-exact-computational-candidate; independent-root-review-pending',automatic_promotions=0,parent_ids=t['contextual_parent_ids'],existing_bindings=t['existing_bindings'],statement=families[s][0]+'; full derivation and exact bounds are in proof section'+s+'.',proof=proof,proof_section=s,evidence=[pin(D/n)for n in families[s][1]],actual_searches=search,remaining_operand=t['broader_nonclaim'],guards=t['exact_current_guard'],source_action_ordinals=t['source_action_ordinals'],native_ports=0,semantic_executable='separately-callable instances for C,D,F,G,O; all other exact constructors are bounded evidence programs or written proofs',root_adjudicated=False,full_parent_closed=False,full_facet_closed=False)
 records.append(record)
 f=[r for r in fr if r['proof_section']==s];nexts=sorted({r['residual']for r in f});success.append(dict(id='t387-after-'+t['id'],predecessor_test=t['id'],candidate_record=record['id'],current_bounded_result=families[s][0],literal_remaining_operand=t['broader_nonclaim'],all_related_receiver_residuals=nexts,existing_bindings=t['existing_bindings'],full_parents_remain_pending=True,source_action_ordinals=t['source_action_ordinals'],automatic_promotions=0))
 feedback.append(dict(question=t['experiment'],prospective_freeze=pin(D/'before-construction-question-freeze-v1.json'),actual_searches=search,proposal=t['root_adopted_experiment'],probe_evidence=record['evidence'],feedback=record['statement'],retained_scope=t['broader_nonclaim'],automatic_promotions=0))
dump('candidate-records-v1.json',records);dump('successor-tests-v1.json',dict(tests=success,full_view_conserved=True,new_whole_parent_closures=0));dump('question-proposal-probe-feedback-v1.json',dict(rows=feedback))
effort=dict(unit='Estimated relative substantive research/implementation effort units, not wall-clock accounting; one shared mathematical family counted once.',planned_substantive=20,planned_protected=10,actual_substantive=sum(v[2]for v in families.values()),actual_protected=sum(v[3]for v in families.values()),families=[dict(section=s,name=v[0],substantive=v[2],protected_paper_implementation=v[3])for s,v in families.items()],reading_admin_credit=0,failed_bounded_attempt_effort_included=True,native_composable=0,separately_callable=5,written_and_constructor_evidence_families=18)
effort['protected_fraction']=effort['actual_protected']/effort['actual_substantive'];assert effort['protected_fraction']>=.25;dump('effort-v1.json',effort)
receipt=dict(schema='Theory386IntegralCompleteCoverage-v1',all_assignments_equal=True,all_contexts_consumed=True,parents=len(pr),facets=len(fr),bindings=len(br),context_passes=len(cr),completed_binding_inputs=len(completed),literal_source_actions=len(sr),priority_tests=len(tests),shared_mathematical_families=len(families),literal_receiver_applications=len(fr),independent_experiments_not_binding_count=True,whole_parents_closed=0,automatic_promotions=0,substantive_effort=effort,recurrent_lanes=dict(blind_halo='Root-sealed source-free packet is pinned input; new actual signed coefficients and force/geometry guards condition the standing clients.',corpus='Fresh exact-source/atlas-adapter/orthogonal receiver roles,34 actual atlas/corpus searches,22 literal source actions plus actual ruled-jet and376 source spans.',trajectory='Five strict services supply70 checked/rejected action calls as grouped substrate; root owns policy ordering,holdouts and aggregate evaluation. No learning or promotion here.'),source_inputs_referenced_without_scope_cloning=True)
dump('coverage-receipt-v1.json',receipt)
# Pin all current-authority inputs rather than substituting predecessor draft prose.
dump('input-versions-v1.json',dict(assignment=pin(ROOT/'campaign-code/theory386/continuity-prep/generated/assignment-integral-history-v1.json'),current_documents=a['documents'],current_root_complete_coverage=pin(rootcov),actual_priority_tests=pin(testdoc),blind_seal=pin(ROOT/'campaign-code/theory386/blind/seal-v1.json'),root_CM_Witt=pin(ROOT/'campaign-code/theory386/root/prismatic/seal-v1.json'),previous_qualifications_remain_binding=True,analytic_qualifications_not_new_promotions=True,automatic_promotions=0))
print('assembled',receipt['parents'],receipt['facets'],receipt['bindings'],receipt['context_passes'],effort['actual_protected'],effort['actual_substantive'])
