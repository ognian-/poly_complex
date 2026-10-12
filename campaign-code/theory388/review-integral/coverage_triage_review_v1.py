"""Audit conserved obligations and distinguish exact producers from lexical triage."""
from pathlib import Path
from collections import Counter
import gzip,json,hashlib,re
D=Path(__file__).parent;I=D.parent/'integral-history'
def gz(p):return json.load(gzip.open(p,'rt'))
questions=gz(I/'all750-receiver-prospective-questions-v1.json.gz');packet=gz(I/'all750-receiver-local-passes-v1.json.gz');rows=packet['rows'];assert len(rows)==len(questions)==750
cache={};counters=Counter();audit=[]
typed={
'native-history-chain':{'tests':[53],'observed_guard':'Source path has six0-cells,five1-cells,C2=0; map27x11 is a chain map with full homotopy identity.','missing':'An actual native higher attaching cell, faithful history realization and/or full-tail decoder in the requested receiver.'},
'full-reciprocal-jet':{'tests':[7],'observed_guard':'J inverse covariance and full third jet are local at q!=0; determinant changes by q^4; period translation defect is nonconstant.','missing':'Same global carrier with marked period cocycle, full tensor and state map.'},
'fixed-force-seam':{'tests':[36],'observed_guard':'Only an independently fixed zero-force hostile is supplied; weighted divergence is nonzero. Pressure gradient has not been chosen.','missing':'Literal original prescribed force, pressure/core and global weighted metric domain.'},
'exterior-derived':{'tests':[5],'observed_guard':'Relations over Z have Smith(2,20), degree3Smith2; rational Q Schreyer result alone loses integer torsion.','missing':'Degree/coefficient-preserving original higher exterior map. Source data and target addressed differential must both be given.'},
'bar-fundamental':{'tests':[28],'observed_guard':'Actual10-term bar3cycle; A,B coordinate-loop assignment violates original commuting2-cell by centralC.','missing':'Commutator-compatible original attachment and marked observer; a changed positive metric if unipotent monodromy is retained.'},
'changed-signed-circuit':{'tests':[37,38],'observed_guard':'All seven triangle words telescope. Nonzero compact period on a filled triangle is incompatible with extension.','missing':'Full original circuit fibre and period-preserving attachment, with stabilizer choices retained.'},
'valued-frames':{'tests':[25],'observed_guard':'Explicit Q2 frames and subgroup indices; complex toric-building theorem has different field/object domain.','missing':'Actual next chamber orbit, valued global boundary map and coefficient homology; no Q2 theorem transfer from complex source.'},
'witt-perfect-exchange':{'tests':[26,27],'observed_guard':'Perfect Z/3 two-term exchange only; original comparison cone remains nonzero.','missing':'Typed Ainf specialization, solid analytic base change, actual geometric period map and Nygaard input.'},
'filtered-SL2-Tor':{'tests':[],'source_actions':[20,13],'observed_guard':'Corrected B(F3)=C6 with split unipotentC3 gives mod3Tor. Incoming differential survives at target through cokernel.','missing':'Original filtered SL2/Nygaard complex with all incoming/outgoing maps, coefficient actions and Frobenius.'},
'weight12-normalized':{'tests':[4,2],'observed_guard':'Finite(9,3) kernel38 has integral boundary right inverse; free polygraph is distinct from original cubical realization.','missing':'Original globular face map with both endpoints and a reusable all-weight rewrite/confluence construction.'},
'affine-period-cone':{'tests':[39,1,55],'observed_guard':'85->4 compact projection kills80 independent star directions; wall jump compact image0.','missing':'Same-open full boundary cone and all85/95 original markings and attachments.'},
'AS-geometric-trace':{'tests':[42],'observed_guard':'Geometric H1 norm toP1 vanishes; rank6 character lattice is only a candidate Tate marking.','missing':'Actual primitive Tate-cycle basis and distinct coefficient3/characteristic2 realization.'},
'partial-exp-log':{'tests':[40,44],'observed_guard':'Partial exp/log/localization records domains; retained inverse does not repair first native control mismatch.','missing':'Actual multi-instruction native compiler/time change and operation-complete pureS invariant or completeness proof.'},
'initialized-law':{'tests':[6],'observed_guard':'Five fine cylinders have event20/81, common coarse state and unequal delta next laws.','missing':'Original full noise/law port and physical routing kernel on same state/event, including all-tail requirements.'},
'verifier-policy':{'tests':[],'source_actions':[23],'observed_guard':'Exact proposal checks cannot mutate or promote atlas; generated companions are one family.','missing':'Root reviewed canonical trajectories and independent whole-lineage/temporal equal-budget evaluation.'}}
for q,r in zip(questions,rows):
 assert q['operative_incidence_index']==r['operative_incidence_index']
 for a,b in [('commitment_id','commitment_id'),('facet_id','facet_id'),('literal_question','literal_question'),('original_request','original_request'),('original_operand','original_operand'),('current_residual','latest_residual'),('current_residual_ref','latest_residual_ref'),('required_producer_commitment','missing_producer_commitment')]:assert q[a]==r[b]
 ref=r['latest_residual_ref'];p=Path(ref['manifest']['path'])
 if str(p)not in cache:
  raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==ref['manifest']['sha256'];cache[str(p)]=json.loads(raw)
 v=cache[str(p)]
 for k in ref['json_pointer'].strip('/').split('/'):v=v[int(k)]if isinstance(v,list)else v[k]
 assert v==r['latest_residual']
 text=(r['facet_id']+' '+str(r['original_request'])+' '+str(r['latest_residual'])).lower();pr=[]
 for probe in r['actual_probes']:
  false=(probe['constructor']=='exterior-derived'and probe['query_hits']==['tor']and not re.search(r'(?<![a-z])tor(?![a-z])',text))
  verdict='reject-relevance-claim-sole-substring-Tor'if false else'query-lead-only-no-receiver-instantiation'
  counters[verdict]+=1
  pr.append({'constructor':probe['constructor'],'relevance_adjudication':verdict,'exact_producer_checked_in_review':typed[probe['constructor']],'literal_original_receiver_satisfied':False,'partial_credit':False,'closure_credit':False})
 audit.append({'operative_incidence_index':r['operative_incidence_index'],'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],'original_request':r['original_request'],'original_operand':r['original_operand'],'latest_residual':r['latest_residual'],'latest_residual_ref':ref,'historical_qualifications_conserved_in':{'path':str(I/'all750-receiver-prospective-questions-v1.json.gz'),'json_pointer':'/'+str(r['operative_incidence_index'])+'/full_historical_qualifications'},'missing_producer_commitment':r['missing_producer_commitment'],'reopening':'Revisit when the exact missing producer in the original/current requirement is supplied, or another lineage changes its coefficient/domain/native-realization guard.','probe_reviews':pr,'completion_status':'pending','automatic_promotions':0})
out={'schema':'Theory388Independent750TriageReview-v1','automatic_promotions':0,'advisory_only':True,'rows':audit,'summary':{'rows':750,'commitments':len({r['commitment_id']for r in rows}),'probe_associations':sum(counters.values()),'verdict_counts':dict(counters),'distinct_preformatted_mathematical_descriptions':len({p['receiver_local_necessary_check']for r in rows for p in r['actual_probes']}),'distinct_operand_pointers':len({json.dumps(p['exact_new_operand'],sort_keys=True)for r in rows for p in r['actual_probes']}),'all_original_and_latest_questions_conserved':True,'broad_parent_closure':0,'substantive_receiver_execution_credit_for_generated_rows':0},'scope':'This is conservation and relevance review. Actual finite family mathematical checks are separately cited; 750 substring-generated rows are not750 executed receiver constructions. Root must supply campaign-wide substantive coverage adjudication.'}
(D/'coverage-triage-review-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=str).encode(),mtime=0));(D/'coverage-triage-summary-v1.json').write_text(json.dumps(out['summary'],indent=2)+'\n');print(json.dumps(out['summary']))
