from pathlib import Path
import json,gzip,hashlib,ast,datetime,subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def load(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return {'path':str(p.relative_to(R))if p.is_relative_to(R)else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def dump(n,a):(D/n).write_text(json.dumps(a,indent=2)+'\n')
# All review scripts, explicit data dependencies and source body inspections get pins.
paths=set()
for p in D.glob('*.py'):
 for node in ast.walk(ast.parse(p.read_text())):
  if isinstance(node,ast.Constant)and isinstance(node.value,str)and node.value.startswith(('campaign-code/','../poly-assist/')):
   q=R/node.value
   if q.is_file():paths.add(q)
for a in [('421','moment-full-homotopy-output-v1.json'),('422','moment-arity4-output-v2.json'),('423','moment-arity5-output-v1.json'),('424','moment-arity6-output-v2.json'),('425','moment-arity7-output-v1.json')]:paths.add(R/f'campaign-code/theory{a[0]}/geometry/{a[1]}')
source_rows=[]
scopes={
 '2609.19560v1':([496,531],'Source weak self-homotopy is K-linear on a field setting; integral kernel-section conclusion supplied by the receiver projector argument.'),
 '2610.01948':([228,284],'P1-P3 and complementary projectors inspected. Exterior/cup and metric conclusions follow from actual integral split lattice, on newly declared tori.'),
 '2609.22685v1':([115,149],'Bounded UCP fixed-subalgebra Stinespring theorem inspected; it does not prove unbounded cable domain assertions.'),
 '2610.01460':([185,233],'Amenable free-group action has different hypotheses. Literal P2 action has invariant fixed point; direct shell argument controls normality.'),
 '2401.04477v3':(None,'Inherited source convention only: bilinear intersection cocycle gives commutator2 pairing and diagonal minus pairing; no new body reconstruction credit.'),
 '2609.23527v1':([630,700],'Unsuspended degree2-n operations and (-1)^{i(j-1)} shuffle signs reconstructed separately for arity7.'),
 '2609.34830':([1863,1935],'Locally free tangent-foliation theorem requires a complete cover and surjectivity; puncture frame identities do not meet conductor hypothesis.'),
 '2609.34819':([412,490],'Displayed untwisted Cartier formula is Frobenius-semilinear for non-prime scalars; i^3=-i independently separates it from K-linearity.'),
 '2609.34822':([906,960],'Source DGCA cancellation requires generators degree>=2 and characteristic0 divisions. Only explicit graded Hom contraction mechanism is relevant.'),
 '2609.35071':([1,100],'Nondegenerate cochain degree-3 pairing is a real hypothesis; absent in current moment receiver.'),
 '2610.01829':([473,515],'Two connected components glued at separating sections required by product lemma. Smooth-point rigidification survives as a local mechanism; nonseparating product equivalence does not.'),
 '2609.32599':([[1749,1795],[1955,1990]],'Source constructs Chern maps through actual locally free bundles and homogeneous-space pullback. It does not prove that the new Picard bundle is nonsplit or give a general Chow obstruction.'),
 '2609.17513v2':([1410,1445],'N2 expressly includes linear first-syzygy generation in addition to quadrics; source boundary correctly respected.'),
 'math/0105031v2':([125,432],'Primary PDF section3 inspected via arxiv web. Odd p, squarefree odd-degree Q and rational point at infinity hold. Independently derive horizontal/vertical exact differential recurrences. No source theorem selecting AS3 comparison.'),
}
a=load(R/'campaign-code/theory425/integral-history/source-to-execution-v1.json')
for row in a['rows']:
 p=R/row['source_body']['path'];paths.add(p);span,conclusion=scopes[row['source_id']];source_rows.append({'id':row['source_id'],'body':pin(p),'review_span':span,'conclusion':conclusion,'independent_body_read':span is not None})
a=load(R/'campaign-code/theory425/geometry/source-application-ledger-v1.json')
for row in a['sources']:
 if 'path'in row:
  p=R/row['path'];paths.add(p);span,conclusion=scopes[row['source_id']];source_rows.append({'id':row['source_id'],'body':pin(p),'review_span':span,'conclusion':conclusion,'independent_body_read':True})
 else:source_rows.append({'id':row['source_id'],'url':row['url'],'review_date':'2026-10-16','body_pin':None,'conclusion':'Primary DLMF definition21.2.5 and quasi-periodicity inspected through web tool; symbolic exponent identities independently verified. Web body is not a frozen local source.','independent_body_read':True})
dump('source-inspection-v1.json',{'schema':'Theory425IndependentSourceInspection-v1','rows':source_rows,'mirror_read_only':True,'source_theorem_automatically_imported':False,'automatic_promotions':0})
dump('independent-dependency-pins-v1.json',{'schema':'Theory425IndependentReviewDependencies-v1','baseline_commit':load(D/'input-freeze-v1.json')['baseline_commit'],'files':[pin(p)for p in sorted(paths)],'earlier_script_transitive_dependencies':'Original Work2 constructor traverses pinned historical scripts in baseline commit; no fresh authority granted to replayed old calculations. Current top-level producer seals retained in input-freeze.','automatic_promotions':0})
rows=[]
for lane,name in [('integral-history','materialized-test-inputs-v1.json.gz'),('geometry','materialized-opening-tests-v1.json.gz')]:
 d=R/'campaign-code/theory425'/lane;tests=load(d/name)['tests'];records=load(d/'proposed-records-v1.json')['records'];role=load(R/f'campaign-code/theory425/root/opening/role-{lane}-v1.json');assert len(records)==len(tests) and sorted(r['ordinal']for r in records)==sorted(role['ordinal_list']);ti={t['ordinal']:t for t in tests}
 for r in records:
  t=ti[r['ordinal']];ref=r['full_current_test'];fp=Path(ref['manifest']['path']);fp=fp if fp.is_absolute()else R/fp;assert pin(fp)['sha256']==ref['manifest']['sha256'];index=int(ref['json_pointer'].split('/')[-1]);assert load(fp)['tests'][index]==t
  assert r['full_parent_closed']is False and r['full_original_predicate_closed']is False and not r['native_ports']and r['native_composable']is False and r['automatic_promotions']==0
  families=r['family_ids'];qual=[]
  if lane=='integral-history'and'work2'in families:qual.append('Use independently rebuilt all80 radius-independent energy lower bounds for current global secondary optimality; inherited gap positivity alone does not audit their lower-bound scope.')
  if lane=='integral-history'and'bogomolov'in families:qual.append('Current geometry analytic theta basis and normalized clock/shift pair supersede the broad missing-actual-Theta-basis clause; retain algebraic equations, arbitrary conductor translation, multiplication and original-marking debt.')
  if lane=='geometry'and'cm15'in families:qual.append('c2/GRR conclusion accepted; nonsplit descriptor needs a separate argument/reference or omission.')
  if any(f in families for f in ['heisenberg','inverse','geometric']):qual.append('C49 geometric identification conditional on independent root review; exact integral saturation arithmetic independently checked here.')
  peer=[f for f in families if f in (['physical','recorder','witt']if lane=='integral-history'else ['pd','octic'])]
  if peer:qual.append('Peer mathematics '+','.join(peer)+' conditioned on its named independent review; receiver separation inspected here without duplicate proof credit.')
  rows.append({'id':r['id'],'ordinal':r['ordinal'],'lane':lane,'families':families,'original_test':ref,'original_receiver':t['actual_receiver'],'completion_predicate':t['success_criteria'],'remaining_operand':r['remaining_operand'],'proposed_statement_sha256':hashlib.sha256(r['statement'].encode()).hexdigest(),'scope_recommendation':'Accept only named local mathematical families under this review depth; preserve complete original test and broader parent as pending.','qualifications':qual,'full_original_predicate_closed':False,'automatic_promotions':0})
dump('all58-scope-review-v1.json',{'schema':'Theory425Independent58ReceiverScopeReview-v1','counts':{'integral-history':32,'geometry':26},'rows':rows,'not_a_global_commitment_closure_audit':True,'automatic_promotions':0})
outputs=[pin(p)for p in D.glob('independent-*-output-v1.json')]
report={'schema':'Theory425IndependentIntegralGeometryAdvisory-v1','status':'PASS-SCOPED-MATHEMATICS-WITH-PUBLICATION-QUALIFICATIONS','scope':'32 integral-history and26 geometry proposed records; mathematical critical proofs reviewed by independent constructions, changed controls, source hypothesis inspection and receiver comparison. Not runtime/service registration, global commitment coverage, formal proof or publication authority.','input_freeze':pin(D/'input-freeze-v1.json'),'dependency_pins':pin(D/'independent-dependency-pins-v1.json'),'source_inspection':pin(D/'source-inspection-v1.json'),'scope_rows':pin(D/'all58-scope-review-v1.json'),'outputs':outputs,'blocking_mathematical_failures_found':[],'mathematical_review':pin(D/'mathematical-review-v1.md'),'required_integration_qualifications':[{'id':'work2-radius-independent-secondary-proof','records':['t425-integral-history-01'],'finding':'Producer propagates old all80_secondary_gaps rather than the corrected radius-independent lower-bound packet. Independent positivity does not itself establish inherited lower-bound validity.','recommendation':'Cite independent-work2-energy-output-v1.json: all80 unconstrained energy lower bounds were rebuilt directly and proved positive over the entire new interval. This supplies a clean radius-independent proof of the same conclusion.'},{'id':'theta-peer-precedence','records':['t425-integral-history-'+s for s in ['02','03','16','46','60']],'finding':'Integral sealed bogomolov remaining clause still asks for Actual Theta basis. Geometry sealed packet now produces actual analytic basis and chosen Heisenberg pair.','recommendation':'Root append explicit completed-operand qualification; retain missing algebraic section equations, arbitrary conductor translations, multiplication and marked descent. Do not rewrite sealed evidence.'},{'id':'cm15-nonsplit-proof-gap','records':['t425-geometry-'+s for s in ['17','68']],'finding':'Local freeness and rational cohomological GRR prove the displayed Chern formula but do not themselves establish nonsplitting. Source2609.32599 only supports constructing Chern classes from bundles.','recommendation':'Omit nonsplit as a proved descriptor or supply an explicit additional argument/reference (e.g. fully faithful Fourier-Mukai transform of the simple pushforward i_*L). The theta-squared c2 result is unaffected.'}],'review_limits':['Work2 all80 radius-independent competing-sector lower bounds are independently reconstructed directly; inherited H3=0 is a retained input for the new section proof.','Signed lower matrices were independently checked for chain identities, ranks and exact Smith factors; their PBW construction was inspected, not regenerated in a second PBW implementation.','High-precision target F,V checked at full saved congruence precision; actual reduction independently reconstructed at new precisions8/9 and universal tail argument checked. This is not a second full98/75 summation.','CM19 all8 polynomials reconstructed from saved raw count histograms; independent degree2 base counts for2 roots, not a second fullF37^4 enumeration.','Conic interval implications independently reconstructed; no exact common-zero or local-length claim.','C49 geometric coordinates conditioned on review-root; saturation/half-cycle/radical arithmetic independently reconstructed.','Peer analytic/root claims retain their own reviews; all58 receiver rows are not58 independent mathematical experiments.'],'root_adjudicated':False,'automatic_promotions':0,'native_ports':0,'formal_kernel_verification':False}
dump('advisory-review-v1.json',report)
start=datetime.datetime.fromisoformat(load(D/'input-freeze-v1.json')['created_at']);now=datetime.datetime.now(datetime.timezone.utc)
dump('effort-v1.json',{'schema':'Theory425IndependentReviewEffort-v1','classification':'Independent skeptical review, not new discovery campaign/source-implementation credit','started_from_input_freeze_utc':start.isoformat(),'prepared_utc':now.isoformat(),'elapsed_wall_seconds':(now-start).total_seconds(),'estimated_substantive_review_distribution':{'independent_exact_construction_and_hostile_controls':0.60,'source_hypothesis_and_written_proof_inspection':0.25,'receiver_scope_adjudication':0.15},'administrative_freeze_sealing_not_substantive':True,'primary_discovery_credit':0,'source_execution_credit':0,'automatic_promotions':0})
print('review assembled',len(rows),'scope rows',len(outputs),'independent output packets')
