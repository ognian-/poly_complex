"""Serialize the root's individually reviewed scoped decisions and source associations."""
from pathlib import Path
from hashlib import sha256
import copy,json,re
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
rs=read(O+'selected-records-draft-v1.json')['records'];assert len(rs)==48
lane={'geometry':'geometry','integral-history':'integral','analytic':'analytic','root':'prismatic'}
review={k:{r['id']:r for r in read(D+'review-'+v+'/review-v1.json')['records']}for k,v in lane.items()}
services={11:['t386-geometry-marked-derived-ghost-v1'],15:['t386-sevenary-descent'],16:['t386-composition'],19:['t386-derived'],20:['t386-product-law'],28:['t386-tag-inverse'],44:['t386-cm-witt2'],45:['t386-cm-witt2'],46:['t386-cm11-signed-curve'],47:['t386-cm11-signed-curve']}
for i,name in enumerate(['gamma','angular','dirac','cir','contact','thorin','stein','history','sector','entropy','refinement','graph','normalization'],31):services[i]=['t386-'+name]
gp=D+'geometry/all12-literal-source-action-passes-v1.json';gs=read(gp)['rows']
grp=D+'review-geometry/source-review-v1.json';gr=read(grp)['actions']
ap=D+'analytic/actual-source-action-probes-v1.json';aa=read(ap)
ip=D+'review-integral/source-action-review-v1.json';ii=read(ip)['rows']
allactions=read(D+'continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions']
decisions={}
for i,r in enumerate(rs):
 q=review[r['integration_lane']][r['id']]
 authority=q['authority'].replace('; root-adjudication-pending','')
 quals=[q['qualification']]if isinstance(q['qualification'],str)else q['qualification']
 d=dict(decision='admit-scoped-with-guards',automatic_promotions=0,statement=q['reviewed_statement'],remaining_operand=q['retained_residual'],authority=authority,callable_services=services.get(i,[]),reviewed_current_guards=q['reviewed_current_guards'],guard_supersession='Current explicitly reviewed receiver guards supersede contradictory candidate wording only; the historical candidate guards and every original context remain preserved.',qualifications=quals,supplemental_evidence=[],source_action_results=[])
 if r['integration_lane']=='geometry':
  d.update(parents=q['parents'],watched_facets=q['watched_facets'])
  for j,s in enumerate(gs):
   # A nearby comparison is not a source theorem or an additional parent edge.
   if any(set(p['proof_sections'])&set(r['proof_sections'])for p in s['new_probe_families']):
    t=next(t for t in gr if t['inventory_ordinal']==s['inventory_ordinal'])
    d['source_action_results'].append(dict(inventory_ordinal=s['inventory_ordinal'],literal_parent=s['commitment_id'],application_kind='own-receiver-bounded-pass'if s['commitment_id']in q['parents']else'guarded-cross-receiver-comparison-only',primary=ref(gp,'/rows/'+str(j)),independent=ref(grp,'/actions/'+str(gr.index(t))),qualification=t['qualification'],remaining_operand=t['remaining_operand'],whole_action_closed=False,source_theorem_automatically_imported=False,automatic_promotions=0))
 elif r['integration_lane']=='analytic':
  sec=str(r['proof_section'])
  for j,s in enumerate(aa):
   if sec in re.findall(r'\d+',str(s['proof_sections'])):
    d['source_action_results'].append(dict(inventory_ordinal=s['inventory_ordinal'],literal_parent=s['commitment_id'],application_kind='bounded-receiver-pass-with-source-guards',primary=ref(ap,'/'+str(j)),new_receiver_probe=s['new_receiver_probe'],remaining_operand=s['exact_missing_producer'],whole_action_closed=False,source_theorem_automatically_imported=False,automatic_promotions=0))
 elif r['integration_lane']=='integral-history':
  for j,s in enumerate(ii):
   if r['proof_section']==s['receiver_proof_section']:
    d['source_action_results'].append(dict(inventory_ordinal=s['ordinal'],literal_parent=s['commitment_id'],application_kind='reviewed-source-receiver-pass',independent=ref(ip,'/rows/'+str(j)),qualification=s['mandatory_qualification'],remaining_operand=s['literal_next_action'],whole_action_closed=False,source_theorem_automatically_imported=False,automatic_promotions=0))
 else:d['source_action_results']=copy.deepcopy(r.get('source_action_results',[]))
 if i==7:d['qualifications'].append('Cuspidal special fibre has topological/Betti H1=0 and coherent h1(O)=1; these cohomologies are not identified.')
 if i==21:d['supplemental_evidence'].append(pin(D+'review-integral/chart-domain-correction-v1.md'))
 if i==37:
  d['remaining_operand']='Broader typed proposal choice and original source/core ports, physical product randomness and a global native adapter remain pending. The finite observations do not identify the law; the infinite damped-series theorem is separate. Public dependency admission and the current equal-checker symbolic evaluation are completed campaign inputs.'
 if i==43:
  d['supplemental_evidence'] += [pin(O+'local-normalization-completion-v1.json'),pin(O+'postchange-peer-applications-v1.json')]
  d['qualifications'].append('All eight exact370 finite-normalization bindings are now completed inputs. Broader residuals are carried on other original facets, not attached as new unfinished requirements to this completed existential test.')
 if i==47:
  d['statement'] += ' In the generated lattice of all retained two-term Bezout curve classes/functionals, Frobenius-invariant degrees form5Z and the degree-one torsor has augmentation obstruction H1(C5,I)=Z/5. Between two integral retractions,1+P-Q is an invertible correspondence carrying their kernel complements.'
  d['remaining_operand']='Construct producer span beyond the polarization line and the retained Bezout curve lattice; seek actual F3 descent beyond its5Z invariant-degree obstruction, with coefficient-correct higher-product contractions and all original H1/CM target maps retained.'
  d['qualifications'] += ['The C5 result concerns only the integral lattice generated by the retained cohomology classes/functionals, not all integral H8, Chow groups or descended cycles. SumZ_k=C is cohomological, not asserted in rational equivalence.','The five Lean-checked ring implications require P^2=P,Q^2=Q,PQ=Q,QP=P. Geometric realization, coefficient fields and TateH2 interpretation are written hypotheses, not kernel-checked algebraic geometry.']
  d['supplemental_evidence'] += [pin(D+'review-prismatic/surprise-proof-v1.md'),pin(D+'review-prismatic/surprise-feedback-v1.json'),pin(O+'retraction-transport/proof-v1.md'),pin(O+'retraction-transport/formal-receipt-v1.json'),pin('env-lean/EnvLean/Theory386RetainedRetractions.lean')]
 decisions[r['id']]=d
assert {k for k in decisions}=={r['id']for r in rs}
freeze(O+'scoped-math-admission-v1.json',dict(schema='Theory386RootScopedMathDecision-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,record_decisions=decisions,root_argument=pin(O+'mathematical-adjudication-v1.md'),integral_coverage_review=pin(D+'review-integral/coverage-family-qualifications-v1.json.gz'),source_action_reviews=[pin(D+p)for p in ['review-geometry/source-review-v1.json','review-integral/source-action-review-v1.json','review-analytic/source-action-review-v1.json']],postchange_peer_applications=pin(O+'postchange-peer-applications-v1.json'),local_completion=pin(O+'local-normalization-completion-v1.json'),all_broad_original_parents_pending=True,new_whole_local_binding_closures=8,source_relation_policy='Exact action parent and receiver comparison are retained separately. A nearby source adjunct does not create a source-theorem import or automatic parent relationship.'))
print(json.dumps(dict(status='ROOT-48-SCOPED-DECISIONS',local_closures=8)))
