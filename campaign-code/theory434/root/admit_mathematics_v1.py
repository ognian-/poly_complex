from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];B=R/'campaign-code/theory434';D=B/'root'
def load(p):return json.loads((R/p).read_text())
def pin(p):
 p=(R/p).resolve();b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,d):
 p=D/n;assert not p.exists();p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n');return pin(p)
def digest(d):return hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
d=load('campaign-code/theory434/publication-engineering/root-review-candidates-v2.json');d.update(schema='Theory434RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,authority_note='Manual receiver-local admission after derivation review, exact checks and bounded independent reconstruction. Family clustering is not independent experiment or novelty credit.')
reviews=[pin('campaign-code/theory434/review-geometry/review-addendum-v1.json'),pin('campaign-code/theory434/review-analysis-integral/advisory-review-v2.json'),pin('campaign-code/theory434/review-late-source/review-v1.md')]
for r in d['records']:
 r.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',authority_class='guarded-written-derivation-and-exact-computation' if r['record_kind']=='scoped-result' else 'candidate-with-bounded-exact-prerequisites')
 r['guards']=list(dict.fromkeys(r['guards']+r.get('original_advisory_guards',[])))
 if r['id'].startswith('t434-geometry-'):
  r['evidence'] += [pin('campaign-code/theory434/geometry/supplementary-derivations-v1.md')]
 if r['id']=='t434-geometry-conductor-resolution':
  r['parents'].append('hodge-kuga-satake-tensor');r['evidence'].append(pin('campaign-code/theory434/geometry/sameW-global-derivation-v1.md'));r['guards'].append('Derived self-intersection splitting is additive, not an assertion of strict algebra decomposition. Canonical one-dimensional summands have no canonical scalar basis; q1 zero does not assert q2 zero or joint Ext1 integration.')
 if r['id']=='t434-geometry-theta':
  r['evidence'] += [pin('campaign-code/theory434/geometry/probe_theta_charzero_fiber_v3.py'),pin('campaign-code/theory434/geometry/theta-charzero-fiber-run-v3.log')];r['guards'].append('The characteristic-zero computation ended at a bounded denominator inversion. The K64 pencil output is a separate prerequisite, not evidence of nine completed theta values.')
 if r['id']=='t434-geometry-cubic':r['guards'].append('Root reviewed the monic-basis and generator-lift argument; independent full symbolic replay exceeded its bounded review budget. No eight-parameter conclusion.')
 if r['id']=='t434-analytic-observer':r['evidence'] += [pin('campaign-code/theory434/root/observer-normalization-correction-v1.json'),pin('campaign-code/theory434/root/observer-corrected-positive-v1.json')];r['guards'].append('alpha denotes Gamma shape, clock time u=2alpha. The old observer numerical receipt is superseded for those labeled shapes; the positive kernel argument survives with the corrected Laplace normalization.')
 if r['id'] in ['t434-integral-marking','t434-integral-cup','t434-root-C49-pure-Hurwitz-lattice']:r['evidence'].append(pin('campaign-code/theory434/root/intersection-orientation-correction-v1.json'))
 if r['id'].startswith('t434-source-'):r['authority_class']='receiver-local-written-and-exact-with-source-scoped-theorem';r['evidence'].append(pin('campaign-code/theory434/review-late-source/review-v1.md'))
 if r['id']=='t434-root-pure-Hurwitz-useful-partial-trajectory':r['authority_class']='exact-bounded-software-evaluation';r['guards'].append('One orbit family, zero independent training samples. Negative out-of-lineage guards do not establish positive held-out generalization; no learned training or readiness gate.')
 if r['id'] in ['t434-geometry-cm19','t434-geometry-prym']:r['evidence'].append(pin('campaign-code/theory434/review-late-source/review-v1.md'));r['guards'].append('Finite-order arithmetic character is source-scoped over a number field defining M and its action. Full genus18 Jacobian is the actual balanced receiver; no higher cycle or return to original RM genus9 is proved.')
 seen={};
 for p in r['evidence']:
  q=pin(p['path']);assert q==p,(r['id'],p,q);seen[p['path']]=p
 r['evidence']=list(seen.values())
sel=put('selected-records-v1.json',d)
a=put('mathematical-adjudication-v1.json',dict(schema='Theory434RootMathematicalAdjudication-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,selected_records=sel,independent_reviews=reviews,decisions=[dict(record_id=r['id'],decision='ADMITTED-SCOPED-WITH-GUARDS'if r['record_kind']=='scoped-result'else'ADMITTED-PENDING-QUESTION',authority_class=r['authority_class'],derivation_or_computation=r['evidence'],retained_residual=r['remaining_operand'],full_parent_closed=False,native_ports=0,automatic_promotions=0)for r in d['records']],known_limits=['No general Hodge algebraicity, novelty priority, joint sixteen-direction integration, original98/24 marking, native Source composition or Lean kernel verification follows.','Three pending theta/conic/support views retain failed bounded computations; all broad parents remain open.','Companion consumer views share their named families and provide no independent sample credit.']))
cfg=load('theory433-search-current-v1.json');q=load(cfg['reviewed_frontier']['current_receiver_qualifications']['path']);q.update(schema='ReviewedRecordReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,previous_qualifications=cfg['reviewed_frontier']['current_receiver_qualifications'],root_mathematical_adjudication=a)
for r in d['records']:
 q['qualifications'].append(dict(record_id=r['id'],historical_record_sha256=digest(r),current_statement=r['statement'],current_guards=r['guards'],current_actual_receiver=r['actual_receiver'],current_remaining_operand=r['remaining_operand'],current_next_exact_test=r['next_exact_test'],evidence=r['evidence'],native_execution=False,automatic_promotions=0,adjudicated_by='root'))
put('receiver-qualifications-v1.json',q)
svc=load('campaign-code/theory434/publication-engineering/service-inputs-v1/candidate-service-contracts.json');svc.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,automatic_promotions=0)
put('new-service-contracts-v1.json',svc)
sq=load('campaign-code/theory434/publication-engineering/service-inputs-v1/candidate-service-receiver-qualifications.json');sq.update(adjudicated_by='root',root_adjudicated=True,root_adoption_required=False,authority='Exact inherited historical corrections preserved. All five new434 service receiver guards are explicit in their admitted contracts and exposed by the retained context429 dispatcher.',current_434_root_admission_required=False)
put('service-receiver-qualifications-v1.json',sq)
print('Admitted38 guarded written views and5 separately callable services; installed runtime review remains pending')
