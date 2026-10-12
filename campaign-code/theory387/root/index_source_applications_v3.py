"""Root admission of reviewed source applications into the current record index."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];B='campaign-code/theory387/root/';D='campaign-code/theory387/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
p=D+'review-publication/source-association-proposal-v1.json';proposal=read(p);assert len(proposal['records'])==49 and {a['inventory_ordinal'] for a in proposal['records']}==set(range(46))
admit=put(B+'source-application-admission-v1.json',dict(schema='RootSourceApplicationAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,advisory=pin(p),review_note=pin(D+'review-publication/source-association-review-v1.md'),decision='After comparing every literal application, receiver guard, remaining operand and the independently reconstructed source packets, admit these49 searchable associations for all46 actions. Their arithmetic and written source-adapter conclusions stay scoped. The three finite adjuncts and14 separate-receiver comparisons do not enlarge the main result or add a parent edge. Source IDs describe pinned read context, not automatic theorem imports or first-origin discoveries.',whole_source_actions_closed=0,main_record_statements_enlarged=False,new_parent_relations=0,additional_unit_clarification='Record20 normalized energy degrees1,2 use physical unit4pi/3, as the original exact brane evidence states.'))
s=read(B+'selected-records-input-v2.json');s['previous_selection']=pin(B+'selected-records-input-v2.json');s['source_application_admission']=admit
rows=s['records'];byid={r['id']:r for r in rows}
for r in rows:r['source_action_results']=[]
for a in proposal['records']:
 a=copy.deepcopy(a);r=byid[a['record_id']]
 if a['literal_parent'] not in r['parents']:assert a['application_kind']=='separate-receiver-comparison-only'
 a.update(root_adjudication_required=False,root_adjudicated=True,adjudicated_by='root',root_decision=admit,authority='Root-reviewed source-to-receiver application with its exact original and current guards; no source theorem automatically imported.',source_paper_role='Pinned read/context references. The reviewed_source_application and source_to_receiver_qualification define the actual use; co-listing sources supplies no mathematical transfer.')
 r['source_action_results'].append(a)
 r['evidence']+=a['evidence']+[admit,pin(p)]
for r in rows:
 if r.get('test_ordinal')==20:
  r['statement']='At ell=1/3 the two known disk classes have normalized energy degrees1,2 in physical unit4pi/3; lower Maurer-Cartan insertions remain necessary and spin changes cannot alter the relative sign.'
  r['guards'].append('Physical energies are4pi/3 and8pi/3. The source whole disk moduli and counts are not supplied by these two known classes.')
  r['evidence'].append(admit)
 if r['id'] in ['t387-work2-source-saddle-variance','t387-integral-chain-metric-cancellation']:
  saddle=r['id']=='t387-work2-source-saddle-variance'
  r['source_mechanism_applications']=[dict(source_papers=['2609.17252v1'] if saddle else ['2609.33329'],source_evidence=pin(B+'source-to-execution-freeze-v1.json'),application='Metric saddle transport with exact covector variance on the actual85-period receiver.' if saddle else 'Unit cellular cancellation with a Schur-complement metric; the nonfree section retains its actual chain defect.',root_adjudicated=True,automatic_promotions=0,source_theorem_automatically_imported=False,origin_guard='The original Work2 quotient was computed before the later source read. Source application and independent root extensions retain their recorded chronology.')]
 r['evidence']=list({x['path']:x for x in r['evidence']}.values())
selected=put(B+'selected-records-input-v3.json',s)
res=read(B+'root-residual-decisions-v2.json');res['previous_decisions']=pin(B+'root-residual-decisions-v2.json');res['selected']=selected;res['source_application_admission']=admit
for r in rows:
 x=res['residual_targets'][r['id']];x['completed_subtests']=[r['statement']];x['qualifications']=r['guards'];x['source_action_residuals']=[dict(inventory_ordinal=a['inventory_ordinal'],literal_parent=a['literal_parent'],application_kind=a['application_kind'],remaining_operand=a['remaining_operand'],whole_action_closed=False,new_parent_relation_inferred=False) for a in r['source_action_results']]
resref=put(B+'root-residual-decisions-v3.json',res)
h=read(B+'residual-handoff-v2.json');h['previous_handoff']=pin(B+'residual-handoff-v2.json');h['root_residual_decision']=resref
for x in h['rows']:
 r=byid[x['record_id']];x['completed_subtests']=[r['statement']];x['qualifications']=r['guards'];x['source_action_residuals']=res['residual_targets'][r['id']]['source_action_residuals']
put(B+'residual-handoff-v3.json',h)
l=read(B+'local-debt-lifecycle-v2.json');l['prior_current_lifecycle']=pin(B+'local-debt-lifecycle-v2.json');l['source_application_admission']=admit
for x in l['partial_completed_clauses']:
 if x.get('record_id') in byid:
  r=byid[x['record_id']];x['completed']=r['statement'];x['evidence']=r['evidence']
put(B+'local-debt-lifecycle-v3.json',l)
m=read(B+'reviewed-mathematics-freeze-v2.json');m.update(previous_reviewed_mathematics=pin(B+'reviewed-mathematics-freeze-v2.json'),selected=selected,source_application_admission=admit)
put(B+'reviewed-mathematics-freeze-v3.json',m)
put(B+'coverage-field-precedence-v2.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,previous_precedence=pin(B+'coverage-field-precedence-v1.json'),coverage=pin(B+'complete-receiver-coverage-v1.json'),current_selected=selected,current_residual_decisions=resref,source_application_admission=admit,rule='Preserve all original contexts and v1/v2 evidence; finalv3 statement, unit clarification and literal source applications are current. Full action residuals remain on their original parents, even when displayed as a separately scoped comparison. No binding closes and no parent edge is inferred.',new_whole_binding_closures=0))
print('SOURCE-INDEX-ADMITTED 49 associations,46 literal actions;63 same scoped IDs')
