import json,hashlib,gzip,collections
from pathlib import Path
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
s='campaign-code/theory388/root/selected-records-input-v2.json'; lp='campaign-code/theory388/root/local-debt-lifecycle-v1.json';records=read(s)['records'];life=read(lp);old=read(life['prior_current_lifecycle']['path'])
assert life['completed_bindings']==old['completed_bindings']and len(life['completed_bindings'])==94
assert life['new_exact_local_discharges']==0
assert len(records)==62 and all(r['remaining_operand']and not r['full_parent_closed']and r['original_completion_tests_pending']for r in records)
rows=[]
for r in records:
 rows.append(dict(record_id=r['id'],test_ordinals=r['test_ordinals'],remaining_operand=r['remaining_operand'],parents=r['parents'],existing_binding_pairs=[[b['commitment_id'],b['facet_id']]for b in r['existing_bindings']],whole_binding_closure_recommended=False,reason='The exact new clause supplies only its declared producer, obstruction or sub-input. The explicit remaining operand and original registered completion tests survive. Existing-pair intersections are comparison contexts, not completion certificates.'))
critical=[
{'family':'Work2 metric wall and Cayley–Menger','evidence':'Eight bounded rational triangles and all85 marked rows; compact attachment jump vanishes.','still_missing':'Arbitrary84-profile/original85–95/global attachment comparison.'},
{'family':'Optimal chain section and fold','evidence':'Actual third cube stage gives strict local-versus-global optimum gap; five native transitions give an11-generator map.','still_missing':'Faithful history/higher-cell/original recorder comparison; no Loewner or functorial local-optimum composition claim.'},
{'family':'CM11 metric/cycle compiler','evidence':'Actual norm-divisor order enlarged by243 and fixed index3; connecting cocycle exact order5; fixed-to-coinvariant Smith5^5.','still_missing':'Outside generated curve functional, integral descended geometric/Chow correspondence and full NS saturation.'},
{'family':'K3 source route','evidence':'Actual external cotangent object passes numerical Ext2 bound176897≤523779 and annihilates T.','still_missing':'The prescribed algebraic primitive Mukai p, markings and rational H1 comparison; zero T is not a supplied source p.'},
{'family':'Correlated Gamma/RDIC','evidence':'Full3x3 symbol/drift and local symmetrizing density checked with same chart.','still_missing':'Conservative reflecting domain/invariant law, original nonlocalPsi and history force adapters,68 entropy/97 RDIC literal transfers.'},
{'family':'Heisenberg geometry and heat','evidence':'Actual compact metric/Ricci flow and written finite-cover rescaled heat identity.','still_missing':'Original Work2 map, exact bar-to-deRham orientation comparison and full originalPsi bridge; finite-cover identity is not an extra callable.'},
{'family':'All other scoped clauses','evidence':'Independent review packets and pinned per-record remaining operands retained.','still_missing':'Their exact inherited marked-domain/coefficient/chain/cycle/full-source targets, not inferred from sibling cases.'}]
report={'schema':'Theory388IndependentLocalBindingClosureReview-v1','automatic_promotions':0,'root_adjudicated':False,'recommendation':'PRESERVE-EXACT-COMPLETED-PREFIX','basis':'Independent parsed comparison of94 whole-binding entries and62 nonempty explicit residuals, plus receiver-specific review above. No full registered completion certificate was supplied by the bounded clauses. This is not inferred merely from a missing registry certificate field.','reviewed_selected':pin(s),'reviewed_lifecycle':pin(lp),'previous_lifecycle':life['prior_current_lifecycle'],'old_completed_inputs':94,'total_completed_inputs':94,'completed_prefix_exactly_preserved':True,'new_whole_binding_closures':0,'broad_parent_closures':0,'bindings':[],'record_ids':[],'new_producers':[],'preserve_completed_binding_as_input_and_reopen_after_dependency_change':True,'do_not_rewrite_historical_record_or_contexts':True,'receiver_specific_basis':critical,'record_residual_review':rows,'role_input_consistency':'Selected v2 source-association qualification is current; v1 lifecycle retains identical mathematical clauses/94 completed inputs. Final role-map audit remains separate before activation.','no_mathematical_nonexistence_from_contract_absence':True,'public_registry_availability_not_no_path':'No completed_whole_bindings metadata is registered on any old contract, so checking that field establishes only absence of such an explicit certificate, not a failed mathematical search.'}
(O/'local-binding-closure-review-v1.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');print('PASS:94 exact inherited completions;62 pending residuals;0 new full closures')
